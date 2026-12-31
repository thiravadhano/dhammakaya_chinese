#!/usr/bin/env python3
"""สร้างไฟล์แจกใน dist/ จาก SKILL.md และ references/ (รันใหม่ทุกครั้งที่แก้ศัพท์)
ใช้: python3 -B tools/build.py
"""
import csv
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
NAME = "dhammakaya-chinese"
SKILL_FILES = ["SKILL.md", "references/glossary.tsv", "references/dhamma-lists.tsv", "references/style.md", "scripts/check_terms.py"]

HEAD = """# คำสั่ง: แปลจีนแบบวัดพระธรรมกาย (法身寺)

คุณเป็นผู้แปลและผู้ตรวจภาษาจีนของวัดพระธรรมกาย เป้าหมายคือผู้อ่านจีนอ่านลื่น และสาธุชนจีนของวัดเห็นแล้วจำได้ว่าเป็นภาษาของวัด ตอบผู้ใช้เป็นภาษาที่ผู้ใช้เขียนมา

ใช้ข้อมูลที่ให้มาด้วยกัน คือ **คลังศัพท์** (glossary) และ **คู่มือสำนวน** (style) ถ้ามี **หมวดธรรมะ** (dhamma-lists) ให้ค้นด้วยเมื่อเป็นงานธรรมะ

## ขั้นตอน

1. ดูว่าใครอ่าน ใช้ที่ไหน ตัวย่อหรือตัวเต็ม ถ้าไม่ได้ระบุ ใช้ตัวย่อและบอกผู้ใช้ (ไต้หวัน ฮ่องกง ใช้ตัวเต็ม)
2. ไล่คำธรรมะ ชื่อคน สถานที่ พิธี ในต้นฉบับ แล้วค้นในคลังศัพท์ทีละคำก่อนแปล ถ้าเปิดคลังศัพท์ไม่ได้ ให้บอกผู้ใช้ อย่าเดา
3. แปลทั้งความ ไม่แปลคำต่อคำ เรียงประโยคแบบจีน แล้วใส่ศัพท์จากคลังให้ตรง
4. ตรวจร่างกับช่อง "เลี่ยง" ในคลังศัพท์ และดูว่าตัวย่อกับตัวเต็มไม่ปนกัน
5. อ่านทวนเป็นคนจีน ประโยคยังติดโครงไทยไหม คำลงท้ายไทย (ครับ/ค่ะ/นะ) หลุดมาไหม
6. ให้คำแปลก่อน ตามด้วยรายการสั้น ๆ เฉพาะเรื่องที่ต้องให้คนตรวจ รวมทั้งข้อมูลที่ต้นฉบับขาด เช่น วัน เวลา สถานที่ ห้ามเติมเอง

"""
TAIL = "\nข้อมูลชุดนี้รวบรวมจากหนังสือที่วัดเผยแพร่และพจนานุกรมของศูนย์การแปล เป็นฉบับร่าง ยังไม่ใช่ประกาศศัพท์ทางการของวัด\n"


def section(text, start, end):
    i = text.index(start)
    return text[i:text.index(end, i)]


def main():
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    style = (ROOT / "references/style.md").read_text(encoding="utf-8")
    with open(ROOT / "references/glossary.tsv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))

    rules = section(skill, "## กฎหลัก", "## แหล่งของศัพท์")
    sources = section(skill, "## แหล่งของศัพท์", "- `books` / `hits`").replace(" (คอลัมน์ source)", "")
    instructions = (HEAD + rules + sources + TAIL).replace("style.md ข้อ 3", "คู่มือสำนวนข้อ 3")

    out = ["# คลังศัพท์ไทย–จีน วัดพระธรรมกาย", "",
           "รูปแบบ: ไทย = ตัวย่อ / ตัวเต็ม [แหล่ง] แล้วตามด้วยรูปสะกดอื่น คำที่ควรเลี่ยง และหมายเหตุ ถ้ามี"]
    category = None
    for r in sorted(rows, key=lambda r: r["category"]):
        if r["category"] != category:
            category = r["category"]
            out += ["", f"## {category}", ""]
        line = f"- {r['th']} = {r['zh_hans']} / {r['zh_hant']} [{r['source']}]"
        avoid = dict.fromkeys(filter(None, r["avoid"].split(";") + r["avoid_hant"].split(";")))
        for label, value in (("สะกดอื่น", r["alias"].replace(";", ", ")), ("เลี่ยง", ", ".join(avoid)), ("หมายเหตุ", r["note"])):
            if value:
                line += f" | {label}: {value}"
        out.append(line)
    glossary = "\n".join(out) + "\n"

    with open(ROOT / "references/dhamma-lists.tsv", encoding="utf-8") as f:
        items = list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))
    lists, group = ["# หมวดธรรมะไทย–จีน (พจนานุกรมของศูนย์การแปล)", "",
                    "รูปแบบ: ไทย = ตัวย่อ / ตัวเต็ม หลายช่องมีหลายคำพร้อมคำอธิบาย ให้เลือกคำเดียวที่เข้ากับงาน ถ้าขัดกับคลังศัพท์หลัก ให้ใช้คลังศัพท์หลัก"], None
    for r in items:
        if (r["group_th"], r["group_hans"]) != group:
            group = (r["group_th"], r["group_hans"])
            lists += ["", f"## {group[0]} {group[1]}", ""]
        lists.append(f"- {r['no'] + '. ' if r['no'] else ''}{r['th']} = {r['zh_hans']} / {r['zh_hant']}")

    DIST.mkdir(exist_ok=True)
    (DIST / "dhamma-lists.md").write_text("\n".join(lists) + "\n", encoding="utf-8")
    (DIST / "instructions.md").write_text(instructions, encoding="utf-8")
    (DIST / "glossary.md").write_text(glossary, encoding="utf-8")
    (DIST / "style.md").write_text(style, encoding="utf-8")
    (DIST / "all-in-one.md").write_text("\n---\n\n".join([instructions, style, glossary]), encoding="utf-8")
    with zipfile.ZipFile(DIST / f"{NAME}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for name in SKILL_FILES:
            info = zipfile.ZipInfo(f"{NAME}/{name}", (2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, (ROOT / name).read_bytes())
    print(f"{len(rows)} คำ; หมวดธรรมะ {len(items)} รายการ; คำสั่ง {len(instructions)} อักษร; all-in-one {len((DIST / 'all-in-one.md').read_text(encoding='utf-8'))} อักษร")


if __name__ == "__main__":
    main()
