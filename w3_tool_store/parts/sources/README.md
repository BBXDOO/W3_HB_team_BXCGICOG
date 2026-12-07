Name : W3 Tool Store — คลังรวมอะไหล่  
AM Ⅱ - BUILD : การจัดหมวดต้นแบบและชิ้นส่วนอ้างอิง  
Log time : 2026-12-07 (Asia/Bangkok) ; ID : RAMS-W3-PARTS-SOURCES-001  
≡ Br1ra - RAMS

## Body — ขอบเขต

รวมทางเข้าซอร์สต้นแบบสำหรับคัดชิ้นไปใช้กับ W3 โดยเข้าถึงต้นฉบับที่พาธเดิม เวลาจะนำไปใช้ให้คัดลอกเฉพาะส่วนที่เกี่ยวข้องหรือสร้างไฟล์ใหม่ใน Workbench แล้วบันทึกจุดเชื่อมต่อและวิธีทดสอบ

## Movement

### M1 — แหล่งอะไหล่

| ต้นแบบ | ชิ้นที่น่าสำรวจ | การอ้างอิงที่ตรวจพบ |
|---|---|---|
| [device-catalog-app](../../device-catalog-app/README.md) | data, database, models, UI, navigation และ Gradle conventions | [CodeQL](../../../../.github/workflows/codeql-advanced.yml) และ README ของ Tool Store |
| [xrea](../../xrea/README.md) | คอนฟิกจัดการไฟล์ แนวทางเลย์เอาท์ และตัวอย่างจัดการ log | [CodeQL](../../../../.github/workflows/codeql-advanced.yml), [submodule paths](../../../../.gitmodules), [Hospitication config](../../../../hospitication/core/config.py) และ [REA MCP probe](../../agent_workbench/tools/rea_mcp_probe/README.md) |

ทั้งสองโครงการมีพาธที่ถูกอ้างถึง จึงใช้หน้ารวมนี้เป็นทางเข้า การเปลี่ยนพาธในอนาคตต้องตรวจและปรับผู้เรียกใช้พร้อมกัน

### M2 — การคัดและนำไปใช้

- [เกณฑ์คัดอะไหล่และขอบเขต Workbench](../../agent_workbench/README.md)
- [ทะเบียนอะไหล่](../catalog.json)
- [คู่มือการนำ Device Catalog ไปใช้ต่อ](../../device-catalog-app/docs/USAGE_AND_REUSE_TH.md)
- ใบอนุญาตต้นทาง [Device Catalog](../../device-catalog-app/LICENSE) และ [xrea](../../xrea/LICENSE)

---

OWNER : BBX19  
MAKER : ChatGPT / Codex
