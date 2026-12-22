#!/usr/bin/env python3
"""holat/nomzodlar.csv — fondlar bazasi uchun nomzodlar rejasi (faqat standart kutubxona).

Nomzodlar tekshirilmagan: bu ish rejasi, fakt manbasi emas. Bitta nomzoddan bir nechta yozuv chiqishi mumkin.
holat: navbatda | jarayonda | yozildi | otkazildi (sababi «izoh» da).

    python3 tools/nomzod.py                          # toifalar bo'yicha hisob
    python3 tools/nomzod.py --ol F02 8               # F02 dan keyingi 8 nomzod (ustuvorlik tartibida), «jarayonda» qiladi
    python3 tools/nomzod.py --belgi F02-05 yozildi fayl-nomi "izoh"
    python3 tools/nomzod.py --qosh F02 2 "Nomzod nomi"
    python3 tools/nomzod.py --moslash                # fondlar/ da fayli bor nomzodlarni «yozildi» qiladi
    python3 tools/nomzod.py --tiklash                # «jarayonda» qolib ketganlarni navbatga qaytaradi
"""
from __future__ import annotations

import argparse
import csv
from pathlib import Path

ILDIZ = Path(__file__).resolve().parent.parent
FAYL = ILDIZ / "holat" / "nomzodlar.csv"
USTUNLAR = ["kod", "toifa", "ustuvorlik", "nomzod", "holat", "fayl", "sayt", "izoh"]
TOIFALAR = {f"F{i:02d}" for i in range(1, 12)}
HOLATLAR = {"navbatda", "jarayonda", "yozildi", "otkazildi"}


def oqi() -> list[dict]:
    with FAYL.open(encoding="utf-8", newline="") as f:
        return [{k: r.get(k) or "" for k in USTUNLAR} for r in csv.DictReader(f)]


def yozuv_sayti(fayl: str) -> str:
    """Fond yozuvi sarlavhasidagi «sayt» — moslashda nomzod qatoriga ko'chiriladi."""
    for q in (ILDIZ / "fondlar" / f"{fayl}.md").read_text(encoding="utf-8").splitlines():
        if q.startswith("sayt:"):
            return q[5:].strip().strip('"')
    return ""


def yoz(q: list[dict]) -> None:
    with FAYL.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=USTUNLAR)
        w.writeheader()
        w.writerows(q)


def main() -> None:
    ap = argparse.ArgumentParser(description="Nomzodlar rejasi")
    ap.add_argument("--ol", nargs=2, metavar=("TOIFA", "SON"))
    ap.add_argument("--belgi", nargs="+", metavar="KOD HOLAT [FAYL] [IZOH]")
    ap.add_argument("--qosh", nargs=3, metavar=("TOIFA", "USTUVORLIK", "NOM"))
    ap.add_argument("--moslash", action="store_true")
    ap.add_argument("--tiklash", action="store_true")
    a = ap.parse_args()
    q = oqi()

    if a.ol:
        toifa, son = a.ol[0], a.ol[1]
        if toifa not in TOIFALAR or not son.isdigit():
            raise SystemExit("--ol F01…F11 SON")
        son = int(son)
        olingan = sorted((r for r in q if r["toifa"] == toifa and r["holat"] == "navbatda"),
                         key=lambda r: (int(r["ustuvorlik"]), r["kod"]))[:son]
        for r in olingan:
            r["holat"] = "jarayonda"
            print(f"{r['kod']} · {r['nomzod']}")
        yoz(q)
        if not olingan:
            print(f"{toifa}: navbatda nomzod qolmadi")
    elif a.belgi:
        kod, holat, fayl, izoh = (a.belgi + ["", "", ""])[:4]
        if holat not in HOLATLAR or (holat == "otkazildi" and not izoh):
            raise SystemExit(f"--belgi KOD HOLAT FAYL IZOH; holat: {sorted(HOLATLAR)}; otkazildi — FAYL o'rnida \"\" va sababi bilan")
        for r in q:
            if r["kod"] == kod:
                r["holat"] = holat
                if len(a.belgi) > 2:
                    r["fayl"] = a.belgi[2]
                if len(a.belgi) > 3:
                    r["izoh"] = a.belgi[3]
                yoz(q)
                print("belgilandi:", kod, holat)
                return
        raise SystemExit(f"{kod} topilmadi")
    elif a.qosh:
        toifa, ust, nom = a.qosh
        if toifa not in TOIFALAR or ust not in ("1", "2", "3"):
            raise SystemExit("--qosh F01…F11 1|2|3 \"Nom\"")
        n = max([int(r["kod"].split("-")[1]) for r in q if r["toifa"] == toifa] or [0]) + 1
        q.append(dict(zip(USTUNLAR, [f"{toifa}-{n:02d}", toifa, ust, nom, "navbatda", "", "", ""])))
        yoz(q)
        print("qo'shildi:", f"{toifa}-{n:02d}")
    elif a.moslash or a.tiklash:
        o = 0
        for r in q:
            fayllar = [x for x in r["fayl"].split(";") if x.strip()]
            if (a.moslash or a.tiklash) and fayllar and r["holat"] != "yozildi" and all((ILDIZ / "fondlar" / f"{x.strip()}.md").exists() for x in fayllar):
                r["holat"], o = "yozildi", o + 1
                r["sayt"] = yozuv_sayti(fayllar[0].strip())
            if a.moslash and r["holat"] == "yozildi" and fayllar and not r["sayt"]:
                r["sayt"] = yozuv_sayti(fayllar[0].strip())
            if a.tiklash and r["holat"] == "jarayonda":
                r["holat"], o = "navbatda", o + 1
        yoz(q)
        print("o'zgardi:", o)
    print("| Toifa | Nomzod | Yozildi | Jarayonda | O'tkazildi | Navbatda (1-ustuvor) |\n|---|---|---|---|---|---|")
    for t in sorted({r["toifa"] for r in q}):
        s = [r for r in q if r["toifa"] == t]
        h = lambda x: sum(r["holat"] == x for r in s)  # noqa: E731
        bir = sum(r["holat"] == "navbatda" and r["ustuvorlik"] == "1" for r in s)
        print(f"| {t} | {len(s)} | {h('yozildi')} | {h('jarayonda')} | {h('otkazildi')} | {h('navbatda')} ({bir}) |")


if __name__ == "__main__":
    main()
