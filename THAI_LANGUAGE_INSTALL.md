# Thai-thon Install Guide

Official extension for Thai scripts:
- .thpy

Example file:
- hello.thpy

Install option A (Homebrew + direct run)
1. brew install python@3.14
2. python3 thaithon.py รันไทย hello.thpy

Install option B (Install a global command)
1. chmod +x install-thaithon.sh
2. ./install-thaithon.sh
3. thaithon ช่วย

If the shell cannot find thaithon, add this to ~/.zshrc:
- export PATH="$HOME/.local/bin:$PATH"

Run examples
- thaithon รันไทย hello.thpy
- thaithon แปลสคริปต์ไทย hello.thpy
- thaithon รันไทย hello.thpy arg1 arg2

Current Thai keywords include:
- ถ้า, อื่นถ้า, อื่น
- สำหรับ, ขณะที่
- ฟังก์ชัน, คืนค่า
- นำเข้า, พิมพ์
