#!/usr/bin/env python3
"""Taxminiy sonlarni aniq songa almashtiradi (jadval: tashkilot/aniq-malumotlar.md).

Matndagi belgi:  [TAXMIN 600 · markaz_oqitgan]   (son · kalit)

    python3 tools/aniqlash.py               # holat: qaysi son nechta joyda, qaysi biri hali taxmin
    python3 tools/aniqlash.py --almashtir   # aniq soni yozilganlarini hamma faylda almashtiradi;
                                            # faqat taxmini o'zgargan bo'lsa, belgidagi sonni yangilaydi
"""
import re
import sys
from collections import defaultdict
from pathlib import Path

ILDIZ = Path(__file__).resolve().parent.parent
JADVAL = ILDIZ / "tashkilot" / "aniq-malumotlar.md"
BELGI = re.compile(r"\[TAXMIN ([^\]·]+?) · ([a-z0-9_]+)\]")
SATR = re.compile(r"^\|\s*(\d+)\s*\|\s*(.+?)\s*\|\s*`([a-z0-9_]+)`\s*\|\s*([^|]*?)\s*\|\s*([^|]*?)\s*\|\s*$", re.M)
PAPKALAR = ("arizalar", "tashkilot", "konsepsiyalar", "hisobot")


def jadval() -> dict:
    """kalit -> {raqam, nima, taxmin, aniq}"""
    if not JADVAL.exists():
        return {}
    return {k: {"raqam": int(r), "nima": n, "taxmin": t, "aniq": a or None}
            for r, n, k, t, a in SATR.findall(JADVAL.read_text(encoding="utf-8"))}


def fayllar():
    for p in PAPKALAR:
        for f in sorted((ILDIZ / p).rglob("*.md")):
            if f != JADVAL:
                yield f


def main() -> int:
    j = jadval()
    almashtir = "--almashtir" in sys.argv[1:]
    joylar, notanish, jami, yangilandi = defaultdict(set), [], defaultdict(int), 0
    for f in fayllar():
        matn = f.read_text(encoding="utf-8")

        def almash(m):
            nonlocal yangilandi
            son, kalit = m.group(1), m.group(2)
            if kalit not in j:
                notanish.append(f"{f.relative_to(ILDIZ)}: {m.group(0)}")
                return m.group(0)
            jami[kalit] += 1
            joylar[kalit].add(f.relative_to(ILDIZ).parts[1] if f.relative_to(ILDIZ).parts[0] == "arizalar" else f.relative_to(ILDIZ).parts[0])
            yangi = j[kalit]["aniq"] or f"[TAXMIN {j[kalit]['taxmin']} · {kalit}]"
            if yangi != m.group(0):
                yangilandi += 1
            return yangi

        yangi_matn = BELGI.sub(almash, matn)
        if almashtir and yangi_matn != matn:
            f.write_text(yangi_matn, encoding="utf-8")
    for k, v in j.items():
        holat = f"ANIQ {v['aniq']}" if v["aniq"] else f"taxmin {v['taxmin']}"
        print(f"{v['raqam']:>3}. {k:<24} {holat:<14} {jami[k]:>3} joy, {len(joylar[k])} to'plam — {v['nima']}")
    for q in notanish:
        print("XATO  jadvalda yo'q kalit:", q)
    print(f"\nJami {sum(jami.values())} belgi, {sum(1 for v in j.values() if not v['aniq'])} ta son hali taxmin. "
          + (f"{yangilandi} joy yangilandi." if almashtir else f"--almashtir bilan {yangilandi} joy o'zgaradi."))
    return 1 if notanish else 0


if __name__ == "__main__":
    sys.exit(main())
