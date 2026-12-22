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
USTUNLAR = ["kod", "toifa", "ustuvorlik", "nomzod", "holat", "fayl", "izoh"]
HOLATLAR = {"navbatda", "jarayonda", "yozildi", "otkazildi"}


def oqi() -> list[dict]:
    with FAYL.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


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
        toifa, son = a.ol[0], int(a.ol[1])
        olingan = sorted((r for r in q if r["toifa"] == toifa and r["holat"] == "navbatda"),
                         key=lambda r: (int(r["ustuvorlik"]), r["kod"]))[:son]
        for r in olingan:
            r["holat"] = "jarayonda"
            print(f"{r['kod']} · {r['nomzod']}")
        yoz(q)
    elif a.belgi:
        kod, holat = a.belgi[0], a.belgi[1]
        if holat not in HOLATLAR:
            raise SystemExit(f"holat: {sorted(HOLATLAR)}")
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
        n = max([int(r["kod"].split("-")[1]) for r in q if r["toifa"] == toifa] or [0]) + 1
        q.append(dict(zip(USTUNLAR, [f"{toifa}-{n:02d}", toifa, ust, nom, "navbatda", "", ""])))
        yoz(q)
        print("qo'shildi:", f"{toifa}-{n:02d}")
    elif a.moslash or a.tiklash:
        o = 0
        for r in q:
            fayllar = [x for x in r["fayl"].split(";") if x.strip()]
            if a.moslash and fayllar and r["holat"] != "yozildi" and all((ILDIZ / "fondlar" / f"{x.strip()}.md").exists() for x in fayllar):
                r["holat"], o = "yozildi", o + 1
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
