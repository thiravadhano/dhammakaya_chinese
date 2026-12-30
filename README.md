<p align="center">
  <img src="assets/banner.svg" alt="แปลจีน สำนวนวัดพระธรรมกาย: คลังศัพท์ไทย–จีน 165 คำ พร้อมคู่มือสำนวน ใช้กับ Claude, ChatGPT และ Gemini" width="100%">
</p>

<p align="center">
  <b>ช่วยให้ AI แปลและตรวจภาษาจีนด้วยศัพท์ที่วัดใช้จริง</b><br>
  法身寺中文翻译与审校 · 简体 / 繁體
</p>

<p align="center">
  <a href="INSTALL.md"><b>วิธีติดตั้ง</b></a> ·
  <a href="https://github.com/thiravadhano/dhammakaya_chinese/raw/main/dist/dhammakaya-chinese.zip"><b>ดาวน์โหลด skill</b></a> ·
  <a href="dist/glossary.md"><b>เปิดคลังศัพท์</b></a>
</p>

> [!NOTE]
> **ฉบับร่าง** รวบรวมจากหนังสือจีนที่วัดเผยแพร่ ยังไม่ใช่ประกาศศัพท์ทางการของวัด งานที่จะเผยแพร่ควรให้ผู้รู้ภาษาจีนอ่านทวนทุกครั้ง

## ต่างจากแปลทั่วไปอย่างไร

| ไทย | แปลตามตัว | ศัพท์ที่วัดใช้ |
|---|---|---|
| ทำบุญ | 做好事 | **修功德** |
| หยุดนิ่ง | 停止 | **静止 / 静定** |
| คุณครูไม่ใหญ่ | 小老师 | **不大老师** |
| ทอดกฐิน | 卡提那 | **功德衣法会** |
| ศูนย์กลางกายฐานที่ ๗ | 第七轮 | **身体中央第七点** |

**ตัวอย่างผลงาน**

> ขอเชิญกัลยาณมิตรทุกท่านร่วมพิธีตักบาตรและพิธีทอดกฐินที่วัดพระธรรมกาย
>
> 诚邀各位善友来法身寺参加供养托钵仪式与功德衣法会。

## เริ่มใช้งาน

| ท่านใช้อะไร | ทำอย่างไร |
|---|---|
| **Claude** เว็บ/แอป | [อัปโหลดไฟล์ skill](INSTALL.md#claude-เว็บและแอป) |
| **ChatGPT** | [ใช้ Skills หรือ Project](INSTALL.md#chatgpt) |
| **Gemini** | [อัปโหลดโฟลเดอร์ skill](INSTALL.md#gemini) |
| **AI อื่น** หรือใช้ครั้งเดียว | แนบ [all-in-one.md](dist/all-in-one.md) ในแชต |
| **Claude Code** | ใช้คำสั่งข้างล่าง |

```bash
git clone https://github.com/thiravadhano/dhammakaya_chinese.git ~/.claude/skills/dhammakaya-chinese
```

รับศัพท์ชุดใหม่:

```bash
git -C ~/.claude/skills/dhammakaya-chinese pull
```

## สั่งงานได้เลย

- "แปลโพสต์งานกฐินนี้เป็นจีนตัวย่อ"
- "แปลบทนำนั่งสมาธินี้เป็นจีนตัวเต็ม สำหรับสาธุชนไต้หวัน"
- "ตรวจภาษาจีนในกำหนดการนี้ว่าใช้ศัพท์ตรงกับวัดไหม"

## ศัพท์มาจากไหน

ทุกคำมีป้ายบอกที่มา

| ป้าย | ความหมาย | จำนวน |
|:---:|---|---:|
| `A` | คู่ไทย–จีนที่พิมพ์คู่กันในหนังสือ 修功德的语言 ภาษาหาบุญ (2025) พร้อมเลขหน้า | 135 |
| `B` | คู่ไทย–จีนในตำราหรือชื่อหนังสือเล่มอื่นของวัด | 6 |
| `V` | ผู้จัดทำจับคู่เอง และผ่านการตรวจเมื่อ 30 ธันวาคม 2026 | 24 |

<details>
<summary><b>โครงสร้างไฟล์ และวิธีแก้ศัพท์ (สำหรับผู้ดูแล)</b></summary>

<br>

| ไฟล์ | หน้าที่ |
|---|---|
| [`SKILL.md`](SKILL.md) | ขั้นตอนและกฎหลัก |
| [`references/glossary.tsv`](references/glossary.tsv) | คลังศัพท์ต้นฉบับ แก้ที่นี่ |
| [`references/style.md`](references/style.md) | คู่มือสำนวนตามประเภทงาน |
| [`scripts/check_terms.py`](scripts/check_terms.py) | ตัวตรวจคำที่ควรเลี่ยง (Python 3) |
| [`dist/`](dist) | ไฟล์พร้อมใช้ของ AI แต่ละตัว อย่าแก้ตรง ๆ |

เมื่อแก้ศัพท์แล้ว สร้างไฟล์ใน `dist/` ใหม่ด้วย

```bash
python3 -B tools/build.py
```

</details>

---

<p align="center">พบคำที่ขาดหรือไม่ตรง แจ้งได้ที่ <a href="https://github.com/thiravadhano/dhammakaya_chinese/issues">Issues</a></p>
