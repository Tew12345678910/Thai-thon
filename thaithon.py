#!/usr/bin/env python3
from __future__ import annotations

import argparse
import io
import shlex
import shutil
import subprocess
import sys
import tokenize
import traceback
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Dict, List, Sequence, Tuple


@dataclass
class CommandSpec:
    english: List[str]
    note: str


CommandHandler = Callable[[List[str]], CommandSpec]


def _has_tool(name: str) -> bool:
    return shutil.which(name) is not None


def _python_bin() -> str:
    return sys.executable or "python3"


def cmd_clone_python(args: List[str]) -> CommandSpec:
    target = args[0] if args else "cpython"
    return CommandSpec(
        ["git", "clone", "--depth", "1", "https://github.com/python/cpython.git", target],
        "โคลน CPython แบบไวด้วย depth=1",
    )


def cmd_fork_python(_args: List[str]) -> CommandSpec:
    return CommandSpec(
        ["gh", "repo", "fork", "python/cpython", "--clone"],
        "ฟอร์ก CPython ด้วย GitHub CLI",
    )


def cmd_create_venv(args: List[str]) -> CommandSpec:
    env_name = args[0] if args else ".venv"
    if _has_tool("uv"):
        return CommandSpec(["uv", "venv", env_name], "สร้าง virtual env ด้วย uv")
    return CommandSpec([_python_bin(), "-m", "venv", env_name], "สร้าง virtual env ด้วย venv")


def cmd_install(args: List[str]) -> CommandSpec:
    if not args:
        return CommandSpec([_python_bin(), "-m", "pip", "install", "-U", "pip"], "อัปเกรด pip")
    if args[0] == "-r" and len(args) > 1:
        if _has_tool("uv"):
            return CommandSpec(["uv", "pip", "install", "-r", args[1]], "ติดตั้งจาก requirements ด้วย uv")
        return CommandSpec([_python_bin(), "-m", "pip", "install", "-r", args[1]], "ติดตั้งจาก requirements")
    if _has_tool("uv"):
        return CommandSpec(["uv", "pip", "install", *args], "ติดตั้งแพ็กเกจด้วย uv")
    return CommandSpec([_python_bin(), "-m", "pip", "install", *args], "ติดตั้งแพ็กเกจด้วย pip")


def cmd_run(args: List[str]) -> CommandSpec:
    if not args:
        raise ValueError("ต้องระบุไฟล์หรือโมดูลที่จะรัน เช่น รัน app.py หรือ รันโมดูล http.server")
    if args[0].endswith(".py"):
        return CommandSpec([_python_bin(), *args], "รันไฟล์ Python")
    return CommandSpec([_python_bin(), "-m", *args], "รันเป็นโมดูล Python")


def cmd_run_module(args: List[str]) -> CommandSpec:
    if not args:
        raise ValueError("ต้องระบุชื่อโมดูล เช่น รันโมดูล http.server")
    return CommandSpec([_python_bin(), "-m", *args], "รันโมดูล Python")


def cmd_test(args: List[str]) -> CommandSpec:
    base = ["-q"] if not args else args
    return CommandSpec([_python_bin(), "-m", "pytest", *base], "รันทดสอบด้วย pytest")


def cmd_lint(args: List[str]) -> CommandSpec:
    target = args if args else ["."]
    return CommandSpec(["ruff", "check", *target], "ตรวจ lint ด้วย ruff")


def cmd_format(args: List[str]) -> CommandSpec:
    target = args if args else ["."]
    return CommandSpec(["ruff", "format", *target], "จัดรูปแบบโค้ดด้วย ruff")


def cmd_shell(args: List[str]) -> CommandSpec:
    if not args:
        raise ValueError("ต้องมีคำสั่งต่อจาก เชลล์ เช่น เชลล์ git status")
    return CommandSpec(args, "ส่งตรงไปเชลล์ (แปลงแล้ว)")


def cmd_latest_features(_args: List[str]) -> CommandSpec:
    return CommandSpec(["__internal_latest_python_features__"], "แสดงฟีเจอร์ Python ล่าสุดที่ควรรู้")


def cmd_run_thai_script(args: List[str]) -> CommandSpec:
    if not args:
        raise ValueError("ต้องระบุไฟล์ เช่น รันไทย hello.thpy")
    return CommandSpec(["__internal_run_thai_script__", *args], "รันสคริปต์ภาษาไทย")


def cmd_translate_thai_script(args: List[str]) -> CommandSpec:
    if not args:
        raise ValueError("ต้องระบุไฟล์ เช่น แปลสคริปต์ไทย hello.thpy")
    return CommandSpec(["__internal_translate_thai_script__", *args], "แปลสคริปต์ไทยเป็น Python")


ALIASES: Dict[Tuple[str, ...], CommandHandler] = {
    ("ช่วย",): lambda _args: CommandSpec(["__internal_help__"], "แสดงวิธีใช้"),
    ("โคลนไพธอน",): cmd_clone_python,
    ("ก็อปงู",): cmd_clone_python,
    ("ฟอร์กไพธอน",): cmd_fork_python,
    ("สร้างวีเอ็นวี",): cmd_create_venv,
    ("สร้างสภาพแวดล้อม",): cmd_create_venv,
    ("ติดตั้ง",): cmd_install,
    ("รัน",): cmd_run,
    ("รันโมดูล",): cmd_run_module,
    ("รันไทย",): cmd_run_thai_script,
    ("รันสคริปต์ไทย",): cmd_run_thai_script,
    ("แปลสคริปต์ไทย",): cmd_translate_thai_script,
    ("ทดสอบ",): cmd_test,
    ("ตรวจ",): cmd_lint,
    ("จัดรูปแบบ",): cmd_format,
    ("เชลล์",): cmd_shell,
    ("ฟีเจอร์ล่าสุด",): cmd_latest_features,
}


THAI_TOKEN_MAP: Dict[str, str] = {
    "ถ้า": "if",
    "อื่นถ้า": "elif",
    "อื่น": "else",
    "สำหรับ": "for",
    "ขณะที่": "while",
    "ฟังก์ชัน": "def",
    "คลาส": "class",
    "คืนค่า": "return",
    "ลอง": "try",
    "ยกเว้น": "except",
    "สุดท้าย": "finally",
    "ยก": "raise",
    "ผ่าน": "pass",
    "หยุด": "break",
    "ทำต่อ": "continue",
    "นำเข้า": "import",
    "จาก": "from",
    "เป็น": "as",
    "ลบ": "del",
    "ยืนยัน": "assert",
    "และ": "and",
    "หรือ": "or",
    "ไม่": "not",
    "ใน": "in",
    "คือ": "is",
    "จริง": "True",
    "เท็จ": "False",
    "ว่าง": "None",
    "พิมพ์": "print",
    "ช่วง": "range",
    "ความยาว": "len",
    "จำนวนเต็ม": "int",
    "ทศนิยม": "float",
    "ตัวอักษร": "str",
    "รายการ": "list",
    "พจนานุกรม": "dict",
    "ชุด": "set",
    "ทูเพิล": "tuple",
}


def transpile_thai_python(source: str) -> str:
    tokens = tokenize.generate_tokens(io.StringIO(source).readline)
    translated: List[tokenize.TokenInfo] = []
    for tok in tokens:
        if tok.type == tokenize.NAME and tok.string in THAI_TOKEN_MAP:
            translated.append(
                tokenize.TokenInfo(tok.type, THAI_TOKEN_MAP[tok.string], tok.start, tok.end, tok.line)
            )
        else:
            translated.append(tok)
    return tokenize.untokenize(translated)


def run_thai_script(args: List[str], dry_run: bool) -> int:
    script = Path(args[0])
    script_args = args[1:]

    if not script.exists():
        print(f"ไม่พบไฟล์สคริปต์: {script}")
        return 2

    try:
        source = script.read_text(encoding="utf-8")
    except OSError as err:
        print(f"อ่านไฟล์ไม่สำเร็จ: {err}")
        return 2

    transpiled = transpile_thai_python(source)
    print(f"แปลแล้ว: python {script} {' '.join(script_args)}".rstrip())
    print("คำอธิบาย: รันไฟล์ที่เขียนคำสั่งภาษาไทยผ่านตัวแปล")

    if dry_run:
        print("โหมดแปลอย่างเดียว: ยังไม่รันจริง")
        return 0

    old_argv = sys.argv[:]
    sys.argv = [str(script), *script_args]
    globals_dict = {
        "__name__": "__main__",
        "__file__": str(script),
        "__package__": None,
    }

    try:
        exec(compile(transpiled, str(script), "exec"), globals_dict)
    except SystemExit as err:
        code = err.code
        if code is None:
            return 0
        if isinstance(code, int):
            return code
        print(code)
        return 1
    except Exception:
        traceback.print_exc()
        return 1
    finally:
        sys.argv = old_argv

    return 0


def translate_thai_script(args: List[str]) -> int:
    script = Path(args[0])
    if not script.exists():
        print(f"ไม่พบไฟล์สคริปต์: {script}")
        return 2
    try:
        source = script.read_text(encoding="utf-8")
    except OSError as err:
        print(f"อ่านไฟล์ไม่สำเร็จ: {err}")
        return 2

    print(transpile_thai_python(source))
    return 0


def latest_python_features_text() -> str:
    v = sys.version_info
    lines = [
        f"Python ที่ใช้งานอยู่: {v.major}.{v.minor}.{v.micro}",
        "",
        "สรุปฟีเจอร์ยุคใหม่ (3.13/3.14):",
        "- 3.13: type parameters แบบมีค่าเริ่มต้น (PEP 696), free-threaded build (โหมดทดลอง)",
        "- 3.14: deferred annotations เป็นค่าปกติ, t-strings (PEP 750), concurrent.interpreters ใน stdlib",
        "- 3.14: free-threaded build พร้อมใช้งานจริงมากขึ้น + GC แบบ incremental",
        "",
        "แนวทาง tooling แนะนำ:",
        "- ใช้ pyproject.toml เป็นศูนย์กลาง config",
        "- ใช้ uv (ถ้ามี) เพื่อ venv/install/sync ที่เร็วกว่า",
        "- ใช้ ruff + pytest สำหรับ lint/format/test",
    ]
    if v >= (3, 14):
        lines.append("สถานะ: เวอร์ชันนี้รองรับฟีเจอร์ใหม่ส่วนใหญ่ครบแล้ว")
    elif v >= (3, 13):
        lines.append("สถานะ: ใช้ได้ดี แต่บางฟีเจอร์ของ 3.14 ยังไม่ครบ")
    else:
        lines.append("สถานะ: แนะนำอัปเกรดเป็น 3.13+ เพื่อใช้ชุดคำสั่งให้เต็มประสิทธิภาพ")
    return "\n".join(lines)


def help_text() -> str:
    return (
        "Thai-thon: แปลงคำสั่งไทย -> คำสั่งปกติ แล้วรันให้\n\n"
        "ตัวอย่าง:\n"
        "  โคลนไพธอน\n"
        "  โคลนไพธอน cpython-main\n"
        "  ฟอร์กไพธอน\n"
        "  สร้างวีเอ็นวี .venv\n"
        "  ติดตั้ง requests pytest\n"
        "  ติดตั้ง -r requirements.txt\n"
        "  รัน app.py\n"
        "  รันโมดูล http.server 8000\n"
        "  รันไทย hello.thpy\n"
        "  แปลสคริปต์ไทย hello.thpy\n"
        "  ทดสอบ\n"
        "  ตรวจ\n"
        "  จัดรูปแบบ\n"
        "  เชลล์ git status\n"
        "  ฟีเจอร์ล่าสุด\n\n"
        "หมายเหตุ: ใช้ --แปลอย่างเดียว เพื่อดูคำสั่งอังกฤษโดยไม่รัน\n"
        "คีย์เวิร์ดไทยตัวอย่าง: ถ้า/อื่นถ้า/อื่น, สำหรับ, ขณะที่, ฟังก์ชัน, คืนค่า, พิมพ์"
    )


def resolve(tokens: Sequence[str]) -> Tuple[Tuple[str, ...], CommandSpec]:
    for key in sorted(ALIASES.keys(), key=len, reverse=True):
        k = list(key)
        if list(tokens[: len(k)]) == k:
            handler = ALIASES[key]
            return key, handler(list(tokens[len(k) :]))
    raise ValueError(f"ไม่รู้จักคำสั่ง: {' '.join(tokens)}\nลองใช้: ช่วย")


def execute(spec: CommandSpec, dry_run: bool) -> int:
    if spec.english == ["__internal_help__"]:
        print(help_text())
        return 0
    if spec.english == ["__internal_latest_python_features__"]:
        print(latest_python_features_text())
        return 0
    if spec.english and spec.english[0] == "__internal_run_thai_script__":
        return run_thai_script(spec.english[1:], dry_run)
    if spec.english and spec.english[0] == "__internal_translate_thai_script__":
        return translate_thai_script(spec.english[1:])

    print(f"แปลแล้ว: {shlex.join(spec.english)}")
    print(f"คำอธิบาย: {spec.note}")

    if dry_run:
        print("โหมดแปลอย่างเดียว: ยังไม่รันจริง")
        return 0

    if spec.english and spec.english[0] == "gh" and not _has_tool("gh"):
        print("ไม่พบ gh (GitHub CLI): ติดตั้งก่อนแล้วลองใหม่")
        return 127

    if spec.english and spec.english[0] == "ruff" and not _has_tool("ruff"):
        print("ไม่พบ ruff: ติดตั้งด้วย 'ติดตั้ง ruff' ก่อน")
        return 127

    proc = subprocess.run(spec.english, check=False)
    return proc.returncode


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("command_tokens", nargs="*", metavar="คำสั่ง")
    parser.add_argument("--แปลอย่างเดียว", action="store_true", dest="dry_run")
    parser.add_argument("--help", action="store_true", dest="help_flag")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    ns = parser.parse_args(argv)

    if ns.help_flag or not ns.command_tokens:
        print(help_text())
        return 0

    try:
        _key, spec = resolve(ns.command_tokens)
    except ValueError as err:
        print(err)
        return 2

    return execute(spec, ns.dry_run)


if __name__ == "__main__":
    raise SystemExit(main())
