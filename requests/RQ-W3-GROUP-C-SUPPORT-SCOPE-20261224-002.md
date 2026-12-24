---
request_id: RQ-W3-GROUP-C-SUPPORT-SCOPE-20261224-002
request_type: runtime_circuit
task_keyword: document
target_module: Cast
requester: BBX19
priority: LOW
final_signoff_required: true
---

# ตรวจเส้นทางช่วยเหลือกลุ่ม C หลังเชื่อมความสามารถ

ให้ Orchestration ทดลองค้นและเรียกตัวช่วยตามทะเบียนเมื่อขั้น document ของ Cast คืนผลไม่ได้ บันทึกการเลือก การตรวจผล และการคืนงานให้ Cast ตามสิทธิ์ที่ host จัดไว้

```w3-circuit
{"stages":[{"task":"document","module":"Cast","request":{"intent":"ทดสอบเส้นทางช่วยเหลือกลุ่ม C หลังแก้ไข"},"support":{"kind":"SPECIALIST","capability":"file_review","preferred":"Gemini","request":{"paths":["full_moon_analysis/W3_GROUP_C_PLATFORM_INVENTORY_20261224_TH.md"]}}}]}
```
