# W3 กลุ่ม C — แผนที่เส้นทางงาน เครื่องมือ และรายงาน

| ข้อมูล | ค่า |
|---|---|
| AM Type | III Process |
| ID | W3-GROUP-C-PLATFORM-20261224 |
| วันตรวจ | 24 ธันวาคม 2569 เวลาไทย |
| ผู้ดูแลสายงาน | Orchestration |
| Owner | BBX19 |
| Maker | Codex ในฐานะผู้รวบรวมผลสำรวจ |
| ฐานตรวจ | [refactor/v0.2 · e0a63bb](https://github.com/BBXDOO/W3_HB_team_BXCGICOG/commit/e0a63bb894f49fed5243c379c8a89729f8ce0a1c) |

## Head — ขอบเขต

สำรวจจากโครงสร้างสาขาทำงาน เทมเพลต YAML และทะเบียนของ Orchestration โดยรัน CLI ของ Orchestration สำหรับรายการเครื่องมือและ adapter จริง ยอด workflow เป็นจำนวนไฟล์ที่ประกาศ trigger ตามชนิดเหตุการณ์ โดยหนึ่งไฟล์อาจปรากฏได้หลายชนิด ยอดรายงานเป็นจำนวนไฟล์ที่ Git ติดตามในพื้นที่ที่ระบุ รวม README และไฟล์จองพื้นที่ ขอบเขตรอบนี้คือเส้นทางและหลักฐานในรีโป้ หมวด Discussions และสมาชิก GitHub ที่ตั้งค่าบนบริการยังอยู่นอกผลตรวจนี้

## Body — เส้นทางหลัก 4 ประเภท

| เส้นทาง | ทางเข้าและจำนวนที่พบ | วิธีติดตาม |
|---|---|---|
| Issue | เทมเพลต GitHub 1 แบบ [Decision Request](../.github/ISSUE_TEMPLATE/decision-request.md) และ [เทมเพลต Origin ภาษาไทย](../docs/templates/origin/ISSUE_TEMPLATE_TH.md) แยกอีก 1 แบบ พบ 5 workflow ที่ประกาศ `issues` และ 3 ที่ประกาศ `issue_comment` | ตรวจ label และเงื่อนไขใน [Decision Router](../.github/workflows/decision-module-router.yml), [Origin cycle](../.github/workflows/origin-agent-cycle.yml), [IGPO intake](../.github/workflows/igpo-external-intake.yml), [Auto Responder](../.github/workflows/w3_agent_autorespond.yml) และ [IGET](../.github/workflows/iget.yml) ก่อนตามใบงานหรือหลักฐานปลายทาง |
| Report | พบทั้งรายงานจากวงจรคำร้อง เอกสาร audit ผลทดสอบ และหลักฐาน runtime ตามตารางด้านล่าง | เริ่มที่รหัสคำร้อง ตาม `requests/results` และ `repo_events` กลับไปยัง task, verification และ check-in ตัวเชื่อม [report_navigation](../tools/report_navigation.py) สร้างลิงก์จากผลไปยังแหล่งเกี่ยวข้อง |
| Pull request | เทมเพลต root [1 แบบ](../.github/PULL_REQUEST_TEMPLATE.md) มีประเภทการเปลี่ยนแปลง 6 ช่อง พบ 12 workflow ที่ประกาศ `pull_request` และ 2 ที่ประกาศ `pull_request_target` | ตรวจ base/head, ประเภทการเปลี่ยน, Issue ที่เกี่ยวข้อง, checklist และผล Actions ตาม filter ของแต่ละไฟล์ ตัวอย่าง [W3 Agent CI](../.github/workflows/w3_agent_ci.yml) และ [Runtime Artifact](../.github/workflows/runtime-artifact.yml) |
| Discussion | ไม่พบ workflow ที่ประกาศ `discussion` หรือ `discussion_comment` ในโฟลเดอร์ workflow ของรีโป้ พบ [Discussion Relay](../.github/workflows/w3agent-discussion-relay.yml) แบบ manual 1 เส้นทาง | กรอกเลข Discussion, Gemini หรือ DeepSeek, ที่มาของคำตอบ และข้อความ ระบบ preview เป็นค่าเริ่มต้น การเผยแพร่ต้องเลือก publish จำนวนหมวดใน GitHub UI และผลโพสต์สดยังไม่ได้ตรวจในรอบนี้ |

ใบงานแพลตฟอร์มใช้ [W3 Request Cycle](../.github/workflows/w3_request_cycle.yml) รับงานจาก `requests/` แล้ว [Orchestration](../workflows/orchestration/README.md) ทำ assignment, handoff, verification และส่งคืนตามข้อกำหนดของงาน ตัวอย่างที่พิสูจน์ครบคือ [วงจร ChatGPT signal round-trip](../repo_events/RQ-CHATGPT-SIGNAL-ROUNDTRIP-20261224-001_EXECUTION.md) ซึ่งผ่านการตรวจรับและปิดแล้ว

## Movement — เครื่องมือและผลที่นำไปใช้ได้

รัน `python -m tools.orchestration_support --inventory` พบไฟล์ Python 39 รายการใน `tools/` และ `--list` พบ adapter 7 รายการ แบ่งเป็น TOOL 2 รายการและ SPECIALIST 5 รายการ การสำรวจรายการนี้อ่านโครงสร้างและทะเบียนของ host

| หน้าที่ | รายการใน `tools/` |
|---|---|
| รับงาน ส่งงาน และคืนผล | `request_cycle.py`, `runtime_circuit_intake.py`, `orchestration_support.py`, `report_navigation.py`, `human_callback.py`, `human_callback_event.py`, `human_callback_legacy.py` |
| ประสาน Origin และติดตามขอบเขต | `origin_cycle.py`, `origin_collaboration.py`, `origin_support.py`, `bbex_core_anchor.py`, `psp2_pr_router.py`, `redr_structure_reader.py` |
| ตรวจโครงสร้างและความครบถ้วน | `check_portable_paths.py`, `validate_metadata.py`, `validate_json_schemas.py`, `validate_modules.py`, `validate_runtime_log.py`, `file_integrity_check.py`, `dtml_security_scanner.py`, `run_audit.py` |
| สร้างเอกสารและสรุปผล | `w3_document_allocator.py`, `document_creation_flow.py`, `copilot_inspection_summary.py`, `send_integrity_report.py` |
| บันทึกประวัติและการใช้งาน | `lrc2_recorder.py`, `memory_manager.py`, `tool_usage_log.py` |
| MPCP และงานสังเกตการณ์ | `mpcp_condien.py`, `mpcp_papers.py`, `mpcp_sandbox.py`, `run_hospitication.py` |
| จุดเรียกงานและทดสอบระบบ | `w3api.py`, `w3run.py`, `w3_toolbox.py`, `w3_agent_ci.py`, `smoke_api_ecs_orchestration.py`, `smoke_test.py`, `test_check_portable_paths.py` |

- **TOOL ที่ Orchestration เรียกเป็นตัวช่วยได้** ได้แก่ `check_portable_paths.py` สำหรับตรวจพาธ และ `validate_metadata.py` สำหรับตรวจ metadata การอนุมัติ
- **SPECIALIST ที่ลงทะเบียนตรวจไฟล์ได้** ได้แก่ ChatGPT, Gemini, Grok, DeepSeek และ Copilot-Gm ผ่าน `origin-review:<ชื่อ>` ความสามารถที่ลงทะเบียนไว้คือ `file_review` คู่ตรวจยังขึ้นกับสิทธิ์อ่านพาธและความพร้อม ส่วน Cast มีทางรับงานเชิงโครงสร้างผ่านตัวเรียก runtime ของตัวเอง
- **Workbench อีก 8 พื้นที่** ได้แก่ Android APK (ลายเซ็นและ manifest), Android WebView (layout), Artifact Handoff (ส่งและตรวจไฟล์), Battle Flow (logic เกม), IGPO Evidence Catalog (ค้นหลักฐาน), RAMS README Assistant (ตรวจและช่วยทำ README), REA MCP Probe (ทดสอบ MCP), System Inspection (รันชุดตรวจระบบ) ดู [พาธเครื่องมือ](../w3_tool_store/agent_workbench/tools/) และ [ผลรันก่อนหน้า](../system_observations/W3_GROUP_A_BRANCH_RECHECK_20261224_TH.md)
- **ทะเบียน W3 มี 13 รายการ** จาก [modules/registry.json](../modules/registry.json) ในกลุ่มที่ขอเทียบ DeepSeek รับงานวางแผนและขยายระบบ, Copilot-Gm รับงานนโยบายและ audit, Gemini รับงานตรวจหลักฐาน และ Cast รับงานตีความและตรวจโครงสร้าง การนับนี้อ้างทะเบียน W3

### ที่เก็บรายงานและเส้นทางย้อนตรวจ

| พื้นที่ | ไฟล์ใน snapshot | ใช้ตามหา |
|---|---:|---|
| [docs/reports](../docs/reports/) | 16 | audit, sanity, integrity และเอกสารความพร้อม |
| [system_observations](../system_observations/) | 7 | สรุปผลทดสอบและข้อสังเกตข้ามระบบ |
| [reports](../reports/) | 6 | ผลเฉพาะงานและรายงานปฏิบัติการ |
| [requests/results](../requests/results/) | 27 | ผลคำร้องที่ผูกกับ request ID และ artifact |
| [repo_events](../repo_events/) | 620 | เหตุการณ์, receipt, task, log และหลักฐาน runtime |
| [full_moon_analysis](../full_moon_analysis/) | 2 ก่อนรายงานนี้ | พื้นที่วิเคราะห์ระดับแพลตฟอร์ม |
| [BBEX-Core/public/narative_analysis](../BBEX-Core/public/narative_analysis/) · [fbd_reports](../fbd_reports/) · [narrative_reports](../narrative_reports/) | พื้นที่ละ 1 | แต่ละพื้นที่มีไฟล์จอง `.gitkeep` ใน snapshot |

เมื่อต้องย้อนจากรายงานหนึ่งฉบับ ให้เริ่มจาก request ID หรือ run ID แล้วเปิด source request → execution event → ผลและ artifact → verification → check-in หรือ callback เมื่อมี การตรวจครั้งนี้ได้แผนที่และรายการเครื่องมือจาก CLI ของ Orchestration ส่วนรายงานฉบับนี้รวบรวมโดยผู้ตรวจและยังไม่มี task ID ของใบงานกลุ่ม C ในวงจร
