# Agent Workbench — IGPO Evidence Catalog

ต้นแบบอ่านสถานะและนับหลักฐานจากงาน IGPO ที่บันทึกไว้แล้ว เหมาะกับการออกแบบหน้าค้นงานและดูผลบน W3.io

## ที่มา

- Android Device Universe ของ Hossain Khan — แนวรายการค้นได้และแยกข้อมูลโมเดลออกจากหน้าจอ [คู่มือประยุกต์](../../../device-catalog-app/docs/USAGE_AND_REUSE_TH.md)
- REA/xrea — แนวแยกผลการทำงานจากขอบเขตหลักฐานที่สังเกตได้ [MCP runtime contracts](../../../xrea/docs/mcp-contracts.md)
- โปรโตไทป์นี้เขียน Python ขึ้นใหม่โดยอาศัยแนวคิดจากเอกสาร ใช้ standard library

## วิธีทดลอง

จากรากรีโป้ รันคำสั่งนี้เพื่อค้นด้วยเลข Issue ชื่อโมดูล หรือสถานะ

```sh
python3 w3_tool_store/agent_workbench/tools/igpo_evidence_catalog/catalog.py --query 349
```

ข้อมูลเข้ามาจาก `repo_events/igpo/tasks/` และ receipt ที่งานอ้างถึง ผลแสดงรหัสคำขอ โมดูล สถานะ และจำนวน receipt ที่ไฟล์ยังเปิดได้ `receipt_present` หมายถึงพบไฟล์ที่อ้างถึง ส่วน `receipt_unverified` หมายถึงยังยืนยันการมีไฟล์ไม่ได้ การทดลองนี้ตรวจเพียงการมีไฟล์ ส่วนการตรวจความถูกต้องของเนื้อหาและ hash เป็นงานของ Orchestration เดิม

## ผลทดสอบ

ใช้ snapshot ของ Issue #349 และ receipt เดิมจาก revision `b661c7ab57b3a3b9ae52f9564b32c8e57b610c84` ในสำเนาแยก

| กรณี | ผล |
|---|---|
| ค้นเลข 349 | พบ ChatGPT, COMPLETED, receipt_present, 1 receipt |
| ค้นข้อความที่ไม่ตรง | ได้รายการว่าง |
| เอา receipt ออกจากสำเนาทดลอง | ผลเป็น receipt_unverified |

## จุดต่อกับ W3.io

ให้ตัวแสดงผลบน W3.io ใช้ข้อมูลจากงานเดิมตามสิทธิ์ผู้ดู ไม่เปิดเอกสารต้นฉบับหรือข้อความภายในผ่านผลลัพธ์ของตัวอย่างนี้ การเชื่อมเว็บและทดสอบหน้าจอจริงยังอยู่ในแผน ตัวทดลองไม่มี endpoint คิว หรือการส่งงาน
