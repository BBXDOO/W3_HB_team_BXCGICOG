---
AM_TYPE: III
ROLE: USAGE_GUIDE
GROUP: CONTINUE
DERIVED_FROM:
  - docs/guides/W3API_TERMUX_GUIDE_TH.md
  - iget/README.md
  - docs/guides/ORIGIN_COLLABORATION_TH.md
  - docs/guides/IGPO_TH.md
OWNER: BBX19
---

# สายส่งงานผ่าน Issue ของ W3

ผู้จัดทำ Codex · ผู้ดูแล BBX19 · ตรวจเทียบ `refactor/v0.2` วันที่ 13 ธันวาคม 2026

## จุดประสงค์

ใช้เลือกช่องทางส่งงานที่ W3 มีอยู่แล้ว ก่อนออกแบบเทมเพลต ตัวรับคำขอ หรือกระทู้เพิ่ม คู่มือนี้รวมวิธีใช้ คำสั่ง และตำแหน่งหลักฐานของสี่สาย ตัวอย่างที่เปิด Issue หรือส่ง Comment จริงอาจปลุก GitHub Actions และสร้างบันทึกในรีโป ให้ทดลองเฉพาะเมื่อมีงานที่ต้องการส่งจริง

## เลือกสายให้ตรงงาน

| สาย | จุดเข้า | ตัวรับ | หลักฐานที่ต้องดู |
|---|---|---|---|
| 1. W3API ผ่าน Termux | คำสั่งบนมือถือ หรือ Issue ที่ Worker ใช้อ่าน brief | `tools/w3api.py` → gateway ในเครื่อง | ผลจาก `/w3/cross` และรายงานที่ Worker ส่งคืน |
| 2. IGET Issue Dispatch | brief จาก Termux | IGET v10 preview → `gh` → GitHub Issue | URL ของ Issue และบันทึกในเครื่องเมื่อเลือกเก็บ |
| 3. Origin ผ่าน Issue/Comment | ข้อความเจ้าของ GitHub พร้อมบล็อก `w3-origin` | Origin work cycle → โมดูลตัวแทนในรีโป | receipt, log และผลตรวจใต้ `repo_events/origin_agents/` |
| 4. IGPO จากภายนอก | เปิด Issue ใหม่จาก W3.io หรือหน้า Issues | IGPO external intake → Hospitication → Orchestration → Origin | งาน `IGPO-ISSUE-<เลข Issue>` และลิงก์หลักฐาน |

## 1. ส่ง brief เข้า W3API ผ่าน Termux

ใช้เมื่อจะเรียก gateway ในมือถือเพื่อตรวจหรืออ่านรายงาน หากงานเริ่มจาก Issue ให้ Worker อ่าน brief แล้วใช้ข้อมูลที่ได้รับมอบหมายเรียก gateway

1. เปิด Termux ที่มี checkout ของ W3 และติดตั้ง dependency ของ runtime แล้ว
2. เปิด gateway ใน session แรก

~~~bash
cd ~/W3_HB_team_BXCGICOG
python -m uvicorn w3_api.main:app --host 127.0.0.1 --port 8000
~~~

3. เปิดอีก session ที่รูทรีโป ตรวจ health แล้วส่งตัวอย่าง brief แบบสังเกตผล

~~~bash
python tools/w3api.py health
python tools/w3api.py review REDR memory --contract observe_only
~~~

4. อ่านผลที่ CLI คืนมา หากต้องส่งต่อให้แนบผลหรือพาธรายงานในช่องทางที่งานกำหนด

**เทมเพลต brief ใน Issue** · เปลี่ยน Worker, พาธ และผลที่ต้องการให้ตรงงาน

~~~markdown
# Brief
## Worker
Cast
## Paired Worker
ChatGPT
## Target
tools/w3api.py
## Task
ตรวจรูปแบบผลจาก gateway แล้วสรุปวิธีอ่าน
## Scope
report-only
## Expected Output
สรุปผล พร้อมพาธและหลักฐานที่ใช้ตรวจ
## Boundary / Do Not
ห้ามแก้ runtime หรือไฟล์เครื่องมือ
~~~

ตัวอย่างจริงใช้ขอบเขตที่อนุญาตให้เขียนคู่มือและระบุ allowed write path ไว้ชัดเจน ดู [Issue #242](https://github.com/BBXDOO/W3_HB_team_BXCGICOG/issues/242) และ [คู่มือ W3API บน Termux](W3API_TERMUX_GUIDE_TH.md) URL ของ helper ชี้ไปที่ loopback ในเครื่อง ยังไม่มีหลักฐานในไฟล์อ้างอิงชุดนี้ว่า GitHub Issue เรียก gateway บนมือถือให้อัตโนมัติ

## 2. สร้าง Issue จาก brief ด้วย IGET

ใช้เมื่อจะเปลี่ยน brief สั้นให้เป็น Issue ที่ตรวจย้อนกลับได้ IGET สร้างหัวข้อใน body สำหรับต้นทาง เจตนา เป้าหมาย ความเสี่ยง การอนุมัติ โมดูลที่เสนอ ขอบเขต และผลที่ต้องส่งกลับ

1. ใช้ Python ที่รูทรีโป ทดลองสร้าง body แบบไม่เปิด Issue

~~~bash
python -m iget issue new \
  --repo BBXDOO/W3_HB_team_BXCGICOG \
  --title "ตรวจรูปแบบรายงาน W3API" \
  --brief "ตรวจจากเอกสารเดิมแล้วสรุปผลพร้อมพาธอ้างอิง" \
  --target tools/w3api.py \
  --approval-required \
  --dry-run
~~~

2. อ่านร่างและแก้รายละเอียด หากจะส่งจริงให้ตรวจ `gh auth status` แล้วใช้คำสั่งเดิมโดยเอา `--dry-run` ออก ตอบยืนยันเมื่อ CLI ถาม หรือใช้ `python -m iget issue new` เพื่อกรอกทีละช่อง
3. เก็บ URL จากผลคำสั่ง ถ้าต้องการสำเนาในเครื่อง ให้เพิ่ม `--record-memory` ตอนส่งเพื่อเก็บ trace ที่ `iget/memory/issues.jsonl`
4. ติดตามการรับงานและผลในช่องทางที่ตกลงกับ Worker การเปิด Issue สำเร็จยืนยันการสร้าง Issue เท่านั้น ส่วน workflow `iget.yml` ใช้ตรวจ PR

ต้นแบบ body มาจาก [โค้ด Issue Dispatch](../../iget/issue_mode.py) และตัวอย่างการใช้จาก [IGET README](../../iget/README.md)

## 3. ส่งงานให้ Origin ผ่าน Issue หรือ Comment

ใช้เมื่อเจ้าของ GitHub ต้องการส่ง operation ที่โมดูลตัวแทนรองรับ เริ่มจากงานอ่านไฟล์เพื่อให้ตรวจผลได้โดยไม่แก้ไฟล์เป้าหมาย

1. ใช้บัญชีเจ้าของ GitHub เปิด Issue หรือเพิ่ม Comment ใน Issue ที่เกี่ยวข้อง
2. ระบุ `@Origin` เพียงเป้าหมายที่ต้องการ แล้ววาง JSON เฉพาะ payload ในบล็อก `w3-origin` ตามตัวอย่าง หากไม่ระบุ partner ระบบใช้ Orchestration เป็นคู่สนับสนุน
3. เปิด Actions ดู `Origin agent work cycles` แล้วติดตามผลใต้ `repo_events/origin_agents/<module>/`

~~~markdown
@ChatGPT

ขออ่านไฟล์ที่ระบุและคืนหลักฐานผลอ่านตามวงจร Origin

```w3-origin
{
  "operations": [
    {"action": "read", "path": "ChatGPT/README.md"}
  ]
}
```
~~~

เปิด `state.json` เพื่อดู receipt และ follow-up เปิด `logs/*.json` เพื่อดู operation ผลจริง และ `target_mutated` แล้วดู `collaboration/` หากต้องตรวจหลักฐานของคู่สนับสนุน ข้อความเจตนาอย่างเดียวเปิด follow-up โดยต้องมี payload สำหรับ operation ที่ต้องการให้ runtime ทำ สิทธิ์ตรวจจากตัวตนผู้ส่งและ IDP/ENV

ถ้างานเริ่มในรีโป ใช้เทมเพลตใบงานเต็มใน `requests/*.origin.json` ได้ ส่วน Issue/Comment ใช้เฉพาะ payload จึงควรเลือกจุดเข้าเพียงทางเดียวสำหรับงานเดียวกัน ดู [เทมเพลต Issue/Comment](../templates/origin/ISSUE_TEMPLATE_TH.md) · [คู่มือ Origin Collaboration](ORIGIN_COLLABORATION_TH.md) · [Workflow](../../.github/workflows/origin-agent-cycle.yml)

## 4. ส่งคำขอ IGPO จากภายนอก

ใช้กับงานรายงานโฟลเดอร์ ChatGPT ที่ IGPO เปิดไว้ ผู้ส่งใช้บัญชี GitHub ที่เปิด Issue ได้และได้รับอนุญาต `BBXDOO` ใช้ได้ตามค่าเริ่มต้น ส่วนบัญชีอื่นใช้รายการ `IGPO_ALLOWED_LOGINS` ของรีโป

1. เปิดรายการ IGPO บน W3.io หรือเข้า GitHub Issues แล้วเปิด Issue **ใหม่**
2. ใช้ชื่อด้านล่างตรงตามตัวพิมพ์และช่องว่าง ส่วน body ระบุวัตถุประสงค์สั้น ๆ และใช้เฉพาะข้อความที่เผยแพร่ได้

~~~text
ชื่อ Issue: IGPO: ChatGPT folder report
ข้อความตัวอย่าง: ขอรายงานรายการไฟล์และโฟลเดอร์ระดับบนของพื้นที่ ChatGPT ตามขอบเขต IGPO
~~~

3. ตรวจ Actions ที่ `IGPO external intake` แล้วค้นรหัส `IGPO-ISSUE-<เลข Issue>` ใน `repo_events/igpo/tasks/`
4. เปิดลิงก์หลักฐานจากบันทึกงาน หากขึ้น `COMPLETED` ให้ดูผลลัพธ์และหลักฐานคู่ตรวจ ถ้าไม่มีบันทึกให้ตรวจชื่อ Issue บัญชีผู้ส่ง และผล job ที่เกี่ยวข้อง

ตัวรับกำหนดพาธและ operation ของรายงานไว้ในระบบ ข้อความใน Issue ใช้อธิบายคำขอ สิทธิ์ของสายนี้ครอบคลุมรายงานที่เปิดไว้ สำหรับตรวจย้อนหลังให้เริ่มจาก [Issue #349](https://github.com/BBXDOO/W3_HB_team_BXCGICOG/issues/349) และ [Actions run ของกรณีนี้](https://github.com/BBXDOO/W3_HB_team_BXCGICOG/actions/runs/48266774078) ดูเพิ่มที่ [คู่มือ IGPO](IGPO_TH.md) และ [Workflow](../../.github/workflows/igpo-external-intake.yml)

## ก่อนเพิ่มช่องทางหรือเทมเพลตใหม่

- ถ้าต้องการเพียงเปิด Issue จากมือถือ ใช้รูปแบบ brief ของ IGET แล้วระบุผู้รับงานให้ชัด
- ถ้าต้องการให้โมดูลตัวแทนลงมือ ใช้ `w3-origin` กับ operations ที่รองรับ หากต้องการผลรายงาน IGPO จากภายนอก ให้ใช้ชื่อ Issue ที่ IGPO รับอยู่
- ถ้าต้องการขออนุมัติการตัดสินใจหรือนโยบาย ใช้ [Decision Request](../../.github/ISSUE_TEMPLATE/decision-request.md) กับ [Decision Module Router](../../.github/workflows/decision-module-router.yml) ซึ่งเป็นสายอนุมัติที่มีอยู่แล้ว
- ถ้าจะทดลอง Origin Community ให้เริ่มจากกระทู้เดิมและบันทึกแยกว่าต้นทางคือใคร ใครส่งต่อ และใบรับอยู่ที่ไหน การสนทนาผ่านเบราว์เซอร์กับใบรับจาก runtime เป็นหลักฐานคนละขั้น ดู [บันทึก Codex–Gemini](../../ChatGPT/notes/2026-12-12_igpo_external_pair_coordination_TH.md)
- คู่มือนี้อ้างอิงไฟล์และหลักฐานในรีโป การทำงานบนมือถือและการเชื่อม Origin ภายนอกแบบอัตโนมัติต้องตรวจด้วยการทดสอบของสายนั้น
