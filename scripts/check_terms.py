#!/usr/bin/env python3
"""ตรวจร่างภาษาจีนกับคลังศัพท์วัดพระธรรมกาย
ใช้: python3 -B check_terms.py ร่าง.txt      หรือ  cat ร่าง.txt | python3 -B check_terms.py -
คืนค่า 0 = ไม่พบข้อสังเกต, 1 = มีข้อสังเกต, 2 = อ่านไฟล์ไม่ได้
"""
import csv
import os
import re
import sys

# กลุ่มที่วัดใช้ได้หลายรูป แต่ในชิ้นงานเดียวควรเลือกรูปเดียว (ย่อ, เต็ม)
MIXED = [
    ("ศูนย์กลางกาย", ["身体中心", "身体中央"], ["身體中心", "身體中央"]),
    ("มหาธรรมกายเจดีย์", ["大法身塔", "法身舍利塔"], []),
    ("สภาธรรมกายสากล", ["国际法身堂", "国际法身禅堂"], ["國際法身堂", "國際法身禪堂"]),
    ("อาสาสมัคร", ["义工", "志工"], ["義工", "志工"]),
]
# คำที่ใช้ได้ในบริบทอื่น จึงเตือนแบบให้ดูบริบท
CONTEXT = [
    (r"心[^，。；！？\n]{0,3}停止|停止[^，。；！？\n]{0,6}成功", "ถ้าหมายถึงใจหยุดนิ่ง ใช้ 静止/静定 (靜止/靜定) ไม่ใช่ 停止"),
    (r"做好事|捐款", "ถ้าหมายถึงทำบุญ ใช้ 修功德 ถ้าหมายถึงถวาย ใช้ 供养 (供養)"),
    (r"身体中心第七点|身體中心第七點", "วลีหลักใช้ 身体中央第七点 (身體中央第七點)"),
    (r"咒语|咒語", "ถ้าหมายถึงคำภาวนา ใช้ 默念词 (默念詞)"),
]
# อักษรที่แปลงผิดบ่อย เพิ่มจากที่ได้จากคลังศัพท์ (ไม่ใส่ 后 里 发 เดี่ยว ๆ ในรายการเต็ม เพราะบางคำใช้ร่วมกัน)
EXTRA = "个個这這来來时時说說对對国國会會过過还還没沒为為学學开開关關听聽见見让讓从從钟鐘请請爱愛钵缽"
HAN = "\u4e00-\u9fff"


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    try:
        if sys.argv[1] == "-":
            text = sys.stdin.read()
        else:
            with open(sys.argv[1], encoding="utf-8-sig") as f:
                text = f.read()
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "references", "glossary.tsv")
        with open(path, encoding="utf-8") as f:
            rows = list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))
    except (OSError, UnicodeDecodeError) as e:
        print("อ่านไฟล์ไม่ได้:", e)
        return 2

    simp, trad = set(EXTRA[::2]), set(EXTRA[1::2])
    for r in rows:
        if len(r["zh_hans"]) == len(r["zh_hant"]):
            for a, b in zip(r["zh_hans"], r["zh_hant"]):
                if a != b:
                    simp.add(a)
                    trad.add(b)
    simp, trad = simp - trad - set("回后周舍尸划"), trad - simp  # ใช้ในตัวเต็มด้วย เช่น 回來 王后 周圍 舍利
    s, t = sorted(set(text) & simp), sorted(set(text) & trad)
    is_trad = sum(c in trad for c in text) > sum(c in simp for c in text)

    # บังคำที่ถูกอยู่แล้ว เพื่อไม่ให้ 到达法身寺 ถูกจับเป็น 到达法身
    good = sorted({r[c] for r in rows for c in ("zh_hans", "zh_hant")}, key=len, reverse=True)
    mask = re.compile("|".join(map(re.escape, good)))
    lines = text.splitlines()
    notes, seen = [], set()
    for n, line in enumerate(lines, 1):
        masked = mask.sub(lambda m: "\u25a1" * len(m.group()), line)
        for r in rows:
            for bad in set(filter(None, r["avoid"].split(";") + r["avoid_hant"].split(";"))):
                # คำที่ควรเลี่ยงบางคำมีคำที่ถูกอยู่ข้างใน (达到法身) จึงดูบรรทัดเดิม แต่ไม่นับเมื่อเป็นชื่อสถานที่
                hit = bad in masked or ("法身" in bad and re.search(re.escape(bad) + "(?![寺塔堂])", line))
                if hit and (n, bad) not in seen:
                    seen.add((n, bad))
                    notes.append((n, f"พบ「{bad}」 → พิจารณา「{r['zh_hant' if is_trad else 'zh_hans']}」 ({r['th']})"))
        for rx, msg in CONTEXT:
            m = re.search(rx, line)
            if m:
                notes.append((n, f"ดูบริบท「{m.group()}」: {msg}"))
        if is_trad and "回向" in line:
            notes.append((n, "ตัวเต็มของวัดใช้「迴向」เป็นหลัก"))
        if re.search(f"[{HAN}][,;:?!()]|[,;:?!()][{HAN}]|[{HAN}]\\.(?!\\d)|[\"'][{HAN}]", line):
            notes.append((n, "มีเครื่องหมายครึ่งความกว้างติดอักษรจีน ควรใช้ ，；：？！。（）และเครื่องหมายคำพูดจีน"))
        if re.search(f"[{HAN}] +[{HAN}]", line):
            notes.append((n, "มีช่องว่างระหว่างอักษรจีน"))
        if re.search("[\u0e00-\u0e7f]", line):
            notes.append((n, "มีอักษรไทยค้างอยู่"))
    for th, *groups in MIXED:
        used = sorted({f for g in groups for f in g if f in text})
        if len(used) > 1:
            notes.append((0, f"ใช้ปนกัน: {' / '.join(used)} ({th}) ควรเลือกรูปเดียว"))
    if s and t:
        notes.append((0, f"ตัวย่อกับตัวเต็มอาจปนกัน: ย่อ {''.join(s[:10])} / เต็ม {''.join(t[:10])}"))

    for n, msg in sorted(notes):
        print(f"บรรทัด {n}: {msg}" if n else msg)
    print(f"รวม {len(notes)} ข้อสังเกต" if notes else "ไม่พบคำในรายการเตือน")
    print("หมายเหตุ: ตรวจเฉพาะคำในรายการ ไม่ได้ตรวจความหมาย ความครบถ้วน หรือความลื่นไหล")
    return 1 if notes else 0


if __name__ == "__main__":
    sys.exit(main())
