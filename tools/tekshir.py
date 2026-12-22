#!/usr/bin/env python3
"""UZTIRA grantlar bazasi — tekshiruv va indeks skripti (faqat standart kutubxona).

Ishlatish:
    python3 tools/tekshir.py            # hamma yozuvlarni tekshirish
    python3 tools/tekshir.py --indeks   # tekshirish + fondlar/_INDEKS.md, fondlar/fondlar.csv,
                                        # imkoniyatlar/TAQVIM.md va README.md dagi raqamlar

Chiqish kodi: 0 — xato yo'q; 1 — kamida bitta XATO bor.
Qoidalar manbasi: TZ.md 4-bo'lim, 10-bo'lim A- va B-ilovalar.
Bu skriptni kengaytirish mumkin; mavjud tekshiruvni olib tashlash yoki yumshatish mumkin emas.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import re
import sys
from pathlib import Path

ILDIZ = Path(__file__).resolve().parent.parent

TOIFALAR = {f"F{i:02d}" for i in range(1, 12)}
TOIFA_NOMLARI = {
    "F01": "O'zbekiston ichki manbalari",
    "F02": "Elchixonalar va hukumat agentliklari",
    "F03": "BMT va xalqaro moliya institutlari",
    "F04": "Yevropa",
    "F05": "Osiyo",
    "F06": "Islom va arab dunyosi",
    "F07": "Xususiy fondlar",
    "F08": "Korporativ va texnologik",
    "F09": "Ixtisoslashgan fondlar",
    "F10": "Mukofot va tanlovlar",
    "F11": "Konsorsiumlar",
}
TURLAR = {"grant", "ijtimoiy-buyurtma", "subsidiya", "in-kind", "mukofot", "salohiyat", "sheriklik"}
YONALISHLAR = {
    "kasbiy-talim", "ishsizlar", "nogironlik", "yoshlar", "ayollar", "raqamli",
    "fuqarolik-jamiyati", "migrantlar", "talim-innovatsiya", "malaka-tan-olish", "yashil",
}
HA_YOQ = {"ha", "yoq", "noaniq"}
ARIZA_BERUVCHI = {"ha", "sherik-bilan", "yoq", "noaniq"}
MUDDAT_TURLARI = {"doimiy", "yillik", "bir-martalik", "yopiq", "noaniq"}
ISHONCH = {"yuqori", "orta", "past"}
MEHNAT = {"past", "orta", "yuqori"}
FOND_HOLATLARI = {"yangi", "tekshirildi", "ikkinchi-tekshiruvdan-otdi", "mos-emas", "yopiq"}
QISQA_HOLATLAR = {"mos-emas", "yopiq"}  # bularda qisqa yozuv yetarli
TAYYORLIK = {"tayyor", "hujjat-yetishmaydi", "royxatdan-otish-kerak", "mos-emas"}
TANLOV_HOLATLARI = {"ochiq", "yopildi", "noaniq"}

FOND_MAYDONLARI = [
    "nomi", "nomi_asl", "toifa", "turi", "mamlakat", "sayt", "yonalishlar",
    "geografiya_mos", "ariza_beruvchi_mos", "grant_min", "grant_max", "valyuta",
    "hamkor_moliya", "muddat_turi", "keyingi_muddat", "ariza_tili", "ariza_usuli",
    "royxatdan_otish", "manbalar", "tekshirilgan", "ishonch", "moslik_bali",
    "mehnat_hajmi", "holat", "konsepsiyalar",
]
QISQA_FOND_MAYDONLARI = ["nomi", "nomi_asl", "toifa", "sayt", "manbalar", "tekshirilgan", "holat"]
TANLOV_MAYDONLARI = [
    "fond", "tanlov", "muddat", "ariza_tili", "elon", "tekshirilgan",
    "tayyorlik", "holat", "moslik_bali", "konsepsiyalar",
]
FOND_BOLIMLARI = ["## Qisqacha", "## Kim ariza bera oladi", "## UZTIRA uchun"]
ARIZA_FAYLLARI = [
    "00-xulosa-uz.md", "01-talablar.md", "02-konsept-nota.md", "03-toliq-ariza.md",
    "04-mantiqiy-ramka.md", "05-byudjet.md", "06-ish-rejasi.md", "07-monitoring.md",
    "08-xavflar.md", "09-ilovalar-royxati.md", "10-kuzatuv-xati.md",
]
FAYL_NOMI = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*\.md$")
SANA = re.compile(r"^\d{4}-\d{2}-\d{2}$")
URL = re.compile(r"^https?://\S+$")
KONSEPSIYA = re.compile(r"^K\d{2}$")
BOSH = {"", "null", "~", "None"}


class Hisobot:
    def __init__(self) -> None:
        self.xatolar: list[str] = []
        self.ogohlantirishlar: list[str] = []

    def xato(self, joy, matn: str) -> None:
        self.xatolar.append(f"XATO  {_nisbiy(joy)}: {matn}")

    def ogoh(self, joy, matn: str) -> None:
        self.ogohlantirishlar.append(f"OGOH  {_nisbiy(joy)}: {matn}")


def _nisbiy(joy) -> str:
    try:
        return str(Path(joy).resolve().relative_to(ILDIZ))
    except Exception:
        return str(joy)


def _tozala(q: str) -> str:
    q = q.strip()
    if len(q) >= 2 and q[0] == q[-1] and q[0] in "\"'":
        return q[1:-1]
    return q


def sarlavha_va_matn(matn: str):
    """YAML sarlavhaning sodda ko'rinishi: `kalit: qiymat`, `[a, b]` va `- band` ro'yxatlari."""
    if not matn.startswith("---"):
        return None, matn
    qatorlar = matn.split("\n")
    oxiri = next((i for i in range(1, len(qatorlar)) if qatorlar[i].strip() == "---"), None)
    if oxiri is None:
        return None, matn
    s: dict = {}
    joriy = None
    for qator in qatorlar[1:oxiri]:
        if not qator.strip() or qator.lstrip().startswith("#"):
            continue
        if re.match(r"^\s*-\s+", qator) and joriy is not None:
            if not isinstance(s.get(joriy), list):
                s[joriy] = []
            s[joriy].append(_tozala(re.sub(r"^\s*-\s+", "", qator)))
            continue
        m = re.match(r"^([A-Za-z_][\w\-]*)\s*:\s*(.*)$", qator)
        if not m:
            continue
        kalit, q = m.group(1), m.group(2).strip()
        if not q.startswith(('"', "'")):
            q = re.sub(r"\s+#.*$", "", q).strip()
        joriy = kalit
        if q == "":
            s[kalit] = None
        elif q.startswith("[") and q.endswith("]"):
            ichi = q[1:-1].strip()
            s[kalit] = [_tozala(x) for x in ichi.split(",") if x.strip()] if ichi else []
        else:
            s[kalit] = _tozala(q)
    return s, "\n".join(qatorlar[oxiri + 1:])


def bosh(q) -> bool:
    return q is None or (isinstance(q, str) and q.strip() in BOSH)


def son(q):
    if bosh(q):
        return None
    try:
        return float(str(q).replace(" ", "").replace(",", ""))
    except ValueError:
        return "xato"


def sana(q):
    if bosh(q):
        return None
    if isinstance(q, str) and SANA.match(q):
        try:
            return dt.date.fromisoformat(q)
        except ValueError:
            return "xato"
    return "xato"


def royxat(q) -> list:
    if bosh(q):
        return []
    return q if isinstance(q, list) else [q]


def fond_tekshir(fayl: Path, h: Hisobot):
    if not FAYL_NOMI.match(fayl.name):
        h.xato(fayl, "fayl nomi kichik lotin harf, raqam va tiredan iborat bo'lishi kerak")
    s, tana = sarlavha_va_matn(fayl.read_text(encoding="utf-8"))
    if s is None:
        h.xato(fayl, "YAML sarlavha yo'q yoki yopilmagan")
        return None
    holat = s.get("holat")
    if holat not in FOND_HOLATLARI:
        h.xato(fayl, f"holat «{holat}» — ruxsat etilgan: {sorted(FOND_HOLATLARI)}")
    qisqa = holat in QISQA_HOLATLAR
    for k in (QISQA_FOND_MAYDONLARI if qisqa else FOND_MAYDONLARI):
        if k not in s:
            h.xato(fayl, f"sarlavhada «{k}» maydoni yo'q (qiymat noma'lum bo'lsa null yozing)")
    for k in ("nomi", "nomi_asl", "sayt", "tekshirilgan"):
        if k in s and bosh(s[k]):
            h.xato(fayl, f"«{k}» bo'sh bo'lmasligi kerak")
    if not bosh(s.get("sayt")) and not URL.match(str(s["sayt"])):
        h.xato(fayl, "«sayt» http(s) havola bo'lishi kerak")
    if s.get("toifa") not in TOIFALAR:
        h.xato(fayl, f"toifa «{s.get('toifa')}» — F01 … F11 bo'lishi kerak")
    manbalar = royxat(s.get("manbalar"))
    if not manbalar:
        h.xato(fayl, "«manbalar» da kamida bitta rasmiy havola bo'lishi kerak")
    for m in manbalar:
        if not URL.match(str(m)):
            h.xato(fayl, f"manba havola emas: «{m}»")
    t = sana(s.get("tekshirilgan"))
    if t in (None, "xato"):
        h.xato(fayl, "«tekshirilgan» YYYY-MM-DD ko'rinishidagi sana bo'lishi kerak")
    elif t > dt.date.today() + dt.timedelta(days=1):
        h.xato(fayl, "«tekshirilgan» kelajakdagi sana")
    if qisqa:
        if "## Qisqacha" not in tana:
            h.xato(fayl, "«## Qisqacha» bo'limi yo'q (nega mos emas yoki yopiq — sababi bilan)")
        return s
    if s.get("turi") not in TURLAR:
        h.xato(fayl, f"turi «{s.get('turi')}» — ruxsat etilgan: {sorted(TURLAR)}")
    yon = royxat(s.get("yonalishlar"))
    if not yon:
        h.xato(fayl, "«yonalishlar» bo'sh")
    for y in yon:
        if y not in YONALISHLAR:
            h.xato(fayl, f"noma'lum yo'nalish «{y}» — ruxsat etilgan: {sorted(YONALISHLAR)}")
    for k, toplam in (
        ("geografiya_mos", HA_YOQ), ("ariza_beruvchi_mos", ARIZA_BERUVCHI),
        ("muddat_turi", MUDDAT_TURLARI), ("ishonch", ISHONCH), ("mehnat_hajmi", MEHNAT),
    ):
        if s.get(k) not in toplam:
            h.xato(fayl, f"{k} «{s.get(k)}» — ruxsat etilgan: {sorted(toplam)}")
    gmin, gmax = son(s.get("grant_min")), son(s.get("grant_max"))
    if "xato" in (gmin, gmax):
        h.xato(fayl, "grant_min va grant_max son yoki null bo'lishi kerak")
    elif gmin is not None and gmax is not None and gmin > gmax:
        h.xato(fayl, "grant_min grant_max dan katta")
    if (gmin is not None or gmax is not None) and bosh(s.get("valyuta")):
        h.xato(fayl, "grant hajmi ko'rsatilgan, lekin valyuta yo'q")
    if sana(s.get("keyingi_muddat")) == "xato":
        h.xato(fayl, "keyingi_muddat YYYY-MM-DD yoki null bo'lishi kerak")
    b = son(s.get("moslik_bali"))
    if b in (None, "xato") or not 0 <= b <= 100:
        h.xato(fayl, "moslik_bali 0 dan 100 gacha son bo'lishi kerak")
    for k in royxat(s.get("konsepsiyalar")):
        if not KONSEPSIYA.match(str(k)):
            h.xato(fayl, f"konsepsiya kodi «{k}» — K01 ko'rinishida bo'lishi kerak")
    if not royxat(s.get("ariza_tili")):
        h.xato(fayl, "«ariza_tili» bo'sh")
    for bolim in FOND_BOLIMLARI:
        if bolim not in tana:
            h.xato(fayl, f"«{bolim}» bo'limi yo'q")
    if len(tana.split()) < 120:
        h.xato(fayl, "matn juda qisqa (120 so'zdan kam)")
    if s.get("ishonch") == "past" and s.get("holat") == "ikkinchi-tekshiruvdan-otdi":
        h.ogoh(fayl, "ikkinchi tekshiruvdan o'tgan yozuvda ishonch «past» — qayta ko'ring")
    return s


def tanlov_tekshir(fayl: Path, fondlar: set[str], h: Hisobot):
    s, tana = sarlavha_va_matn(fayl.read_text(encoding="utf-8"))
    if s is None:
        h.xato(fayl, "YAML sarlavha yo'q yoki yopilmagan")
        return None
    for k in TANLOV_MAYDONLARI:
        if k not in s:
            h.xato(fayl, f"sarlavhada «{k}» maydoni yo'q")
    if not bosh(s.get("fond")) and str(s["fond"]) not in fondlar:
        h.xato(fayl, f"fond «{s['fond']}» fondlar/ papkasida topilmadi")
    m = sana(s.get("muddat"))
    if m in (None, "xato"):
        h.xato(fayl, "«muddat» YYYY-MM-DD ko'rinishidagi sana bo'lishi kerak")
    elif not fayl.name.startswith(str(s["muddat"]) + "-"):
        h.xato(fayl, "fayl nomi muddat sanasi bilan boshlanishi kerak: YYYY-MM-DD-qisqa-nom.md")
    if bosh(s.get("elon")) or not URL.match(str(s.get("elon"))):
        h.xato(fayl, "«elon» rasmiy e'lon havolasi bo'lishi kerak")
    if sana(s.get("tekshirilgan")) in (None, "xato"):
        h.xato(fayl, "«tekshirilgan» sana bo'lishi kerak")
    if s.get("tayyorlik") not in TAYYORLIK:
        h.xato(fayl, f"tayyorlik «{s.get('tayyorlik')}» — ruxsat etilgan: {sorted(TAYYORLIK)}")
    if s.get("holat") not in TANLOV_HOLATLARI:
        h.xato(fayl, f"holat «{s.get('holat')}» — ruxsat etilgan: {sorted(TANLOV_HOLATLARI)}")
    if m not in (None, "xato") and m < dt.date.today() and s.get("holat") == "ochiq":
        h.ogoh(fayl, "muddati o'tgan, lekin holat «ochiq» — «yopildi» qiling")
    b = son(s.get("moslik_bali"))
    if b in (None, "xato") or not 0 <= b <= 100:
        h.xato(fayl, "moslik_bali 0 dan 100 gacha son bo'lishi kerak")
    return s


def ariza_tekshir(papka: Path, h: Hisobot) -> dict:
    yoq = [f for f in ARIZA_FAYLLARI if not (papka / f).exists()]
    for f in yoq:
        h.xato(papka, f"«{f}» yo'q")
    ball, hukm = None, None
    tj = papka / "tekshiruv.json"
    if tj.exists():
        try:
            d = json.loads(tj.read_text(encoding="utf-8"))
            ball, hukm = d.get("ball"), d.get("hukm")
        except Exception as e:  # noqa: BLE001
            h.xato(tj, f"JSON o'qilmadi: {e}")
    byudjet = papka / "05-byudjet.md"
    if byudjet.exists() and "TAXMINIY" not in byudjet.read_text(encoding="utf-8"):
        h.xato(byudjet, "byudjetda «TAXMINIY» belgisi yo'q")
    toldiradi = 0
    for f in papka.glob("*.md"):
        toldiradi += len(re.findall(r"\[EGASI TO'LDIRADI", f.read_text(encoding="utf-8")))
    return {"nom": papka.name, "toliq": not yoq, "ball": ball, "hukm": hukm, "toldiradi": toldiradi}


def pul(s: dict) -> str:
    a, b, v = son(s.get("grant_min")), son(s.get("grant_max")), s.get("valyuta") or ""
    if a in (None, "xato") and b in (None, "xato"):
        return "—"
    f = lambda x: f"{int(x):,}".replace(",", " ")  # noqa: E731
    if a not in (None, "xato") and b not in (None, "xato"):
        return f"{f(a)}–{f(b)} {v}".strip()
    return f"{f(a if a not in (None, 'xato') else b)} {v}".strip()


BOSHI, OXIRI = "<!-- RAQAMLAR:BOSHI -->", "<!-- RAQAMLAR:OXIRI -->"


def indeks_yoz(fondlar: dict, tanlovlar: dict, arizalar: list, h: Hisobot) -> None:
    def _bal(s: dict) -> float:
        b = son(s.get("moslik_bali"))
        return b if isinstance(b, float) else -1.0

    tartib = sorted(fondlar.items(), key=lambda kv: (-_bal(kv[1]), kv[0]))
    q = [
        "# Fondlar indeksi",
        "",
        "Bu faylni skript yaratadi — qo'lda tahrirlamang (`python3 tools/tekshir.py --indeks`).",
        "",
        "| Moslik | Fond | Toifa | Turi | NNT ariza bera oladimi | Grant hajmi | Keyingi muddat | Holat |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for nom, s in tartib:
        b = son(s.get("moslik_bali"))
        q.append(
            f"| {int(b) if b not in (None, 'xato') else '—'} | [{s.get('nomi') or nom}]({nom}.md) | {s.get('toifa') or '—'} | "
            f"{s.get('turi') or '—'} | {s.get('ariza_beruvchi_mos') or '—'} | {pul(s)} | "
            f"{s.get('keyingi_muddat') if not bosh(s.get('keyingi_muddat')) else '—'} | {s.get('holat') or '—'} |"
        )
    (ILDIZ / "fondlar" / "_INDEKS.md").write_text("\n".join(q) + "\n", encoding="utf-8")

    with (ILDIZ / "fondlar" / "fondlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["fayl"] + FOND_MAYDONLARI)
        for nom, s in tartib:
            w.writerow([nom] + ["; ".join(map(str, v)) if isinstance(v := s.get(k), list) else ("" if bosh(v) else v) for k in FOND_MAYDONLARI])

    bugun = dt.date.today()
    ochiq, otgan = [], []
    for nom, s in tanlovlar.items():
        m = sana(s.get("muddat"))
        if m in (None, "xato"):
            continue
        (ochiq if m >= bugun and s.get("holat") != "yopildi" else otgan).append((m, nom, s))
    t = [
        "# Ochiq tanlovlar taqvimi",
        "",
        f"Skript yaratadi — qo'lda tahrirlamang. Yangilangan: {bugun.isoformat()}.",
        "",
        "## Oldinda",
        "",
        "| Muddat | Qolgan kun | Tanlov | Moslik | Tayyorlik |",
        "|---|---|---|---|---|",
    ]
    for m, nom, s in sorted(ochiq):
        b = son(s.get("moslik_bali"))
        t.append(f"| {m.isoformat()} | {(m - bugun).days} | [{s.get('tanlov') or nom}]({nom}.md) | {int(b) if b not in (None, 'xato') else '—'} | {s.get('tayyorlik') or '—'} |")
    if not ochiq:
        t.append("| — | — | hozircha yozuv yo'q | — | — |")
    t += ["", "## O'tgan yoki yopilgan", "", "| Muddat | Tanlov |", "|---|---|"]
    for m, nom, s in sorted(otgan, reverse=True):
        t.append(f"| {m.isoformat()} | [{s.get('tanlov') or nom}]({nom}.md) |")
    (ILDIZ / "imkoniyatlar").mkdir(exist_ok=True)
    (ILDIZ / "imkoniyatlar" / "TAQVIM.md").write_text("\n".join(t) + "\n", encoding="utf-8")

    toifa_soni = {k: 0 for k in sorted(TOIFALAR)}
    holat_soni: dict[str, int] = {}
    for s in fondlar.values():
        if s.get("toifa") in toifa_soni:
            toifa_soni[s["toifa"]] += 1
        holat_soni[s.get("holat") or "?"] = holat_soni.get(s.get("holat") or "?", 0) + 1
    konsepsiyalar = len(list((ILDIZ / "konsepsiyalar").glob("K*.md"))) if (ILDIZ / "konsepsiyalar").is_dir() else 0
    otgan_arizalar = sum(1 for a in arizalar if isinstance(a["ball"], (int, float)) and a["ball"] >= 75)
    r = [
        BOSHI,
        "",
        f"- Fond yozuvlari: **{len(fondlar)}** (" + ", ".join(f"{k}: {v}" for k, v in sorted(holat_soni.items())) + ")",
        f"- Ochiq tanlovlar (oldinda): **{len(ochiq)}**",
        f"- Konsepsiyalar: **{konsepsiyalar}** / 12",
        f"- Ariza loyihalari: **{len(arizalar)}** (75 balldan o'tgan: {otgan_arizalar})",
        f"- Tekshiruv: {len(h.xatolar)} xato, {len(h.ogohlantirishlar)} ogohlantirish",
        "",
        "| Toifa | Nomi | Yozuvlar |",
        "|---|---|---|",
    ]
    r += [f"| {k} | {TOIFA_NOMLARI[k]} | {v} |" for k, v in toifa_soni.items()]
    r += ["", OXIRI]
    blok = "\n".join(r)
    readme = ILDIZ / "README.md"
    matn = readme.read_text(encoding="utf-8") if readme.exists() else "# tta-grantlar\n"
    if BOSHI in matn and OXIRI in matn:
        matn = re.sub(re.escape(BOSHI) + r".*?" + re.escape(OXIRI), lambda _: blok, matn, flags=re.DOTALL)
    else:
        matn = matn.rstrip() + "\n\n## Raqamlar\n\n" + blok + "\n"
    readme.write_text(matn, encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description="UZTIRA grantlar bazasi tekshiruvi")
    ap.add_argument("--indeks", action="store_true", help="indeks, CSV, taqvim va README raqamlarini yaratish")
    ap.add_argument("--jim", action="store_true", help="faqat yakuniy xulosa")
    a = ap.parse_args()

    h = Hisobot()
    fondlar: dict[str, dict] = {}
    fp = ILDIZ / "fondlar"
    if fp.is_dir():
        for f in sorted(fp.glob("*.md")):
            if f.name.startswith("_"):
                continue
            s = fond_tekshir(f, h)
            if s is not None:
                fondlar[f.stem] = s
    nomlar: dict[str, str] = {}
    for nom, s in fondlar.items():
        kalit = re.sub(r"\W+", "", str(s.get("nomi_asl") or "").lower())
        if kalit and kalit in nomlar:
            h.ogoh(fp / f"{nom}.md", f"nomi_asl «{s.get('nomi_asl')}» {nomlar[kalit]}.md bilan bir xil — dublikat emasmi?")
        elif kalit:
            nomlar[kalit] = nom
    tanlovlar: dict[str, dict] = {}
    ip = ILDIZ / "imkoniyatlar"
    if ip.is_dir():
        for f in sorted(ip.glob("*.md")):
            if f.name == "TAQVIM.md":
                continue
            s = tanlov_tekshir(f, set(fondlar), h)
            if s is not None:
                tanlovlar[f.stem] = s
    arizalar = []
    apk = ILDIZ / "arizalar"
    if apk.is_dir():
        for p in sorted(x for x in apk.iterdir() if x.is_dir()):
            arizalar.append(ariza_tekshir(p, h))

    if a.indeks:
        fp.mkdir(exist_ok=True)
        indeks_yoz(fondlar, tanlovlar, arizalar, h)

    if not a.jim:
        for q in h.xatolar + h.ogohlantirishlar:
            print(q)
    print(
        f"\nXULOSA: {len(fondlar)} fond, {len(tanlovlar)} tanlov, {len(arizalar)} ariza; "
        f"{len(h.xatolar)} xato, {len(h.ogohlantirishlar)} ogohlantirish. " + ("O'TMADI" if h.xatolar else "O'TDI")
    )
    return 1 if h.xatolar else 0


if __name__ == "__main__":
    sys.exit(main())
