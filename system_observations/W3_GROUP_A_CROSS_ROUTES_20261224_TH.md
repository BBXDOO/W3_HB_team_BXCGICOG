Name : ผลตรวจกลุ่ม A — Cross-X และ Cross-L จากโจทย์เดียว  
AM Ⅲ - OBSERVE : การเดินเหตุการณ์และเทียบผลข้ามเส้นทางในแซนด์บ็อกซ์  
Log date : 2026-12-24 (Asia/Bangkok) · ID : W3-OBS-GROUP-A-CROSS-20261224  
Reserved : หลักฐานรัน pytest เฉพาะขอบเขต

## Body — โจทย์และผล

ใช้ชุดสัญญาณ `000` + `01` ซ้ำ 100 รอบ + `11` ตามงาน Workbench เดิม เป้าหมายคือคืนบิตเดิมทุกตำแหน่งและผูกหลักฐานทั้งสองทางกับ E-CS chain เดียว

| เส้นทาง | ขั้นที่เรียกในแซนด์บ็อกซ์ | ผล |
|---|---|---|
| Cross-X | สร้าง W3Lgu/PX และแผน E-CS จากนั้น host เรียก EP_SIGNAL encode/decode | คืนบิตตรงต้นฉบับ 205 บิต |
| Cross-L | ใช้ event เดิม ส่ง PX `2,1` ผ่าน Table-X จนได้ Adapter ขอบเขต observe แล้วผ่าน MPCP ENV ingress ให้ host คลี่ตัวแทนช่วง | คืนบิตตรงต้นฉบับและตรงกับ Cross-X ทุกบิต |
| ขอบเขตผิด | ส่ง PX `99,99` เข้าทาง Cross-L | คืน `review` พร้อมรหัส chain/event เดิม |

ทั้งสองทางได้ **0 จำนวน 103 ตัว และ 1 จำนวน 102 ตัว** จากนั้น host ผูกผลคืนตาม event IDs จน E-CS อยู่ที่ `completed` แผนและผลคืนตรวจว่าไม่อนุญาต execution โดยตัว planner ลำดับการเรียกหลังวางแผนเป็นของ host ในแซนด์บ็อกซ์

## Movement — หลักฐานและรันซ้ำ

ทดลองในสำเนา Workbench ฐาน `dc9a16c` ที่ใช้ในรอบ System Inspection พร้อมชุดทดลองทดสอบเพิ่ม ผล **20 ผ่าน** รวมเคสใหม่ 2 เคสและ regression Cross-X/Cross-L เดิม ชุดนี้ทดสอบการเดินเหตุการณ์และความเท่ากันของผล ส่วนการเปรียบเทียบสมรรถนะและการเดินงาน production ไม่อยู่ในขอบเขตผลรอบนี้

```sh
python -m pytest -q w3_tool_store/agent_workbench/experiments/ep_signal_mpcp/test_cross_routes.py tests/test_cross_x_config.py croll/test_cross_l_dispatcher.py
```

[เคสที่รันได้](../w3_tool_store/agent_workbench/experiments/ep_signal_mpcp/test_cross_routes.py) · [ประกาศ BBX19](../README.md) · [รายงานกลุ่ม A รอบแรก](../requests/results/RQ-W3-SYSTEM-INSPECTION-A-20261224-001_REPORT.md)

**ผู้จัดทำ** — Codex  
**ผู้ดูแล** — BBX19
