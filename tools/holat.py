#!/usr/bin/env python3
"""NAVBAT.md dagi belgilarni sanab, HOLAT.md dagi raqamlarni yangilaydi (faqat standart kutubxona).

Ishlatish:
    python3 tools/holat.py                      # faqat ekranga chiqarish
    python3 tools/holat.py --yoz --ishchi asosiy --hozir "G2 — fondlar bazasi"

Yangilanadigan joylar: «Yangilandi … · Ishchi», «Bajarildi», «Oxirgi 12 soatda», «Hozir» va «Bosqichlar» jadvali.
Qolgan bo'limlar (Ko'rishga tayyor, Sizdan kerak, Muammolar) qo'lda yoziladi. Format: TZ.md 9-bo'lim.
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import subprocess
from pathlib import Path

ILDIZ = Path(__file__).resolve().parent.parent
BAND = re.compile(r"^- \[([ xX!])\] (\S+)", re.MULTILINE)
QOSHIMCHA = re.compile(r"G([89]|\d{2,}) ")  # TZ 6.9: navbat tugagandan keyingi ish, asosiy foizga kirmaydi
BOSQICH = re.compile(r"^## (G\d+ — [^(\n]+?)(?:\s*\(.*\))?\s*$")


def sana(matn: str):
    """{bosqich: [jami, tayyor, chiqmagan]} — NAVBAT.md matnidan."""
    natija: dict[str, list[int]] = {}
    joriy = None
    for q in matn.splitlines():
        m = BOSQICH.match(q)
        if m:
            joriy = m.group(1).strip()
            natija[joriy] = [0, 0, 0]
            continue
        b = BAND.match(q)
        if b and joriy:
            natija[joriy][0] += 1
            natija[joriy][1] += b.group(1) in "xX"
            natija[joriy][2] += b.group(1) == "!"
    return {k: v for k, v in natija.items() if v[0]}


def git(*a: str) -> str:
    r = subprocess.run(["git", "-C", str(ILDIZ), *a], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ""


def oldingi_tayyor(soat: int):
    """Bundan `soat` soat oldingi NAVBAT.md dagi (tayyor, matni tayyor) bandlar soni (git tarixidan) yoki None."""
    chegara = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=soat)).strftime("%Y-%m-%dT%H:%M:%SZ")
    rev = git("rev-list", "-1", f"--before={chegara}", "HEAD").strip()
    if not rev:  # sayoz klon yoki git yo'q — aniq son yo'q
        return (0, 0) if git("rev-parse", "--is-shallow-repository").strip() == "false" else None
    v = [x for k, x in sana(git("show", f"{rev}:NAVBAT.md")).items() if not QOSHIMCHA.match(k)]
    return sum(x[1] for x in v), sum(x[2] for x in v)


def main() -> None:
    ap = argparse.ArgumentParser(description="HOLAT.md raqamlarini yangilash")
    ap.add_argument("--yoz", action="store_true")
    ap.add_argument("--ishchi", default=None)
    ap.add_argument("--hozir", default=None)
    a = ap.parse_args()

    hammasi = sana((ILDIZ / "NAVBAT.md").read_text(encoding="utf-8"))
    bosqichlar = {k: v for k, v in hammasi.items() if not QOSHIMCHA.match(k)}
    qoshimcha = {k: v for k, v in hammasi.items() if QOSHIMCHA.match(k)}
    jami = sum(v[0] for v in bosqichlar.values())
    tayyor = sum(v[1] for v in bosqichlar.values())
    chiqmagan = sum(v[2] for v in bosqichlar.values())
    oldin = oldingi_tayyor(12)
    yangi = "noma'lum (git fetch --unshallow origin main)" if oldin is None else f"{tayyor - oldin[0]} band"
    if oldin is not None and chiqmagan - oldin[1] > 0:
        yangi += f" va {chiqmagan - oldin[1]} ta ariza to'plami (matni tayyor)"
    foiz = round(100 * tayyor / jami) if jami else 0
    toshkent = dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=5)
    bajarildi = f"- Bajarildi: {tayyor} / {jami} band ({foiz}%)"
    if chiqmagan:
        bajarildi += f"; yana {chiqmagan} tasining matni tayyor, sizdagi ma'lumot kutilyapti (jami {round(100 * (tayyor + chiqmagan) / jami)}%)"
    jadval = ["| Bosqich | Jami | Tayyor |", "|---|---|---|"] + [
        f"| {k} | {v[0]} | {v[1]}" + (f" (yana {v[2]} tasining matni tayyor)" if v[2] else "") + " |" for k, v in hammasi.items()]
    qosh = f"- Qo'shimcha ish (navbatdan keyin): {sum(v[1] for v in qoshimcha.values())} / {sum(v[0] for v in qoshimcha.values())} band"
    if any(v[2] for v in qoshimcha.values()):
        qosh += f", yana {sum(v[2] for v in qoshimcha.values())} ta ariza matni"

    print(bajarildi)
    print(f"- Oxirgi 12 soatda: {yangi}")
    print(qosh)
    print("\n".join(jadval))
    if chiqmagan:
        print(f"«Muammolar» bo'limiga yozing: {chiqmagan} ta band 75 ballga yetmagan ([!])")
    if not a.yoz:
        return
    fayl = ILDIZ / "HOLAT.md"
    m = fayl.read_text(encoding="utf-8")
    ishchi = a.ishchi or (re.search(r"Ishchi: (.+)", m) or [None, "—"])[1]
    m = re.sub(r"^Yangilandi: .*$", f"Yangilandi: {toshkent:%Y-%m-%d %H:%M} (Toshkent) · Ishchi: {ishchi}", m, count=1, flags=re.MULTILINE)
    m = re.sub(r"^- Bajarildi: .*$", lambda _: bajarildi, m, count=1, flags=re.MULTILINE)
    m = re.sub(r"^- Oxirgi 12 soatda: .*$", f"- Oxirgi 12 soatda: {yangi}", m, count=1, flags=re.MULTILINE)
    m = re.sub(r"^- Qo'shimcha ish \(navbatdan keyin\): .*$", lambda _: qosh, m, count=1, flags=re.MULTILINE)
    if a.hozir:
        m = re.sub(r"^- Hozir: .*$", lambda _: f"- Hozir: {a.hozir}", m, count=1, flags=re.MULTILINE)
    m = re.sub(r"\| Bosqich \| Jami \| Tayyor \|\n\|---\|---\|---\|\n(?:\|.*\|\n?)*", lambda _: "\n".join(jadval) + "\n", m, count=1)
    kerak = ("Yangilandi: ", "- Bajarildi: ", "- Oxirgi 12 soatda: ", "- Hozir: ", "| Bosqich | Jami | Tayyor |\n|---|---|---|\n")
    yoq = [x.strip() for x in kerak if "\n" + x not in m]
    if yoq:
        raise SystemExit(f"HOLAT.md yozilmadi, TZ.md 9-bo'lim qatorlari yo'q: {yoq}")
    fayl.write_text(m, encoding="utf-8")


if __name__ == "__main__":
    main()
