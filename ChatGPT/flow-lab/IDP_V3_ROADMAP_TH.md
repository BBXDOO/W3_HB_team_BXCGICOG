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
