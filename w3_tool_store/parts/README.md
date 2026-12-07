# คลังอะไหล่ W3 Tool Store

[ทะเบียนอะไหล่ JSON](catalog.json) ใช้พาธเทียบจาก `w3_tool_store/` เปิดคู่กับ [คู่มือ Tool Store](../README.md)

| ประเภท | ตำแหน่งสำหรับชิ้นที่คัดแล้ว |
| --- | --- |
| module | `parts/modules/<id>/` |
| template | `parts/templates/<id>/` |
| tool | `parts/tools/<id>/` |
| code | `parts/code/<id>/` |

รายการ `reference` ใช้จากต้นทางตามคู่มือ รายการ `candidate` ยังต้องแยกและทดสอบ เมื่อพร้อมให้เก็บชิ้นงานพร้อมคู่มือ วิธีเรียกใช้ dependency และสิทธิ์ใช้งาน แล้วเพิ่ม `part_path` ในทะเบียนพร้อมสถานะ `ready` รายการหนึ่งมี ID คงที่แม้แก้ไฟล์ภายหลัง

ทะเบียนตั้งต้นอ้างถึงต้นทางในรีโปที่ commit `35b18f86bcd91bfc38b7dfef27fca343e766503b` ส่วน `license_path: null` หมายถึงยังไม่ได้บันทึกพาธใบอนุญาต ให้ตรวจสิทธิ์จากต้นทางก่อนนำออกไปใช้
