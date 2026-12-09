Name : Origins Tools Support
AM Ⅱ - BUILD : เครื่องมือสนับสนุนโมดูลตัวแทน
ID : IGPO-ORIGIN-TOOLS-001
≡ Br1ra - RAMS

## Body

พื้นที่รวมรายการเครื่องมือให้ Orchestration เรียกช่วยโมดูลปลายทางหลังส่งมอบคำร้องแล้ว Orchestration รับบทคู่โมดูลในวงจรเดิม โดยคงตัวตน หลักฐาน และสิทธิ์ของแต่ละฝ่าย

## วิธีใช้

1. ตรวจ Origin และขอบเขตงานจากช่องรับและ IDP ที่ host ใช้จริง
2. ส่งคำร้องให้โมดูลปลายทางก่อน เก็บรหัสงานเดียวกันตลอดสาย
3. ถ้าปลายทางขาดเครื่องมือ ให้เลือกจากเมนูและใช้สิทธิ์ของคู่สนับสนุนตามขอบเขตที่ host ยืนยัน
4. ตรวจผลจากไฟล์หรือ receipt จริง แล้วคืนผลกลับวงจรเดิม

## Movement

- M1 — [menulist_flash](menulist_flash.md)
- M2 — [Agent Workbench](../agent_workbench/README.md) · [Orchestration support](../../tools/orchestration_support.py) · [รายงานทดลอง](../../BBEX-Core/public/recheak_igpo/IGPO-ORIGIN-PILOT-001.md)

OWNER — BBX19  
MAKER — Codex
