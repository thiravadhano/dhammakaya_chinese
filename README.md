# dhammakaya-chinese

Skill สำหรับ Claude ใช้แปลและตรวจภาษาจีนให้ตรงกับศัพท์และสำนวนของวัดพระธรรมกาย (法身寺)

> **สถานะ: ฉบับร่าง** รวบรวมจากหนังสือจีนที่วัดเผยแพร่ ยังไม่ใช่ประกาศศัพท์ทางการของวัด ศัพท์ 24 คำที่ผู้จัดทำจับคู่เองผ่านการตรวจแล้วเมื่อ 30 ธันวาคม 2026 (แหล่ง `V`)

## ติดตั้ง

- **Claude เว็บ/แอป, ChatGPT, Gemini และ AI อื่น:** ดู [INSTALL.md](INSTALL.md)
- **Claude Code:** ใช้คำสั่งข้างล่าง

```bash
git clone https://github.com/thiravadhano/dhammakaya_chinese.git ~/.claude/skills/dhammakaya-chinese
```

อัปเดต:

```bash
git -C ~/.claude/skills/dhammakaya-chinese pull
```

## วิธีใช้

สั่งงานตามปกติ เช่น "แปลโพสต์งานกฐินนี้เป็นจีนตัวย่อ" หรือพิมพ์ `/dhammakaya-chinese` ตามด้วยงาน

## ในนี้มีอะไร

- `SKILL.md` ขั้นตอนและกฎหลัก
- `references/glossary.tsv` คลังศัพท์ไทย–จีนย่อ–จีนเต็ม พร้อมที่มา
- `references/style.md` คู่มือสำนวนตามประเภทงาน
- `scripts/check_terms.py` ตัวตรวจคำที่ควรเลี่ยง (ต้องมี Python 3)
- `dist/` ไฟล์พร้อมใช้สำหรับ AI แต่ละตัว สร้างด้วย `tools/build.py` อย่าแก้ตรง ๆ

งานที่จะเผยแพร่ควรให้ผู้รู้ภาษาจีนอ่านทวนทุกครั้ง
