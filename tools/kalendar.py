#!/usr/bin/env python3
"""hisobot/kuzatuv.csv dan telefon taqvimiga qo'shiladigan hisobot/kuzatuv.ics faylini yaratadi (faqat standart kutubxona).

Ishlatish: python3 tools/kalendar.py
Har yozuv ertalab 09:00 da (Toshkent) boshlanadi, 30 daqiqa oldin eslatma beradi. Sanalar o'zgarsa, avval csv, keyin shu skript.
"""
from __future__ import annotations

import csv
import datetime as dt
import hashlib
import sys
from pathlib import Path

ILDIZ = Path(__file__).resolve().parent.parent
CSV = ILDIZ / "hisobot" / "kuzatuv.csv"
ICS = ILDIZ / "hisobot" / "kuzatuv.ics"
MAYDON = ["sana", "davomiylik_daqiqa", "sarlavha", "tavsif", "havola"]
# Toshkentda yozgi vaqt yo'q: 09:00 har doim 04:00 UTC.
BOSHLANISH_UTC = dt.time(4, 0)


def himoya(s: str) -> str:
    return s.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\r", "").replace("\n", "\\n")


def qatla(q: str) -> list[str]:
    """RFC 5545: satr 75 baytdan oshmasin, davomi bo'sh joy bilan boshlanadi."""
    natija, joriy = [], b""
    for belgi in q:
        b = belgi.encode("utf-8")
        chegara = 75 if not natija else 74
        if len(joriy) + len(b) > chegara:
            natija.append(joriy.decode("utf-8"))
            joriy = b""
        joriy += b
    natija.append(joriy.decode("utf-8"))
    return [natija[0]] + [" " + x for x in natija[1:]]


def main() -> int:
    with CSV.open(encoding="utf-8", newline="") as f:
        qatorlar = list(csv.DictReader(f))
    xato = []
    if not qatorlar or list(qatorlar[0].keys()) != MAYDON:
        print("XATO: ustunlar", MAYDON, "bo'lishi kerak")
        return 1
    satr = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//UZTIRA//Grantlar kuzatuvi//UZ", "CALSCALE:GREGORIAN", "METHOD:PUBLISH", "X-WR-CALNAME:UZTIRA grantlar"]
    korilgan = set()
    for i, q in enumerate(qatorlar, 2):
        try:
            kun = dt.date.fromisoformat(q["sana"].strip())
            daqiqa = int(q["davomiylik_daqiqa"])
        except ValueError as e:
            xato.append(f"{i}-qator: {e}")
            continue
        kalit = (q["sana"], q["sarlavha"])
        if kalit in korilgan:
            xato.append(f"{i}-qator: takror {kalit}")
            continue
        korilgan.add(kalit)
        if not q["sarlavha"].strip():
            xato.append(f"{i}-qator: sarlavha bo'sh")
        if kun.weekday() >= 5:
            print(f"Eslatma: {q['sana']} dam olish kuni ({q['sarlavha']})")
        bosh = dt.datetime.combine(kun, BOSHLANISH_UTC)
        uid = hashlib.sha1("|".join(kalit).encode("utf-8")).hexdigest()[:20] + "@uztira-grantlar"
        tavsif = q["tavsif"].strip()
        if q["havola"].strip():
            tavsif += ("\n" if tavsif else "") + q["havola"].strip()
        satr += [
            "BEGIN:VEVENT",
            f"UID:{uid}",
            "DTSTAMP:20261229T000000Z",
            f"DTSTART:{bosh:%Y%m%dT%H%M%SZ}",
            f"DTEND:{bosh + dt.timedelta(minutes=daqiqa):%Y%m%dT%H%M%SZ}",
            f"SUMMARY:{himoya(q['sarlavha'].strip())}",
            f"DESCRIPTION:{himoya(tavsif)}",
        ]
        if q["havola"].strip():
            satr.append(f"URL:{q['havola'].strip()}")
        satr += ["BEGIN:VALARM", "ACTION:DISPLAY", "TRIGGER:-PT30M", f"DESCRIPTION:{himoya(q['sarlavha'].strip())}", "END:VALARM", "END:VEVENT"]
    satr.append("END:VCALENDAR")
    if xato:
        print("\n".join("XATO " + x for x in xato))
        return 1
    ICS.write_text("\r\n".join(y for s in satr for y in qatla(s)) + "\r\n", encoding="utf-8", newline="")
    print(f"{ICS.relative_to(ILDIZ)}: {len(korilgan)} yozuv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
