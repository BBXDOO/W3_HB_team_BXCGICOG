---
request_id: RQ-W3-GROUP-A-SUMMARY-20261224-001
task_keyword: governance
target_module: Copilot-Gm
requester: BBX19
request_type: runtime_circuit
language: th
priority: NORMAL
final_signoff_required: true
---

# จัดทำรายงาน System Inspection รายเคส

เรียก Copilot-Gm ผ่าน Orchestration เพื่อสรุปผลตรวจกลุ่ม A จากรันที่ Gemini ตรวจและ BBX19 ตรวจรับแล้ว เก็บรายงานภาษาไทยแบบ AMS ใน `system_observations/` ตาม [ใบส่งงาน](../Copilot-Gm/requests/RQ-W3-GROUP-A-SUMMARY-20261224-001.md)

```w3-circuit
{
  "stages": [
    {
      "task": "governance",
      "module": "Copilot-Gm",
      "request": {
        "payload": {
          "operation": "inspection_case_summary",
          "source_request": "RQ-W3-SYSTEM-INSPECTION-A-20261224-001",
          "run_id": "a5afce18c1584ae99b8200312be5024b"
        }
      }
    }
  ]
}
```
