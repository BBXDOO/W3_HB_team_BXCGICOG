---
request_id: RQ-W3-SYSTEM-INSPECTION-A-20261224-001
task_keyword: design
target_module: ChatGPT
requester: BBX19
request_type: runtime_circuit
language: th
priority: NORMAL
final_signoff_required: true
---

# กลุ่ม A — ตรวจระบบรอบเตรียมวาทะกรรมครั้งที่ 5

ต้นทาง [ประกาศ BBX19](../README.md) และการอนุญาตให้ดำเนินการในบทสนทนาวันที่ 24 ธันวาคม 2569 เวลาไทย รอบทดสอบปิดเวลา 06:00 น. วันที่ 26 ธันวาคม 2569

เปิดใบงานนี้เป็นรอบแรกของกลุ่ม A ให้ ChatGPT ใช้ System Inspection ที่ลงทะเบียนไว้ รันบนสำเนาแยกและเก็บผลตามจริง Orchestration ส่งผลให้โมดูล Gemini ตรวจจากหลักฐานของรอบเดียวกัน ได้แก่ run ID, source manifest, hashes, pytest logs, JUnit และยอดผลทดสอบ

```w3-circuit
{
  "workflow": "system_inspection",
  "input": {"payload": {"inspection": "w3_systems_v1"}}
}
```

## ผลที่ต้องส่งต่อ

- ระบุ run ID และพาธรายงานโดยตรง ใช้ค่า PASS, FAIL, PARTIAL, BLOCKED หรือ TIMEOUT ตามหลักฐาน
- เก็บข้อสงสัยและคำชี้แจงของคู่ตรวจตามกติกาคู่งาน แล้วส่งผลพร้อมหลักฐานให้ Copilot-GM จัดทำ Markdown ภาษาไทยรายเคสใน `system_observations/`
- สูตรงานที่เรียกจากใบนี้มี ChatGPT และ Gemini การสรุปของ Copilot-GM เป็นขั้นส่งมอบแยกที่ต้องอ้างผลจาก Gemini ของรอบนี้
- รายการตรวจเดิมครอบคลุม MPCP, E-CS, W3Lgu MFC, Cross-X, CROLL, Table-X และ PX รวมเคส EP_SIGNAL/คู่พาร์ทเนอร์ในชุด MPCP ให้ระบุระบบ เครื่องมือ และการทดสอบหลายเส้นทางที่ยังต้องเก็บหลักฐานแยกตามประกาศ

[กติกาคู่งาน](../workflows/orchestration/definitions/PAIRED_WORK.md) · [รายการตรวจ Workbench](../w3_tool_store/agent_workbench/tools/system_inspection/README.md)
