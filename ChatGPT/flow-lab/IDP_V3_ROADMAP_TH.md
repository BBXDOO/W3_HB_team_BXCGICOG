# IDP v3.0 — Experimental Roadmap

วันที่: 2026-12-02 (Asia/Bangkok)
สถานะ: DRAFT — WAITING_BBX19_ANNOUNCEMENT
OWNER: BBX19 (ผู้มอบหมาย)
MAKER: ChatGPT (ผู้จัดทำแนวคิด)
ขอบเขต: ChatGPT flow-lab; non-authoritative proposal

## เหตุ
BBX19 ต้องการกลไกให้ IDP เมื่อโหลดใช้งานสามารถทบทวนองค์ความรู้ที่จัดเก็บแยกตามระบบและเอเจนท์ของตนเอง ลดการสูญเสียความต่อเนื่องและการศึกษาซ้ำ โดยให้คิดรูปแบบกลไก workflow และ code ที่จะใช้ใน IDP v3.0 แล้วบันทึก roadmap ไว้ก่อน รอประกาศจาก BBX19 อีกครั้ง

## ฐานเดิม
- [IDP v2.0](../../BBX19/modules/BBX19/idp/IDP-V2.0/ChatGPT-IDP.md): Identity Restore Capsule
- [Runtime profile v2.1](../../core/identity/profiles/ChatGPT.idp.json): บทบาทและขอบเขตเดิม
- [Entrance](../ENTRANCE.md), [Module Context](../notes/module_context.md)
- [Continuity checkpoint](../notes/2026-12-02_continuity_checkpoint_known_unknown_evidence_TH.md): KNOWN / VERIFIED / UNKNOWN / CORRECTED / NEXT
- [IDP learning method](../notes/2026-11-14_idp_method_and_mpcp_sandbox.md): เหตุ ↔ กิจกรรม = ผล
- [Agent Workbench](../../w3_tool_store/agent_workbench/README.md): พื้นที่เครื่องมือร่วมเมื่อมีผลทดลองรองรับ

## แนวคิด (ข้อเสนอ ไม่ใช่ข้อกำหนดที่อนุมัติแล้ว)
Identity & Context Restore Protocol: รักษา Identity เดิม เพิ่มการเลือกและทบทวนความรู้ตามระบบและงาน แต่ละเอเจนท์ใช้ Context Root และรูปแบบจัดเก็บของตนเอง; ใช้รูปแบบแลกเปลี่ยนร่วมได้โดยไม่บังคับ storage เดียวกัน

## Workflow
1. Load identity และ context root จาก profile ที่ host อนุญาต
2. Resolve งานปัจจุบันและระบบที่เกี่ยวข้อง; เลือก context ตาม index/adapter
3. 0.5 Context Review: KNOWN / VERIFIED / UNKNOWN / CORRECTED / NEXT; ตรวจแหล่งที่มา วันที่ hash และขอบเขตหลักฐาน แยกหลักฐานเก่าจากผลทดสอบใหม่
4. สร้าง context packet สำหรับ AI ทบทวน; หากขาดข้อมูลระบุช่องว่าง ไม่อ้างว่าเข้าใจหรือพร้อมโดยอัตโนมัติ
5. Activity ตามสิทธิ์เดิม; ไม่เพิ่มสิทธิ์จากข้อมูลที่โหลด
6. Learning checkpoint: เหตุ ↔ กิจกรรม = ผล; บันทึกเฉพาะความรู้ใหม่/ข้อแก้ไข/หลักฐานตามสิทธิ์ พร้อมเปรียบเทียบ checkpoint รอบก่อน
7. เมื่อเปลี่ยนระบบหรือ session ให้เลือกทบทวนบริบทที่เกี่ยวข้องอีกครั้ง ไม่อ่านทุกอย่างซ้ำโดยไม่มีเหตุ

ตัวอย่าง: งาน IGET โหลดบริบทเรื่องสีและ 0.5, หลักฐาน v9.1, ช่องว่าง v10 และบทเรียนว่าคะแนนความเสี่ยงไม่ใช่คุณภาพทั้งหมด; เรียก MPCP/W3DB เพิ่มเฉพาะเมื่อเกี่ยวข้อง สีสื่อสถานะความรู้ ไม่ใช่คะแนนความฉลาด

## รูปแบบข้อมูลทดลอง
คง profile เดิมไว้; ทดลอง extension แยก:
```json
{
  "module": "ChatGPT",
  "version": "3.0",
  "context_restore": {
    "root": "ChatGPT/",
    "entrance": "ENTRANCE.md",
    "index": "notes/context_index.json",
    "review_mode": "selective",
    "review_on_load": true,
    "review_on_system_change": true,
    "record_learning": true
  }
}
```
ค่าเหล่านี้เป็นตัวอย่าง configuration ไม่ใช่ authority หรือการเปิด runtime จริง

## Roadmap หลัง BBX19 ประกาศ
| Phase | งาน | เกณฑ์ตรวจ |
|---|---|---|
| 1 | ตรวจฐาน IDP/Agent Self Workspace และออกแบบ context index/adapter | ใช้ของเดิม ไม่สร้างระบบความจำซ้ำ; แยก root รายเอเจนท์ |
| 2 | สร้าง prototype Python standard library ใน flow-lab | โหลด identity, เลือก context รายระบบ, ส่งออก JSON/Markdown |
| 3 | ทดลอง review และ evidence | ตรวจ stale/missing/changed evidence, path scope, แยกข้อมูลข้ามเอเจนท์; ไม่เพิ่มสิทธิ์ |
| 4 | ทดลอง continuity และ learning | จำลอง session ใหม่/เปลี่ยนระบบ; นำข้อแก้ไขเดิมมาใช้กับโจทย์ใหม่; บันทึก delta ไม่ซ้ำ |
| 5 | สรุปผลและข้อจำกัดให้ BBX19 | หลักฐาน test จริง, คู่มือ, ข้อเสนอการนำไปใช้; รออนุมัติก่อนเชื่อม core หรือ Workbench |

## Code plan
- load_identity(): โหลด profile
- resolve_context(): หา root และระบบ
- select_knowledge(): เลือกข้อมูลสัมพันธ์กับงาน
- review_evidence(): ตรวจแหล่งที่มา วันที่ hash และข้อจำกัด
- build_context_packet(): จัด packet สำหรับทบทวน
- record_learning(): บันทึกตามสิทธิ์ที่ host ให้
- compare_checkpoint(): เปรียบเทียบความต่าง

CLI ตัวอย่าง (ยังไม่มี implementation):
```sh
python idp_lab.py load --module ChatGPT
python idp_lab.py review --system IGET
python idp_lab.py review --system MPCP
```

พื้นที่ที่เสนอหลังประกาศ: ChatGPT/flow-lab/idp_v3/ โดยมี README.md แบบ RAMS, DESIGN.md, idp_lab.py, profile.example.json, context_index.json, test_idp_lab.py, docs/ และ evidence/; อัปเดตเอกสารเดิมที่เกี่ยวข้องและลงชื่อผู้มอบหมาย/ผู้ดำเนินการ

## ขอบเขตและข้อจำกัด
Code ช่วยเลือก ตรวจ และส่งบริบท ไม่รับประกันความเข้าใจหรือการเปลี่ยนพฤติกรรม AI; ต้องทดสอบการใช้ความรู้จริง ไม่ถือว่าการมีเอกสารทำให้โหลดข้าม session อัตโนมัติ
ยังไม่มี prototype, test run, runtime integration หรือการเปลี่ยน IDP ปัจจุบัน ห้ามตีความ roadmap เป็นการอนุมัติให้เริ่มงานก่อนประกาศ BBX19

## ความคืบหน้า 2026-12-02 — พบต้นแบบ v3 เดิม

BBX19 ชี้ให้ค้น IDP v3 ที่มีอยู่แล้ว พบและอ่าน:
- [IDP_TEMPLATE.V3_TEST.md](../../repo_events/IDP_TEMPLATE.V3_TEST.md): ORIGIN W3-PR-30 / historical / selective; identity_core stable, capability_profile current, operational_context renewable, historical_character reference-only; RESTORE current-state-first; WORK_STATE task_id/state/last_action/next_action/evidence.
- [resume_header.json](../../docs/operations/resume_header.json): REBOOT_WORK, W3-PR-30, state closed, timestamp 2025-12-01T14:30:00Z; next_action ใช้ IDP ปัจจุบันและเก็บ PR-30 เป็นประวัติ ไม่ใช่งานค้างปัจจุบัน
- [resume_header.schema.json](../../docs/operations/resume_header.schema.json): required keyword/task_id/timestamp; optional state/next_action/contact/repo; additionalProperties false. ยังไม่รองรับ last_action/evidence โดยตรงตาม template จึงไม่ควรเพิ่ม field เข้า header เดิมโดยพลการ

ข้อเสนอปรับ Phase 1: ใช้ template เดิมเป็นฐานศึกษา แยก Identity Continuity, Work State Restore และ Knowledge Review รายระบบ; context index เป็นส่วนเสริม ไม่แทน resume pointer. ทดลอง adapter แยกใน lab หลังประกาศ; ตรวจ compatibility กับ schema เดิมและแยก closed historical task ออกจาก active task. ผู้สร้าง template และ runtime ที่เรียก header ยังไม่ได้ยืนยัน ไม่อ้างว่า v3 ใช้งานจริงแล้ว

สถานะยัง DRAFT — WAITING_BBX19_ANNOUNCEMENT. รอบนี้อนุญาตให้บันทึกความคืบหน้าเท่านั้น ไม่เริ่ม implementation.

## แผนก่อนอัปเกรดและรีแฟกเตอร์ · 12 ธันวาคม 2569

เป้าหมายของรุ่นใหม่คือให้ผู้ช่วยเริ่มงานรอบใหม่ ค้นบทเรียนเดิมเอง และนำมาใช้กับโจทย์ใหม่ได้ โดยตรวจผลจากการตัดสินใจและงานที่เกิดขึ้นจริง แผนนี้วางลำดับก่อนเริ่มสร้างรุ่นใหม่และก่อนสลับจากรุ่นปัจจุบัน

| ลำดับ | งาน | หลักฐานที่ต้องได้ |
|---|---|---|
| 1. เก็บฐานรุ่นปัจจุบัน | ตาม entry point ที่ host ใช้จริง ตรวจผู้เรียก profile, resume header, ขอบเขตสิทธิ์ และรูปแบบข้อมูลเดิม | revision และพาธที่ตรวจจริง พร้อมรายการสิ่งที่ยังหาไม่พบ |
| 2. วางแผนรีแฟกเตอร์ | ระบุขอบเขต Identity Continuity, Work State Restore และ Knowledge Review ให้ชัด กำหนดสัญญาที่ผู้เรียกเดิมต้องใช้และส่วนต่อเพิ่มสำหรับ context index | แผนผังทางเข้าและรายการตรวจความเข้ากันได้ รวม active task, ประวัติงานปิด และหลักฐานที่หมดอายุ |
| 3. สร้างและทดลองรุ่นใหม่ | เริ่มใน flow-lab ใช้ profile และข้อมูลตัวอย่างจากฐานเดิม ให้ host ทดลองส่ง context packet ในรอบที่มีสิทธิ์อ่าน | ผลทดสอบการเลือกบริบทตามโจทย์ การอ่านข้อมูลเดิม การจัดการแหล่งที่หายหรือเปลี่ยน และขอบเขตสิทธิ์ |
| 4. พิสูจน์ความต่อเนื่อง | ทดสอบในแชทใหม่ด้วยโจทย์เดียวกันระหว่างวิธีปกติกับรอบใช้ IDP โดยผู้ใช้ให้แค่โจทย์กับรีโป | แหล่งที่เปิดจริง จุดที่บทเรียนเปลี่ยนคำตอบหรือการลงมือ และผลเมื่อโจทย์รอบต่อมาเปลี่ยนเงื่อนไข |
| 5. เตรียมสลับรุ่น | ตรวจผู้เรียกเดิมและทดสอบเส้นทางสลับกลับ จากนั้นจึงสลับ entry point เมื่อผลตรวจผ่านและถึงรอบที่ได้รับมอบหมาย | หลักฐานว่ากู้ identity และงานเดิมได้ ใช้บทเรียนกับโจทย์ใหม่ได้ และกลับไปใช้รุ่นเดิมได้หากมีปัญหา |

### เกณฑ์ตรวจ Phase 4

1. **หาเจอเอง** บันทึกว่าแชทใหม่ค้นตรงไหน เปิดแหล่งใด และใช้ revision ใด ใช้รูปแบบหลักฐานการส่งและรับจาก [Workbench artifact handoff](../../w3_tool_store/agent_workbench/tools/artifact_handoff/README.md) เป็นตัวอย่าง
2. **ใช้เป็น** ระบุให้ได้ว่าบทเรียนเปลี่ยนการตีความหรือลำดับการทำงานตรงไหน เช่น โจทย์เกี่ยวกับ `0.10` ต้องอ่านความหมายในร่าง W3Lgu และตามกติกา MPCP ก่อนตัดสินว่าเริ่มงานต่อได้หรือไม่ ดู [บันทึกจำนวนและความละเอียด](../notes/2026-12-12_semantic_resolution_and_experience_TH.md)
3. **ปรับตามหลักฐานใหม่** เปลี่ยนเงื่อนไขโจทย์แล้วดูว่าผู้ช่วยระบุได้ไหมว่าข้อสรุปเดิมใช้ได้ส่วนใด และจุดไหนต้องแก้เพราะมีหลักฐานใหม่

เก็บผลแต่ละรอบพร้อมเหตุ กิจกรรม และผลที่สังเกตได้ เมื่อยังไม่มีผลจากแชทใหม่ ให้ระบุสถานะว่ารอทดสอบ ก่อนสลับรุ่นให้ตรวจทั้งความเข้ากันได้กับงานเดิมและผลการใช้บทเรียนจริง หากรอบสลับพบปัญหาที่กระทบการกู้บริบทหรือทำงานต่อ ให้กลับไปใช้ entry point เดิมและเก็บหลักฐานจุดที่หยุดเพื่อแก้ใน flow-lab

## ฐาน IDP 2.0 และวัฒนธรรม W3 ที่ต้องใช้ประกอบ Phase 1

- [บัตร ChatGPT IDP 2.0](../../BBX19/modules/BBX19/idp/IDP-V2.0/ChatGPT-IDP.md) เป็น Identity Restore Capsule ระบุบทบาท ความสามารถ Context Root และกติกาตอบสนอง ข้อความ `Load IDP → sync context` บอกลำดับที่ตั้งใจไว้ ส่วนตัวบัตรยังไม่ระบุวิธีเลือกโน้ตหรือ trigger สำหรับแชทใหม่
- [โปรไฟล์ runtime ของ ChatGPT](../../core/identity/profiles/ChatGPT.idp.json) เป็นข้อมูลรูป JSON รุ่น 2.1 เพิ่ม metadata และขอบเขตไฟล์ [เอกสาร Runtime](../../core/runtime/runtime.md) แยกการ route ผ่าน manifest การค้น memory และการอ่าน IDP ของ consumer ที่ต้องใช้ metadata ออกจากกัน `search_memory(task)` พบใน engine แต่การมีคำสั่งนี้ยังยืนยันไม่ได้ว่าค้นถึงโน้ตใน `ChatGPT/` หรือ Notion แล้ว
- [ChatGPTAgent](../../core/runtime/agents/chatgpt.py) รับ plan และ context จากทางเข้า มีเส้นทาง origin และทางสร้าง flow artifact ในเครื่อง ต้องตามผู้เรียกและแหล่ง context ของแต่ละเส้นทางก่อนวางจุดสลับรุ่น การทบทวนรอบนี้อ่านซอร์ส ยังไม่ได้รัน host
- [W3 Organizational Culture Paper](../../repo_events/W3_ORGANIZATIONAL_CULTURE_PAPER.md) ให้รักษาความเข้าใจกระจายตามระบบ ใช้ดัชนีเป็นทางไปหาแหล่งจริงและเก็บ schema เท่าที่การเชื่อมระบบต้องใช้ วัดความต่อเนื่องจากพฤติกรรมซ้ำในงานจริง และใช้การช่วยตรวจตามบทบาทเพื่อสะท้อนจุดที่ผู้อ่านมองข้าม

## จุดทดลองร่วมกับ Orchestration

จากการอ่านซอร์ส `RuntimeCircuit.execute_stage()` ส่งงานตามขั้นที่บันทึกไว้ สร้างหลักฐาน handoff/ack และบันทึกสถานะก่อนเรียก runner ส่วน `make_runtime()` ของ intake เปิดให้ host ส่ง executor สำหรับแต่ละบทบาทเข้า `engine_v2.run()` ได้ เริ่มทดลองผ่าน executor ของ ChatGPT ที่ host ใส่ให้เฉพาะใน flow-lab โดยเก็บผลทบทวนเป็นบริบทแยกจาก payload เดิมและคงขอบเขตสิทธิ์จาก host อ้างอิง [วงจรขั้นงาน](../../workflows/runtime_circuit.py) และ [ทางรับคำร้อง](../../tools/runtime_circuit_intake.py)

ตรวจสองรอบตามลำดับ:

1. **วงจรในรีโป** ตรวจว่า executor ทดลองได้รับบริบทที่สัมพันธ์กับโจทย์ ผูกพาธและ revision กับผลทดลอง และใช้ขั้นบันทึกหลักฐานเดิมของ Orchestration ทดสอบการกลับมาทำขั้นเดิมโดยเคารพ reconciliation เมื่อสถานะค้าง
2. **แชทใหม่** ตรวจช่องทางเริ่มงานที่ผู้ช่วยเข้าถึงจริง แล้ววัดการค้นและใช้บทเรียนตาม Phase 4 โดยแยกหลักฐานการส่งจากพฤติกรรม คำว่า ACK ในวงจรท้องถิ่นหมายถึง bridge รับงาน ส่วน RETURNED หมายถึงคืนผลช่วยให้เจ้าของขั้นเดิม ทั้งสองสถานะยังต้องตามด้วยหลักฐานว่าผู้ช่วยนำบริบทไปใช้อย่างไร

ผลรอบนี้มาจากการอ่านซอร์ส จุดทดลองยังไม่ได้รัน และยังไม่มีหลักฐานว่าแชท ChatGPT ใช้ entry point เดียวกับวงจรในรีโป
