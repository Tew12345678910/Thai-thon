# Thai-thon

ภาษางูเหลือม (Thai-thon) คือ python ที่เขียนด้วยภาษาไทย

## TL;DR

```bash
python3 thaithon.py ช่วย
python3 thaithon.py รันไทย hello.thpy
```

นามสกุลไฟล์ทางการของสคริปต์ไทยคือ `.thpy`

## ติดตั้ง

### วิธีที่ 1: ติดตั้ง Python ผ่าน Homebrew แล้วรันทันที

```bash
brew install python@3.14
python3 thaithon.py ช่วย
```

### วิธีที่ 2: ติดตั้งคำสั่ง `thaithon` ให้เรียกได้จากทุกที่

```bash
chmod +x install-thaithon.sh
./install-thaithon.sh
thaithon ช่วย
```

ถ้า shell หา `thaithon` ไม่เจอ ให้เพิ่มใน `~/.zshrc`

```bash
export PATH="$HOME/.local/bin:$PATH"
```

แล้วเปิด shell ใหม่ หรือ `source ~/.zshrc`

## ใช้งานภาษาไทยแบบสคริปต์

### 1) เขียนไฟล์ `.thpy`

ตัวอย่างอยู่ใน `hello.thpy`

```text
นำเข้า sys

พิมพ์("สวัสดีจากสคริปต์ไทย")

ฟังก์ชัน แฟกทอเรียล(n):
	ถ้า n <= 1:
		คืนค่า 1
	อื่น:
		คืนค่า n * แฟกทอเรียล(n - 1)

สำหรับ i ใน ช่วง(1, 6):
	พิมพ์("ค่า", i, "! =", แฟกทอเรียล(i))
```

### 2) รันไฟล์ไทย

```bash
thaithon รันไทย hello.thpy
```

### 3) ส่ง argument เข้าไฟล์ไทย

```bash
thaithon รันไทย hello.thpy arg1 arg2
```

### 4) ดูผลแปลเป็น Python ก่อนรัน

```bash
thaithon แปลสคริปต์ไทย hello.thpy
```

ถ้าอยากปลอดภัยก่อน รันด้วยโหมดแปลอย่างเดียวก็ได้

```bash
thaithon --แปลอย่างเดียว โคลนไพธอน cpython-main
```

## ตารางแมปคำสั่งไทยกับต้นฉบับ

### คีย์เวิร์ดไทย -> คีย์เวิร์ด Python

| Thai     | Original |
| -------- | -------- |
| ถ้า      | if       |
| อื่นถ้า  | elif     |
| อื่น     | else     |
| สำหรับ   | for      |
| ขณะที่   | while    |
| ฟังก์ชัน | def      |
| คลาส     | class    |
| คืนค่า   | return   |
| นำเข้า   | import   |
| จาก      | from     |
| เป็น     | as       |
| และ      | and      |
| หรือ     | or       |
| ไม่      | not      |
| ใน       | in       |
| คือ      | is       |
| จริง     | True     |
| เท็จ     | False    |
| ว่าง     | None     |
| พิมพ์    | print    |
| ช่วง     | range    |
| ความยาว  | len      |

### คำสั่ง CLI ไทย -> คำสั่งต้นฉบับ

| Thai command                         | Original command                                                                |
| ------------------------------------ | ------------------------------------------------------------------------------- |
| thaithon ช่วย                        | Internal help output                                                            |
| thaithon โคลนไพธอน [target]          | git clone --depth 1 https://github.com/python/cpython.git [target]              |
| thaithon ฟอร์กไพธอน                  | gh repo fork python/cpython --clone                                             |
| thaithon สร้างวีเอ็นวี [env_name]    | uv venv [env_name] or python -m venv [env_name]                                 |
| thaithon ติดตั้ง [packages...]       | uv pip install [packages...] or python -m pip install [packages...]             |
| thaithon ติดตั้ง -r requirements.txt | uv pip install -r requirements.txt or python -m pip install -r requirements.txt |
| thaithon รัน app.py                  | python app.py                                                                   |
| thaithon รัน <module> [args...]      | python -m <module> [args...]                                                    |
| thaithon รันโมดูล <module> [args...] | python -m <module> [args...]                                                    |
| thaithon รันไทย hello.thpy [args...] | Internal Thai-script transpile then execute                                     |
| thaithon แปลสคริปต์ไทย hello.thpy    | Internal Thai-script transpile (translation mode)                               |
| thaithon ทดสอบ [args...]             | python -m pytest [args...] (defaults to -q)                                     |
| thaithon ตรวจ [target]               | ruff check [target] (defaults to .)                                             |
| thaithon จัดรูปแบบ [target]          | ruff format [target] (defaults to .)                                            |
| thaithon เชลล์ <command...>          | Pass-through shell command                                                      |
| thaithon ฟีเจอร์ล่าสุด               | Internal latest Python features output                                          |

โหมด cheeky:

- `ก็อปงู` = `โคลนไพธอน`

## หมายเหตุสำคัญ

- ถ้ามี `uv` จะเลือกใช้ `uv` อัตโนมัติในบางคำสั่ง
- คำสั่ง `ฟอร์กไพธอน` ต้องมี GitHub CLI (`gh`) และ login แล้ว
- คำสั่ง `ตรวจ` และ `จัดรูปแบบ` ต้องมี `ruff`

## Troubleshooting

`thaithon: command not found`

- ติดตั้งใหม่ด้วย `./install-thaithon.sh`
- เช็ค PATH ว่ามี `$HOME/.local/bin`

`ไม่พบ gh (GitHub CLI)`

- ติดตั้ง `gh` และ login ด้วย `gh auth login`

`ไม่พบ ruff`

- ติดตั้งผ่าน `thaithon ติดตั้ง ruff`

## Collaboration

โปรเจกต์นี้เปิดรับ collaboration เสมอ

- เปิด PR ได้เลยทั้ง feature, docs, bug fix, และไอเดียคีย์เวิร์ดไทยใหม่ๆ
- ถ้าอยากเริ่มง่ายๆ ลองช่วยเพิ่มตัวอย่าง `.thpy` สำหรับมือใหม่
- ถ้าเจอบั๊ก แปะ issue พร้อมตัวอย่างสคริปต์สั้นๆ ได้เลย

เป้าหมายหลักของ Thai-thon คือช่วยให้คนเรียนเขียนโปรแกรมได้โดยไม่ติดกำแพงภาษา

เราอยากให้คำว่า "syntax error" น่ากลัวน้อยกว่าคำว่า "ไม่กล้าลอง"

ดูรายละเอียดเพิ่มเติม:

- แนวทางร่วมพัฒนา: CONTRIBUTING.md
- กติกาชุมชน: CODE_OF_CONDUCT.md
- นโยบายความปลอดภัย: SECURITY.md

*

## License

This repository contains code from multiple sources, so the licensing is split as follows:

- Code from CPython is licensed under the Python Software Foundation License (see LICENSE).
- Code that is part of Thai-thon is licensed under the MIT License (see LICENSE-MIT).
- See NOTICE.md for details on license scope and attribution.

*
