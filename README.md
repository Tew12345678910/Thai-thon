# Thai-thon

เขียนคำสั่งแบบไทยใจดี แล้วให้ระบบแปลเป็น Python/CLI ปกติให้เอง

ถ้า Python คืองู ตัวนี้คืองูที่พูดไทยได้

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

## คีย์เวิร์ดไทยที่รองรับ (ชุดหลัก)

- `ถ้า`, `อื่นถ้า`, `อื่น`
- `สำหรับ`, `ขณะที่`
- `ฟังก์ชัน`, `คลาส`, `คืนค่า`
- `นำเข้า`, `จาก`, `เป็น`
- `และ`, `หรือ`, `ไม่`, `ใน`, `คือ`
- `จริง`, `เท็จ`, `ว่าง`
- `พิมพ์`, `ช่วง`, `ความยาว`

## คำสั่ง CLI ที่รองรับ

```bash
# git/python workflow
thaithon โคลนไพธอน
thaithon โคลนไพธอน cpython-main
thaithon ฟอร์กไพธอน
thaithon สร้างวีเอ็นวี .venv
thaithon ติดตั้ง requests pytest
thaithon ติดตั้ง -r requirements.txt
thaithon รัน app.py
thaithon รันโมดูล http.server 8000
thaithon ทดสอบ
thaithon ตรวจ
thaithon จัดรูปแบบ
thaithon เชลล์ git status
thaithon ฟีเจอร์ล่าสุด
```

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

## License

ใช้ตาม License ของโปรเจกต์นี้

แถมท้าย: ถ้าเจองูจริงให้วิ่ง แต่ถ้าเจอ `SyntaxError` ให้อ่าน traceback ก่อน
