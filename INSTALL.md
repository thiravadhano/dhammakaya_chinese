# วิธีติดตั้ง

ข้อมูลเมนูตรวจจากหน้าช่วยเหลือทางการเมื่อ 30 ธันวาคม 2026 ยังไม่ได้ทดลองกดในบัญชีจริงทุกแบบ หน้าจอของท่านอาจต่างไปเล็กน้อย

## เลือกไฟล์ให้ตรงกับที่ใช้

| ใช้อะไร | ไฟล์ใน `dist/` |
|---|---|
| Claude (เว็บ/แอป) | `dhammakaya-chinese.zip` |
| ChatGPT Business, Enterprise, Healthcare, Edu | `dhammakaya-chinese.zip` |
| ChatGPT ส่วนตัว (Free, Go, Plus, Pro) | `instructions.md`, `glossary.md`, `style.md`, `dhamma-lists.md` |
| Gemini (เว็บ หรือแอปบน Mac) | แตก `dhammakaya-chinese.zip` แล้วใช้โฟลเดอร์ข้างใน |
| AI อื่น หรือใช้ครั้งเดียว | `all-in-one.md` |
| Claude Code | ดู [README](README.md) |

ดาวน์โหลด: เปิดไฟล์ในหน้า GitHub แล้วกดปุ่ม Download raw file

## Claude (เว็บและแอป)

ใช้ได้ทุกแพ็กเกจ รวม Free

1. เปิด Settings > Capabilities แล้วเปิด **Code execution and file creation** (ในองค์กร ผู้ดูแลเป็นคนเปิด)
2. เปิด **Plugins** ในแถบข้าง > **Add** > **Upload plugin** แล้วเลือก `dhammakaya-chinese.zip`
   - ถ้าแถบข้างยังเป็น **Customize**: Customize > Skills > **+** > **Create skill** > **Upload a skill**
3. เปิดสวิตช์ของ skill แล้วเริ่มแชตใหม่

แพ็กเกจ Team และ Enterprise แชร์ skill ให้คนในองค์กรได้จากเมนู **...** > **Share**

[คู่มือของ Claude](https://support.claude.com/en/articles/12512180-using-skills-in-claude)

## ChatGPT

> Custom GPT ปิดบริการไปแล้วเมื่อ 11 ธันวาคม 2026 (บางองค์กรได้ผ่อนผันถึง 28 กุมภาพันธ์ 2027) จึงไม่แนะนำให้สร้าง

**Business, Enterprise, Healthcare, Edu** (ผู้ดูแลต้องอนุญาตให้อัปโหลด skill)

1. **Plugins** ในแถบข้าง > แท็บ **Skills** > **Add** > **Upload from your computer**
2. เลือก `dhammakaya-chinese.zip` แล้วรอระบบสแกน
   - หน้าช่วยเหลือไม่ได้ระบุชนิดไฟล์ ถ้าไม่รับ zip ให้ใช้วิธี Project ข้างล่าง

**บัญชีส่วนตัว** ใช้ Project

1. สร้าง Project ใหม่ ชื่อ เช่น "แปลจีน วัดพระธรรมกาย"
2. วางเนื้อหาทั้งหมดของ `instructions.md` ในช่องคำสั่งของ Project
3. เพิ่ม `glossary.md`, `style.md` และ `dhamma-lists.md` เป็นไฟล์ของ Project
4. แปลงานในแชตที่อยู่ใน Project นั้นเท่านั้น

[Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) · [การปิด Custom GPT](https://help.openai.com/en/articles/8554397-creating-a-gpt)

## Gemini

> บัญชีส่วนตัว: Gem เปลี่ยนเป็น skill แล้ว และ Google กำหนดถอด Gem ออกเมื่อ 17 ธันวาคม 2026 บัญชีองค์กรจะเปลี่ยนเดือนมีนาคม 2027 และบัญชีสถานศึกษาเดือนมิถุนายน 2027

1. แตก `dhammakaya-chinese.zip` จะได้โฟลเดอร์ `dhammakaya-chinese` **อย่าเปลี่ยนชื่อโฟลเดอร์**
2. ใน Gemini บนเว็บหรือแอปบน Mac เปิด **Customize** > **Skills** > **Create** แล้วเลือกอัปโหลดโฟลเดอร์นั้น
   - ถ้ารับเฉพาะ `SKILL.md`: อัปโหลดไฟล์นั้นก่อน แล้วใช้ **More options** > **Replace skill** เพื่ออัปโหลดทั้งโฟลเดอร์ ไม่อย่างนั้นจะไม่มีคลังศัพท์
3. ถ้าบัญชียังไม่มี Skills แต่ยังมี Gems: สร้าง Gem วาง `instructions.md` ในช่องคำสั่ง แล้วเพิ่ม `glossary.md`, `style.md` และ `dhamma-lists.md` ใน Knowledge

[การเปลี่ยนจาก Gem เป็น skill](https://support.google.com/gemini/answer/18560919?hl=en)

## AI อื่น หรือใช้ครั้งเดียว

แนบ `all-in-one.md` ในแชต (งานธรรมะเป็นหมวดให้แนบ `dhamma-lists.md` เพิ่ม) แล้วสั่งว่า

> ทำตามคำสั่งในไฟล์ที่แนบ แปลข้อความนี้เป็นจีนตัวย่อ:

## ทดสอบหลังติดตั้ง

สั่งในแชตใหม่:

> แปลเป็นจีนตัวย่อ: ขอเชิญร่วมพิธีตักบาตรที่มหาวิหารพระมงคลเทพมุนี แล้วไปอาคาร 100 ปีคุณยายอาจารย์

คำแปลต้องมี **供养托钵仪式**, **祖师纪念堂** และ **老奶奶百年纪念大楼** สามคำนี้มีเฉพาะในคลังศัพท์ ถ้าขาดคำใด แปลว่า AI อาจไม่ได้เปิดคลังศัพท์ ให้ตรวจว่าแนบไฟล์ครบ

## เมื่อศัพท์เปลี่ยน

นอกจาก Claude Code ทุกแบบต้องดาวน์โหลดไฟล์ใหม่ไปแทนของเดิมเอง ผู้ดูแล repo แก้ `references/` แล้วรัน `python3 -B tools/build.py` เพื่อสร้าง `dist/` ใหม่
