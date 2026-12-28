#!/usr/bin/env python3
"""Ariza to'plamidan donorga ketadigan bitta Word fayl yasaydi va hali bo'sh turgan joylarni sanaydi.

    python3 tools/yuborish.py                      # hamma to'plam: nechta joy to'ldirilmagan
    python3 tools/yuborish.py kanada-cfli          # bitta to'plamning bo'sh joylari ro'yxati
    python3 tools/yuborish.py kanada-cfli --word /tmp/chiqish   # Word fayl (pandoc kerak)
    python3 tools/yuborish.py jamoat-fondi-davlat-granti --variant --word /tmp/chiqish   # faqat 12-fayl: muqobil variant

Word faylga 02–08 va 10-fayllar kiradi; 00, 01, 09 va 11 — ichki fayllar, 12 — muqobil variant (alohida chiqariladi). Ichki narx kodlari (N01), repodagi havolalar va
ichki izohlar olib tashlanadi. Bo'sh joy qolgan bo'lsa, fayl nomida va boshida «QORALAMA» turadi: bunday fayl yuborilmaydi.
Skript hech qayerga hech narsa yubormaydi.
"""
from __future__ import annotations

import re
import subprocess
import sys
import tempfile
from pathlib import Path

ILDIZ = Path(__file__).resolve().parent.parent
ARIZALAR = ILDIZ / "arizalar"
ICHKI = {"00", "01", "09", "11", "12"}
VARIANT = False  # --variant: faqat 12- bilan boshlanadigan fayl
BOSH = re.compile(r"\[(EGASI TO'LDIRADI|TEKSHIRILSIN)[^\]]*\]")
TAXMIN = re.compile(r"\[TAXMIN ([^\]·]+?) · [a-z0-9_]+\]")
KOD = r"N\d{2}(?:\s*[-–—]\s*N\d{2})?"


def fayllar(papka: Path) -> list[Path]:
    return [f for f in sorted(papka.glob("[0-9][0-9]-*.md")) if (f.name[:2] == "12" if VARIANT else f.name[:2] not in ICHKI)]


def sanash(papka: Path) -> tuple[int, int, int]:
    """(egasi to'ldiradigan noyob joy, tekshiriladigan joy, taxminiy son)"""
    egasi, tekshir, taxmin = set(), 0, 0
    for f in fayllar(papka):
        t = f.read_text(encoding="utf-8")
        for m in BOSH.finditer(t):
            if m.group(1).startswith("EGASI"):
                egasi.add(re.sub(r"\s+", " ", m.group(0)).lower())
            else:
                tekshir += 1
        taxmin += len(TAXMIN.findall(t))
    return len(egasi), tekshir, taxmin


# Ichki manba haqidagi gaplar -> donor o'qiydigan gap. Yangi va'da qo'shilmaydi: faqat «narxlar o'z taxminimiz» deyiladi.
GAPLAR = [(re.compile(q), y) for q, y in [
    (r"N-codes are lines in our price list; the dollar prices are its rounded figures\.", "Unit prices are our own market estimates, rounded."),
    (r"Prices come from our internal price list \(codes beginning with N\) or are marked \"estimate\"\.", "Unit prices are our own market estimates."),
    (r"N codes refer to UZTIRA's planning price list of December 2026\.(?: \"Own estimate\" means that the item is not on that list\.)?", "Unit prices are our own market estimates of December 2026."),
    (r"N codes: (?:our )?price list", "Unit prices: our own market estimates"),
    (r"Codes beginning with N refer to our internal price list, which is itself a set of estimates\.", "Unit prices are our own market estimates."),
    (r"[^.\n|]*\bare codes in our price list\.", " Unit prices are our own market estimates."),
    (r"Day and unit prices: narxlar\.md where a code is shown; otherwise an estimate\.", "Day and unit prices: our own market estimates."),
    (r"[;,] (?:not in|no translator's rate in) our price list", ""),
    (r": faktlar\.yaml\.", ": the applicant's own records."),
    (r"N kodlar — narxlar\.md dagi taxminlar(?:, «taxmin» — shu smeta uchun qo'yilgan son)?\.", "Narxlar — bozor narxlarining o'z taxminimiz."),
    (r"N kodlari — (?:ichki )?narx jadvali[^.\n]*\.", "Narxlar — bozor narxlarining o'z taxminimiz."),
    (r", narxlar\.md\)", ")"),
    (r"narxlar\.md qoidasi", "o'z hisobimiz"),
    (r"[,:;(]?\s*(?:javobi? |Javobi? )?\[?SAVOLLAR(?:\.md)?\]?(?:\([^)]*\))?[^|.\n]*", ""),
]]


def tozala(t: str, ingliz: bool) -> str:
    """Donor nusxasi: ichki havola, kod va izohlarsiz."""
    bozor = "local market estimate" if ingliz else "bozor narxi (taxmin)"
    # repodagi fayllarga havola — faqat matni qoladi; veb-havolalar o'z joyida
    t = re.sub(r"\[([^\]]+)\]\((?!https?://|mailto:|#)[^)]*\)", r"\1", t)
    for q, y in GAPLAR:
        t = q.sub(y, t)
    # ichki narx kodlarini tushuntiradigan gaplar (kodlar almashtirilishidan oldin)
    t = re.sub(rf"(?:(?<=[.!?] )|(?<=^)|(?<=\n)|(?<=> ))[^.\n|]*(?:\bCodes?\b|\bkodlar)[^.\n|]*{KOD}[^\n|]*?\.(?=\s|$)", "", t)
    t = re.sub(rf"(?:(?<=[.!?] )|(?<=\n)|(?<=> ))[^.\n|]*{KOD}[^.\n|]*\bkodlar[^\n|]*?\.(?=\s|$)", "", t)
    # narx kodlari
    t = re.sub(rf"\bprice list\s+{KOD}", bozor, t)
    t = re.sub(rf"\s*\((?:[^()]*\b){KOD}(?:\b[^()]*)\)", lambda m: m.group(0) if len(m.group(0)) > 60 else "", t)
    t = re.sub(rf"\b{KOD}\b", bozor, t)
    # taxminiy sonlar: son qoladi, yoniga izoh
    t = TAXMIN.sub(lambda m: f"{m.group(1)} ({'estimate' if ingliz else 'taxmin'})", t)
    return t


IZ = re.compile(rf"narxlar\.md|faktlar\.yaml|SAVOLLAR|our (?:internal )?price list|N[- ]codes|N kodlar|\b{KOD}\b")


def izlar(t: str) -> list[str]:
    """Tozalashdan keyin ham qolgan ichki iboralar: Word faylni yuborishdan oldin qo'lda olib tashlanadi."""
    return [q.strip()[:160] for q in t.splitlines() if IZ.search(q)]


def ingliz_mi(papka: Path) -> bool:
    t = "".join(f.read_text(encoding="utf-8")[:4000] for f in fayllar(papka)[:2])
    return len(re.findall(r"\b(the|and|of|for|with)\b", t)) > len(re.findall(r"\b(va|uchun|bilan|bo'yicha|ta)\b", t))


def word(papka: Path, chiqish: Path) -> Path:
    egasi, tekshir, taxmin = sanash(papka)
    ingliz, toliq = ingliz_mi(papka), not (egasi or tekshir or taxmin)
    qismlar = []
    if not toliq:
        qismlar.append(
            f"**QORALAMA — YUBORILMAYDI.** Egasi to'ldiradigan joy: {egasi}; tekshiriladigan: {tekshir}; taxminiy son: {taxmin}.\n"
        )
    for f in fayllar(papka):
        matn = f.read_text(encoding="utf-8")
        if f.name.startswith("10-"):  # qo'ng'iroq varag'i — ichki, donorga faqat xat ketadi
            matn = re.sub(r"^## [^\n]*(?:og'zaki|[Qq]o'ng'iroq)[^\n]*\n.*?(?=^## |\Z)", "", matn, flags=re.M | re.S)
        if f.name.startswith("12-"):  # variantning o'zimiz uchun yozilgan bo'limlari
            matn = re.sub(r"^## [^\n]*(?:Qachon ishlatiladi|Asosiy arizadan farqi|o'zgartiriladi)[^\n]*\n.*?(?=^## |\Z)", "", matn, flags=re.M | re.S)
        qismlar.append(tozala(matn, ingliz).strip())
    for q in izlar("\n".join(qismlar)):
        print("ICHKI IZ:", q, file=sys.stderr)
    chiqish.mkdir(parents=True, exist_ok=True)
    fayl = chiqish / f"{papka.name}{'-variant' if VARIANT else ''}{'' if toliq else '-QORALAMA'}.docx"
    with tempfile.NamedTemporaryFile("w", suffix=".md", encoding="utf-8", delete=False) as v:
        v.write("\n\n".join(qismlar) + "\n")
    try:
        subprocess.run(["pandoc", v.name, "-f", "markdown-yaml_metadata_block", "-o", str(fayl)], check=True)
    finally:
        Path(v.name).unlink(missing_ok=True)
    return fayl


def main() -> int:
    global VARIANT
    VARIANT = "--variant" in sys.argv
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    if not a:
        print(f"{'TOPLAM':52} egasi  tekshir  taxmin")
        qatorlar = [f"{p.name:52} {e:5}  {t:7}  {x:6}" for p in sorted(x for x in ARIZALAR.iterdir() if x.is_dir() and fayllar(x)) for e, t, x in [sanash(p)]]
        sys.stdout.write("\n".join(qatorlar) + "\n")
        return 0
    papka = ARIZALAR / a[0]
    if not papka.is_dir():
        print("bunday to'plam yo'q:", a[0])
        return 1
    if "--word" in sys.argv:
        print(word(papka, Path(a[1]) if len(a) > 1 else Path(tempfile.gettempdir())))
        return 0
    for f in fayllar(papka):
        for n, q in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            for m in list(BOSH.finditer(q)) + list(TAXMIN.finditer(q)):
                print(f"{f.name}:{n}  {m.group(0)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
