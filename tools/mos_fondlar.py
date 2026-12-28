#!/usr/bin/env python3
"""fondlar/*.md yozuvlaridan har konsepsiya (K01–K12) uchun eng mos fondlar jadvalini yaratadi: hisobot/MOS-FONDLAR.md.

Ishlatish: python3 tools/mos_fondlar.py
Yozuvning `konsepsiyalar` maydonidagi kodlarga tayanadi; mos-emas va yopiq yozuvlar kirmaydi.
"""
from __future__ import annotations

import re
from pathlib import Path

import yaml

ILDIZ = Path(__file__).resolve().parent.parent
ENG_KOP = 12
ENG_PAST = 45
VALYUTA = {"USD": "dollar", "EUR": "yevro", "GBP": "funt sterling", "CAD": "Kanada dollari", "CZK": "Chexiya kronasi", "UZS": "so'm", "AUD": "Avstraliya dollari", "JPY": "iyena"}
TURI = {
    "grant": "grant", "ijtimoiy-buyurtma": "davlat buyurtmasi", "subsidiya": "davlat to'lovi", "in-kind": "pulsiz resurs",
    "mukofot": "mukofot", "salohiyat": "o'qish, tarmoq", "sheriklik": "sheriklik",
}


def son(x) -> str:
    return f"{int(x):,}".replace(",", " ")


def summa(d: dict) -> str:
    m, v = d.get("grant_max"), d.get("valyuta")
    if d.get("turi") == "in-kind":
        return "pul emas"
    if not m:
        return "yozilmagan" if d.get("turi") in ("grant", "ijtimoiy-buyurtma", "subsidiya", "mukofot") else "—"
    if v == "UZS":
        q = m / 1e9 if m >= 1e9 else m / 1e6
        b = "mlrd" if m >= 1e9 else "mln"
        t = f"{q:.2f}".rstrip("0").rstrip(".").replace(".", ",")
        return f"{t} {b} so'mgacha"
    return f"{son(m)} {VALYUTA.get(v, v or '')}gacha"


def muddat(d: dict) -> str:
    if d.get("keyingi_muddat"):
        return str(d["keyingi_muddat"])
    return {"doimiy": "doimiy", "yillik": "har yili, sana e'lon qilinmagan", "bir-martalik": "bir martalik"}.get(d.get("muddat_turi"), "noma'lum")


def main() -> int:
    yozuv = []
    for f in sorted((ILDIZ / "fondlar").glob("*.md")):
        if f.name.startswith("_"):
            continue
        d = yaml.safe_load(re.match(r"---\n(.*?)\n---", f.read_text(encoding="utf-8"), re.S).group(1))
        if d.get("holat") in ("mos-emas", "yopiq") or not d.get("moslik_bali"):
            continue
        d["_fayl"] = f.name
        yozuv.append(d)
    nomlar = {}
    for f in sorted((ILDIZ / "konsepsiyalar").glob("K*.md")):
        bosh = next(q for q in f.read_text(encoding="utf-8").splitlines() if q.startswith("# "))
        nomlar[f.name[:3]] = (re.sub(r"^#\s*(K\d\d[.:]?\s*[—–-]?\s*)?", "", bosh).strip(), f.name)
    m = [
        "# Har konsepsiyaga mos fondlar",
        "",
        "Bu jadvallarni skript yaratadi (`python3 tools/mos_fondlar.py`), qo'lda tahrirlamang: manbasi — [fond yozuvlari](../fondlar/_INDEKS.md).",
        "",
        f"Har konsepsiyaga ko'pi bilan {ENG_KOP} ta, {ENG_PAST} balldan yuqori yozuv. **Ball** — moslik bali, yutish kafolati emas. "
        "Yulduzcha (*) — yozuv hali mustaqil tekshirilmagan: ariza yozishdan oldin rasmiy sahifani qayta oching. "
        "Nega mosligi va qaysi variantga yetishi konsepsiyaning o'zida, 10-bo'limda.",
        "",
    ]
    for k in sorted(nomlar):
        q = sorted((d for d in yozuv if k in (d.get("konsepsiyalar") or []) and d["moslik_bali"] >= ENG_PAST), key=lambda d: (-d["moslik_bali"], d["_fayl"]))
        nom, fayl = nomlar[k]
        m += [f"## [{k}](../konsepsiyalar/{fayl}). {nom}", ""]
        if not q:
            m += ["Hozircha mos yozuv yo'q.", ""]
            continue
        m += ["| Fond | Turi | Qancha | Muddat | Ball |", "|---|---|---|---|---|"]
        for d in q[:ENG_KOP]:
            belgi = "*" if d.get("holat") == "yangi" else ""
            turi = TURI.get(d["turi"], d["turi"]) + (", hamkor orqali" if d.get("ariza_beruvchi_mos") == "sherik-bilan" else "")
            nomi = str(d["nomi"]).replace("|", "/")
            m.append(f"| [{nomi}](../fondlar/{d['_fayl']}) | {turi} | {summa(d)} | {muddat(d)} | {d['moslik_bali']}{belgi} |")
        if len(q) > ENG_KOP:
            m += ["", f"Yana {len(q) - ENG_KOP} ta yozuv bazada bor."]
        m.append("")
    (ILDIZ / "hisobot" / "MOS-FONDLAR.md").write_text("\n".join(m).rstrip() + "\n", encoding="utf-8")
    print("hisobot/MOS-FONDLAR.md:", len(nomlar), "konsepsiya,", len(yozuv), "yozuv")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
