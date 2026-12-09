---
AM_TYPE: II
ROLE: TOOL_NAVIGATION
GROUP: BUILD
DERIVED_FROM:
  - knowledge/philosophy/corevsstructure.md
  - docs/governance/AMS.md
---

# menulist_flash

| รายการ | ใช้เมื่อ | ตรวจผลจาก |
|---|---|---|
| [OriginFiles](../../core/runtime/agents/origin_operations.py) | อ่าน ค้นรายการ หรือเขียนเมื่อ IDP/ENV อนุญาต | อ่านกลับและเทียบ hash |
| [Portable paths](../../tools/check_portable_paths.py) | ตรวจพาธและชื่อไฟล์ | รายการข้อผิดพลาด |
| [Orchestration support](../../tools/orchestration_support.py) | เลือก adapter สนับสนุนและตรวจผล | รายงานและ receipt |
| [Agent Workbench](../agent_workbench/README.md) | ค้นเครื่องมือเฉพาะ MCP หรือ probe จาก Movement | ขอบเขตและคู่มือของเครื่องมือนั้น |

พิกัด Gradation ใช้ชี้อ้างอิงโดยนับชั้นจากโฟลเดอร์ ใช้ชื่อระบบและฉบับอ้างอิงประกอบ หากกำกวมให้ตาม RAMS หรือ AMS และเก็บพาธจริงในหลักฐานภายใน รหัสพิกัดใช้ค้นตำแหน่ง ส่วนสิทธิ์ใช้ IDP/ENV จาก host

เครื่องมือใหม่จาก xrea หรือ Android Device Universe ให้ระบุแหล่งที่มา รุ่น dependency ใบอนุญาต และผลทดสอบก่อนนำเข้ารายการพร้อมใช้
