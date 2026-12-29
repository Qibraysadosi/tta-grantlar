#!/usr/bin/env python3
"""arizalar/royxat.csv va tekshiruv.json fayllaridan arizalar/README.md jadvalini yaratadi (faqat standart kutubxona).

Ishlatish: python3 tools/arizalar.py [--tekshir]
Ball — oxirgi mustaqil baho. Egasi ma'lumoti bilan kutilgan ball 00-xulosadan olinmaydi: u har to'plamning o'zida.
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

ILDIZ = Path(__file__).resolve().parent.parent
PAPKA = ILDIZ / "arizalar"
BOLIMLAR = {
    "1": ("Yanvarda harakat kerak", "Sanasi eng yaqinlari. Avval «Birinchi ish» ustunini bajaring."),
    "2": ("Fevral–may", "Sanasi ma'lum yoki o'tgan yilga qarab taxmin qilingan."),
    "3": ("Doimiy ochiq, pul emas, xizmat beradi", "Istagan kuni topshiriladi."),
    "4": ("Qabul e'lon qilinishi kutiladi", "Matn oldindan tayyor turadi: e'lon chiqqach, shartlar qayta solishtiriladi."),
}


def main() -> int:
    qatorlar = list(csv.DictReader((PAPKA / "royxat.csv").open(encoding="utf-8")))
    papkalar = {p.name for p in PAPKA.iterdir() if p.is_dir()}
    royxat = {q["papka"] for q in qatorlar}
    xato = [f"ro'yxatda yo'q: {p}" for p in sorted(papkalar - royxat)] + [f"papka yo'q: {p}" for p in sorted(royxat - papkalar)]
    if len(qatorlar) != len(royxat):
        xato.append("takror qator bor")
    for x in xato:
        print("XATO", x)
    if xato:
        return 1

    def ball(papka: str) -> str:
        f = PAPKA / papka / "tekshiruv.json"
        if not f.exists():
            return "—"
        b = json.loads(f.read_text(encoding="utf-8")).get("ball")
        return str(b) if b is not None else "—"

    otganlar = [x["nom"] for x in qatorlar if ball(x["papka"]).isdigit() and int(ball(x["papka"])) >= 75]
    otgan_gap = "Hozircha hech biri undan o'tmagan." if not otganlar else f"Undan o'tgani: {len(otganlar)} ta ({'; '.join(otganlar)})."
    m = [
        "# Tayyor ariza to'plamlari",
        "",
        "Bu jadvalni skript yaratadi (`python3 tools/arizalar.py`), qo'lda tahrirlamang: manbasi — `royxat.csv`.",
        "",
        f"Jami **{len(qatorlar)}** to'plam. Hech biri yuborilmagan. Har birida o'zbekcha bir betlik xulosa bor: jadvaldagi nomni bosing.",
        "",
        f"**Ball** — mustaqil o'quvchi qo'ygan baho, 100 dan. Ichki chegaramiz 75. {otgan_gap} Qolgan ball asosan sizdagi ma'lumotga bog'liq "
        "([aniq sonlar jadvali](../tashkilot/aniq-malumotlar.md), [savollar](../SAVOLLAR.md)). Summalar TAXMINIY.",
        "",
        "**Ingliz tilini bilmasangiz ham bo'ladi:** inglizcha yozilgan har arizaning yonida «o'zbekcha matni» havolasi bor. Boshida nimani va'da qilayotganingiz jadvalda, keyin konsept-notaning to'liq tarjimasi. "
        "Inglizcha xatlarning tarjimasi alohida: [XATLAR-OZBEKCHA.md](XATLAR-OZBEKCHA.md). Imzo qo'yishdan oldin shularni o'qing.",
        "",
    ]
    for b, (nom, izoh) in BOLIMLAR.items():
        q = sorted((x for x in qatorlar if x["bolim"] == b), key=lambda x: (len(x["tartib"]), x["tartib"]))
        if not q:
            continue
        m += [f"## {nom}", "", izoh, "", "| Qachon | To'plam | Qancha | Ball | Birinchi ish |", "|---|---|---|---|---|"]
        for x in q:
            nusxa = f" · [o'zbekcha matni]({x['papka']}/11-ozbekcha-nusxa.md)" if (PAPKA / x["papka"] / "11-ozbekcha-nusxa.md").exists() else ""
            m.append(f"| {x['qachon']} | [{x['nom']}]({x['papka']}/00-xulosa-uz.md){nusxa} | {x['qancha']} | {ball(x['papka'])} | {x['birinchi_ish']} |")
        m.append("")
    matn = "\n".join(m).rstrip() + "\n"
    if "--tekshir" in sys.argv:
        eski = (PAPKA / "README.md").read_text(encoding="utf-8") if (PAPKA / "README.md").exists() else ""
        print("yangilash kerak" if eski != matn else "yangi")
        return int(eski != matn)
    (PAPKA / "README.md").write_text(matn, encoding="utf-8")
    print(f"arizalar/README.md: {len(qatorlar)} to'plam")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
