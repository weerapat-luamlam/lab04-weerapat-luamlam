# Lab 04 - Textkit

## การติดตั้ง

1. ติดตั้ง Python 3.12 ขึ้นไป
2. สร้าง Virtual Environment ด้วย `python -m venv .venv`
3. เปิดใช้งานด้วย `.\.venv\Scripts\Activate.ps1`
4. ติดตั้งแพ็กเกจด้วย `python -m pip install -r requirements.txt`

## การตั้งค่า

คัดลอกไฟล์ .env.example เป็น .env
แล้วกำหนดค่าตัวแปรดังนี้

- APP_NAME: ชื่อโปรแกรม textkit
- API_KEY: คีย์ที่ได้รับจากอาจารย์
- MAX_WORDS: จำนวนคำสูงสุด
- STUDENT_ID: รหัสนักศึกษา 11 หลัก

ห้ามนำไฟล์ .env ขึ้น GitHub

## ผู้จัดทำ

ชื่อ: Weerapat Luamlam
รหัสนักศึกษา: 69114540426