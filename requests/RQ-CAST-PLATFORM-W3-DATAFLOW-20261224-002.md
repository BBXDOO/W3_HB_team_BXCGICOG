---
request_id: RQ-CAST-PLATFORM-W3-DATAFLOW-20261224-002
request_type: runtime_circuit
task_keyword: structural_inspect
target_module: Cast
requester: BBX19
priority: NORMAL
final_signoff_required: true
---

# Cast → Copilot-Gm — ตรวจหลักฐานโครงสร้าง Platform ↔ W3

ต่อจาก [RQ-CAST-PLATFORM-W3-DATAFLOW-001](RQ-CAST-PLATFORM-W3-DATAFLOW-001.md)
ให้ Cast สร้างรายงานโครงสร้างจากต้นทางและบันทึกแบบแผนแยกในพื้นที่ของ Cast
ให้ Copilot-Gm ตรวจไฟล์รายงาน JSON ด้วยสิทธิ์อ่านเฉพาะไฟล์ที่ host ตรวจแล้ว และส่งผลให้ BBX19
วงจรนี้พิสูจน์การสร้างงานและส่งต่อหลักฐาน การประเมินเชิงนโยบายและแผนภาพรับส่งข้อมูลทั้งระบบเป็นงานต่อจากหลักฐานโครงสร้างนี้

```w3-circuit
{"stages":[{"task":"structural_inspect","module":"Cast","request":{"payload":{"operation":"cast_platform_dataflow"}}},{"task":"governance","module":"Copilot-Gm"}]}
```
