# W3 Group A · รันยืนยันบนสาขาทำงานและตรวจ Agent Workbench

| รายการ | ค่า |
|---|---|
| ID | W3-GROUP-A-BRANCH-RECHECK-20261224 |
| วันที่ | 24 ธันวาคม 2569 เวลาไทย |
| OWNER | BBX19 |
| MAKER | ChatGPT / Codex |
| ซอร์สที่ทดสอบ | [`8a2b2ce3ced5aa168a786c1eb8d6b6af1dc6b225`](https://github.com/BBXDOO/W3_HB_team_BXCGICOG/commit/8a2b2ce3ced5aa168a786c1eb8d6b6af1dc6b225) บน `refactor/v0.2` ณ เวลาเริ่มตรวจ |

## Body — รันยืนยันระบบย่อย

ดึงสาขาจาก GitHub มา checkout ในพื้นที่แยกและตรวจ SHA ก่อนรัน รัน pytest สำหรับไฟล์เดียวกับ [รายงาน 90 เคสเดิม](W3_GROUP_A_SUBSYSTEM_INSPECTION_20261224_TH.md) ผ่านทั้ง 90 เคสใน 4.77 วินาที มีคำเตือน deprecation จาก Starlette TestClient 1 รายการ ยอดนี้เป็นการรันซ้ำบนซอร์สที่ระบุคอมมิตได้

| ระบบ | ผ่าน |
|---|---:|
| W3-API | 21 |
| W3DB | 5 |
| EP_SIGNAL / Rytm | 16 |
| File.void | 5 |
| WX / BOX | 12 |
| Hospitication | 26 |
| G-State | 5 |

## Movement — ตรวจเครื่องมือและเส้นทางซ้ำ

พบเครื่องมือ 8 รายการใต้ `w3_tool_store/agent_workbench/tools` โดย 6 รายการมีผลรันตามขอบเขตด้านล่าง อีก 1 รายการตรวจได้บางส่วน และ 1 รายการยังรอ APK กับ SDK

| เครื่องมือหรือชุดทดลอง | หลักฐานรอบนี้ |
|---|---|
| RAMS README Assistant | pytest ผ่าน 4 เคส |
| Artifact Handoff | pytest ผ่าน 21 เคส รวม 14 เคสตรวจขอบเขต |
| System Inspection | pytest ผ่าน 8 เคส มี deprecation warning จาก `datetime.utcnow()` 4 รายการ |
| Battle Flow Probe | Node test ผ่าน 1 ไฟล์ ครอบคลุมการ์ด เฟส เทิร์น และการปฏิเสธค่าที่ไม่รองรับ |
| IGPO Evidence Catalog | เรียก `catalog.py --query 349` สำเร็จ ได้ 1 ระเบียน มีหลักฐานรับผล 1 รายการ |
| REA MCP Probe | Build REA 6.5.0 สำเร็จ เชื่อม MCP จริงพบรายการที่ประกาศ 207 เครื่องมือ เรียก 4 รายการสำเร็จ ตรวจ SQLite ตัวอย่างกับ W3OpenLand แบบ static และยืนยันว่าอินพุตตรงกันก่อนและหลัง |
| Android WebView Probe | ผ่าน smoke test เฉพาะหน้า Home ขนาด 393×873 ไม่มี JavaScript error หรือแนวนอนล้น ใช้ Chromium จาก npm ในสำเนาทดลองหลัง CDN ของ Playwright ตอบ 403 หน้าจอ Project, Battle และ Android WebView จริงยังรอตรวจ |
| Android APK Probe | รอตรวจลายเซ็นและ manifest รอบนี้ไม่มี APK ใน checkout และไม่มี Android SDK build-tools ในแซนด์บ็อกซ์ |
| ทดลอง EP_SIGNAL × MPCP และ Cross Routes | pytest ผ่าน 4 เคส รวมอยู่ในผล Workbench 37 เคส |

ชุด pytest ของ Workbench จบใน 3.78 วินาที ผลรวม 37 เคสจากการทดลอง 4, RAMS 4, Artifact Handoff 21 และ System Inspection 8 ส่วน Node test, CLI smoke test และการเรียก MCP วัดตามขอบเขตของแต่ละเครื่องมือ

### วิธีรันซ้ำ

```bash
python -m pytest -q -o addopts= w3_tool_store/agent_workbench/experiments/ep_signal_mpcp/test_{probe,cross_routes}.py w3_tool_store/agent_workbench/tools/rams_readme_assistant/test_rams_readme_assistant.py tests/test_{artifact_handoff,system_inspection}.py
node --test w3_tool_store/agent_workbench/tools/battle_flow_probe/battle_flow_probe.test.mjs
python w3_tool_store/agent_workbench/tools/igpo_evidence_catalog/catalog.py --query 349
```
