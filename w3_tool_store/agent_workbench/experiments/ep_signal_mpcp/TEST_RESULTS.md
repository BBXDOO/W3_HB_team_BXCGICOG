Name : ผลทดสอบ EP_SIGNAL ใน Agent Workbench  
AM Ⅲ - OBSERVE · OWNER: BBX19 · MAKER: Codex  
Log date : 2026-12-17 (Asia/Bangkok)

## โจทย์ร่วม

ตรวจสัญญาณ `000` + `01` ซ้ำ 100 รอบ + `11` ต้องได้ 205 บิต มี `0` 103 ตัว และ `1` 102 ตัว ชุดที่ถอดสัญญาณต้องตรงกับต้นฉบับทุกบิต

| รูปแบบ | สิ่งที่ตรวจ | ผลในแซนด์บ็อกซ์ |
|---|---|---|
| W3Lgu → EP_SIGNAL | เข้ารหัสและถอดกลับด้วยโค้ดอ้างอิง | ตรง 205 บิต |
| W3Lgu → MPCP → EP_SIGNAL | Paper รอ permit, ใช้ Condien ตามขอบเขต, เรียก Modew และปล่อย File.void | ผ่าน 3 รอบ บริบทเดิมใช้ช่วงซ้ำ บริบทเปลี่ยนจำแนกใหม่ |
| W3Lgu → PX → W3DB | ตอบจำนวนบิตจากตัวแทนช่วงที่เตรียมไว้ และ append ร่องรอย | ได้คำตอบตรง บันทึกซ้ำคืนรหัสเดิม |
| Orchestration → คู่พาร์ทเนอร์ EP_SIGNAL → ขั้นเดิม | จำลองตัวอ้างอิงหายและคู่ที่เลือกไว้ไม่พร้อม ตรวจผลจากคู่สำรองแล้วคืนงาน | `BLOCKED → RETURNED → COMPLETED` ใช้รหัสงานเดิม ผลตรง 205 บิต |

## หลักฐานรอบคู่พาร์ทเนอร์

- ตัวรัน Orchestration, SupportCatalog และตัวเข้ารหัส EP_SIGNAL เป็นโค้ดจริงในรีโป้ ส่วนเจ้าของงานและความไม่พร้อมของคู่จำลองใน pytest
- โฮสต์สั่งให้ขั้นเดิมเดินต่อหลัง `RETURNED` และตัวตรวจผลยืนยันการถอดกลับก่อนจบงาน
- System Inspection ชุด MPCP ในสำเนา `dc9a16c` พร้อมไฟล์ทดลองผ่าน 47 รายการ ล้ม 0 ข้าม 0
- การรันร่วมกับชุด Orchestration Support และ Recovery ผ่าน 18 รายการ มีคำเตือนเดิมจาก `datetime.utcnow()` 4 รายการ
- คู่พาร์ทเนอร์รอบนี้ทดสอบเส้นทาง Orchestration ในแซนด์บ็อกซ์ หลักฐานใช้กับขอบเขตนี้ ส่วนการรับช่วงบน W3Lgu รุ่นใหม่และ Histry จริงยังรอทดสอบ

## รันซ้ำจาก root

```sh
python -m pytest -q w3_tool_store/agent_workbench/experiments/ep_signal_mpcp/test_probe.py tests/test_orchestration_support.py tests/test_orchestration_support_recovery.py
```

[ตัวทดลอง MPCP](probe.py) · [ชุด pytest](test_probe.py) · [System Inspection](../../tools/system_inspection/README.md)

Commit ชุดทดสอบคู่พาร์ทเนอร์: `c11c6ee05a19a6b6bb5a57f659acd904e81425a9`
