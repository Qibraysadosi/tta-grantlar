#!/usr/bin/env python3
"""UZTIRA grantlar bazasi — tekshiruv va indeks skripti (faqat standart kutubxona).

Ishlatish:
    python3 tools/tekshir.py            # hamma yozuvlarni tekshirish
    python3 tools/tekshir.py --indeks   # tekshirish + fondlar/_INDEKS.md, fondlar/fondlar.csv,
                                        # imkoniyatlar/TAQVIM.md va README.md dagi raqamlar
    python3 tools/tekshir.py --fayl fondlar/a.md arizalar/b   # hammasi tekshiriladi, lekin faqat
                                        # shu fayl va papkalardagi kamchiliklar ko'rsatiladi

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
FOND_BOLIMLARI_TOLIQ = [
    "## Nimani moliyalashtiradi va qancha", "## Qanday ariza beriladi",
    "## Mintaqada oldin kimni qo'llab-quvvatlagan", "## Xavf va cheklovlar",
]
MOSLIK_MEZONLARI = {
    "Mavzu mosligi": 30, "Ariza beruvchi mosligi": 20, "Geografiya": 15, "Grant hajmi": 10,
    "Muddat qulayligi": 10, "Yutish ehtimoli": 10, "Ariza mehnati": 5,
}
# Grant yig'uvchi portallar: topish uchun yaraydi, lekin rasmiy manba emas (TZ.md 5.1).
YIGUVCHI_SAYTLAR = (
    "fundsforngos.org", "fundsforcompanies.fundsforngos.org", "opportunitydesk.org", "youthop.com",
    "opportunitiesforafricans.com", "opportunitiescorners.com", "terravivagrants.org",
    "developmentaid.org", "devex.com", "instrumentl.com", "grantwatch.com", "oyaop.com",
    "globalsouthopportunities.com", "mladiinfo.eu", "grantforward.com",
)
KONSEPSIYA_BOLIMLARI = [
    "**Bir gapda:**", "## 1. Muammo", "## 2. Maqsadli guruh", "## 3. Yechim", "## 4. Faoliyatlar",
    "## 5. Natijalar va ko'rsatkichlar", "## 6. Uch xil hajm", "## 7. Tashkilotning tayyorligi",
    "## 8. Barqarorlik", "## 9. Xavflar", "## 10. Mos fondlar",
]
QOLDIQ = re.compile(r"https?://…|\| … \||<(?!https?:|!--|/?(?:br|sub|sup|details|summary)\b|[^<>\n]*@)[^\W\d][^<>\n]{0,88}[^\s<>]>")
EGRI_APOSTROF = re.compile("[\u2018\u2019\u02bb\u02bc]")
KIRILL = re.compile("[\u0400-\u04ff]")
SHAXSIY = [
    (re.compile(r"\b[A-Z]{2}\s?\d{7}\b"), "pasport raqamiga o'xshash yozuv"),
    (re.compile(r"(?<!\d)\d{14}(?!\d)"), "14 xonali raqam (JShShIR bo'lishi mumkin)"),
    (re.compile(r"\+998[\s\-()]*\d{2}[\s\-()]*\d{3}[\s\-]*\d{2}[\s\-]*\d{2}"), "telefon raqami"),
]
BAHO = {"moslik": 20, "muammo": 10, "yondashuv": 20, "salohiyat": 15, "tasir": 15, "byudjet": 10, "monitoring": 5, "shakl": 5}
MAJBURIY = {"faktlar", "statistika", "byudjet_belgisi", "shakl"}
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
# Taxminiy son belgisi: [TAXMIN 600 · markaz_oqitgan]; kalitlar tashkilot/aniq-malumotlar.md jadvalida
TAXMIN_BOSHI = re.compile(r"\[TAXMIN\b(?!IY)(?!\s*…?\])")  # «[TAXMIN]» va «[TAXMIN …]» — belgi haqidagi gap, xato emas
TAXMIN = re.compile(r"\[TAXMIN ([^\]·]+?) · ([a-z0-9_]+)\]")
TAXMIN_SATR = re.compile(r"^\|\s*\d+\s*\|[^|]+\|\s*`([a-z0-9_]+)`\s*\|\s*([^|]*?)\s*\|", re.M)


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
    m = re.match(r"""^(["'])(.*?)\1\s+#.*$""", q)  # "qiymat"  # izoh
    if m:
        return m.group(2)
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


def domen(havola) -> str:
    m = re.match(r"^https?://([^/:?#]+)", str(havola))
    return re.sub(r"^www\.", "", m.group(1).lower()) if m else ""


def moslik_jadvali_tekshir(fayl: Path, tana: str, ball, s: dict, h: Hisobot) -> None:
    """«## UZTIRA uchun» dagi yetti satrli jadval bor, chegaralar buzilmagan va yig'indi moslik_bali ga teng."""
    qiymat: dict[str, float] = {}
    jami = None
    b = re.search(r"^## UZTIRA uchun[^\n]*\n(.*?)(?=^## |\Z)", tana, re.M | re.S)
    dalilsiz = []
    for qator in (b.group(1) if b else "").splitlines():
        if not qator.lstrip().startswith("|"):
            continue
        k = [x.strip().strip("*").strip() for x in qator.strip().strip("|").split("|")]
        if len(k) < 2 or not re.fullmatch(r"\d+(?:\.\d+)?", k[1]):
            continue
        if k[0].lower().startswith("jami"):
            jami = float(k[1]) if jami is None else jami
            continue
        for mezon in MOSLIK_MEZONLARI:
            if k[0].startswith(mezon) and mezon not in qiymat:
                qiymat[mezon] = float(k[1])
                if len(k) < 3 or not re.search(r"\w{3}", k[2]):
                    dalilsiz.append(mezon)
    yoq = [m for m in MOSLIK_MEZONLARI if m not in qiymat]
    if yoq:
        h.xato(fayl, "moslik jadvalida satr yo'q: " + ", ".join(yoq))
        return
    for mezon, eng in MOSLIK_MEZONLARI.items():
        if qiymat[mezon] > eng:
            h.xato(fayl, f"«{mezon}» {qiymat[mezon]:g} ball — eng ko'pi {eng}")
    if dalilsiz and s.get("ishonch") != "past":
        h.xato(fayl, "dalilsiz ball — ishonch «past» bo'lishi kerak (TZ.md 3.5): " + ", ".join(dalilsiz))
    am = qiymat["Ariza mehnati"]
    if s.get("mehnat_hajmi") != ("past" if am >= 4 else "orta" if am >= 2 else "yuqori"):
        h.xato(fayl, f"mehnat_hajmi «Ariza mehnati» baliga ({am:g}) mos emas (moslik-bali.md)")
    yigindi = sum(qiymat.values())
    if jami is None or abs(jami - yigindi) > 1e-9:
        h.xato(fayl, f"moslik jadvalida «Jami» ({'topilmadi' if jami is None else f'{jami:g}'}) satrlar yig'indisiga ({yigindi:g}) teng emas")
    if isinstance(ball, float) and abs(ball - yigindi) > 1e-9:
        h.xato(fayl, f"moslik_bali {ball:g}, jadval yig'indisi {yigindi:g}")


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
    domenlar = [domen(m) for m in manbalar]
    if domenlar and all(any(d == y or d.endswith("." + y) for y in YIGUVCHI_SAYTLAR) for d in domenlar):
        h.xato(fayl, "hamma manba — grant yig'uvchi portal; rasmiy manba kerak")
    elif any(any(d == y or d.endswith("." + y) for y in YIGUVCHI_SAYTLAR) for d in domenlar):
        h.ogoh(fayl, "manbalar orasida grant yig'uvchi portal bor — rasmiysi bilan almashtiring")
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
    for bolim in FOND_BOLIMLARI_TOLIQ:
        if bolim not in tana:
            h.xato(fayl, f"«{bolim}» bo'limi yo'q")
    moslik_jadvali_tekshir(fayl, tana, b, s, h)
    if s.get("muddat_turi") == "yopiq":
        h.xato(fayl, "muddat_turi «yopiq» — dastur yopilgan bo'lsa holat «yopiq», faqat joriy tur yopilgan bo'lsa yillik, bir-martalik yoki noaniq")
    if s.get("geografiya_mos") == "yoq" or s.get("ariza_beruvchi_mos") == "yoq":
        h.xato(fayl, "geografiya yoki ariza beruvchi mos emas — holat «mos-emas» bo'lishi kerak")
    if s.get("ishonch") != "past" and "noaniq" in (s.get("geografiya_mos"), s.get("ariza_beruvchi_mos"), s.get("muddat_turi")):
        h.xato(fayl, "asosiy maydon «noaniq» — ishonch «past» bo'lishi kerak (TZ.md 5.1)")
    if len(tana.split()) > 900:
        h.ogoh(fayl, f"matn uzun ({len(tana.split())} so'z) — 250–500 so'zga qisqartiring")
    km = sana(s.get("keyingi_muddat"))
    if isinstance(km, dt.date) and km < dt.date.today():
        h.ogoh(fayl, f"keyingi_muddat ({km}) o'tib ketgan — yangilang yoki null qiling")
    if s.get("holat") in ("tekshirildi", "ikkinchi-tekshiruvdan-otdi") and not isinstance(sana(s.get("birinchi_tekshiruv")), dt.date):
        h.xato(fayl, "holat tekshirilgan, lekin «birinchi_tekshiruv» sanasi yo'q")
    if s.get("holat") == "ikkinchi-tekshiruvdan-otdi" and not isinstance(sana(s.get("ikkinchi_tekshiruv")), dt.date):
        h.xato(fayl, "«ikkinchi_tekshiruv» sanasi yo'q")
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
    if str(s.get("fond")) not in fondlar:
        h.xato(fayl, f"fond «{s.get('fond')}» fondlar/ papkasida topilmadi")
    for bolim in ("## Shartlar", "## Talab qilinadigan hujjatlar", "## Baholash mezonlari", "## Tayyorlik: nima bor, nima yetishmaydi"):
        if bolim not in tana:
            h.xato(fayl, f"«{bolim}» bo'limi yo'q")
    if domen(s.get("elon")).endswith(YIGUVCHI_SAYTLAR):
        h.xato(fayl, "«elon» — grant yig'uvchi portal, rasmiy e'lon kerak (TZ.md 5.1)")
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
    ball, hukm, d = None, None, None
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
    if not (papka / "05-byudjet.csv").exists():
        h.xato(papka, "«05-byudjet.csv» yo'q")
    xat = papka / "10-kuzatuv-xati.md"
    if xat.exists() and not re.search(r"NOT SENT|YUBORILMAGAN|НЕ ОТПРАВЛЕНО", xat.read_text(encoding="utf-8"), re.IGNORECASE):
        h.xato(xat, "xat loyiha ekani ko'rinmaydi («DRAFT — NOT SENT» belgisi yo'q)")
    if not tj.exists():
        h.ogoh(papka, "tekshiruv.json yo'q — donor ko'zi bilan baholanmagan")
    elif isinstance(d, dict):
        mz, mj = d.get("mezonlar"), d.get("majburiy")
        togri = isinstance(mz, dict) and set(mz) == set(BAHO) and all(type(v) in (int, float) and 0 <= v <= BAHO[k] for k, v in mz.items())
        if not togri or type(ball) not in (int, float) or abs(sum(mz.values()) - ball) > 1e-9:
            h.xato(tj, f"«mezonlar» to'liq emas, chegaradan oshgan yoki yig'indisi «ball» ga teng emas: {BAHO}")
        if not isinstance(mj, dict) or set(mj) != MAJBURIY or not all(type(v) is bool for v in mj.values()):
            h.xato(tj, f"«majburiy» da to'rtta true/false kerak: {sorted(MAJBURIY)}")
        elif hukm != ("otdi" if togri and sum(mz.values()) >= 75 and all(mj.values()) else "otmadi"):
            h.xato(tj, f"hukm «{hukm}» ball va majburiy tekshiruvlarga mos emas")
    for n in ("00-xulosa-uz.md", "02-konsept-nota.md", "03-toliq-ariza.md", "05-byudjet.csv"):
        if (papka / n).exists() and "TAXMINIY" not in (papka / n).read_text(encoding="utf-8"):
            h.ogoh(papka / n, "«TAXMINIY» belgisi yo'q — ichida summa bo'lsa qo'ying (TZ.md 8-bo'lim, 14-band)")
    toldiradi = taxmin = 0
    for f in papka.glob("*.md"):
        if f.name.startswith("11-"):  # o'zbekcha o'qish nusxasi: bo'sh joylar asl matnda sanaladi
            continue
        m = f.read_text(encoding="utf-8")
        toldiradi += len(re.findall(r"\[EGASI TO'LDIRADI", m))
        taxmin += len(TAXMIN.findall(m))
    if taxmin and (papka / "00-xulosa-uz.md").exists() and "aniq-malumotlar.md" not in (papka / "00-xulosa-uz.md").read_text(encoding="utf-8"):
        h.xato(papka / "00-xulosa-uz.md", f"matnda {taxmin} ta [TAXMIN …] son bor, lekin egasi ogohlantirilmagan (tashkilot/aniq-malumotlar.md ga havola kerak)")
    nusxa = papka / "11-ozbekcha-nusxa.md"
    if nusxa.exists() and (papka / "02-konsept-nota.md").exists():
        bor = set(matndagi_sonlar(nusxa.read_text(encoding="utf-8")))
        kam = sorted({x for x in matndagi_sonlar((papka / "02-konsept-nota.md").read_text(encoding="utf-8")) if x not in bor})
        if kam:
            h.ogoh(nusxa, f"asl matndagi son nusxada yo'q, nusxa eskirgan bo'lishi mumkin: {', '.join(kam[:8])}")
    return {"nom": papka.name, "toliq": not yoq, "ball": ball, "hukm": hukm, "toldiradi": toldiradi, "taxmin": taxmin}


def matndagi_sonlar(matn: str) -> list[str]:
    """Matndagi hamma son, havolalarsiz va bir xil yozuvda: «42,761», «42 761» -> 42761; «23,5» -> 23.5."""
    matn = re.sub(r"\]\([^)]*\)", "]", matn)
    matn = re.sub(r"^\[[^\]]+\]:.*$", "", matn, flags=re.M)
    matn = re.sub(r"https?://\S+", "", matn)
    matn = re.sub(r"(?<=\d)[, \u00a0\u202f](?=\d{3}(?!\d))", "", matn)
    return [x.replace(",", ".") for x in re.findall(r"(?<![\w.])\d+(?:[.,]\d+)?", matn)]


def konsepsiya_tekshir(fayl: Path, h: Hisobot) -> None:
    if not re.match(r"^K\d{2}-[a-z0-9]+(?:-[a-z0-9]+)*\.md$", fayl.name):
        h.xato(fayl, "fayl nomi K02-qisqa-nom.md ko'rinishida bo'lishi kerak")
    matn = fayl.read_text(encoding="utf-8")
    for bolim in KONSEPSIYA_BOLIMLARI:
        if bolim not in matn:
            h.xato(fayl, f"«{bolim}» bo'limi yo'q")
    orin = [matn.find(b) for b in KONSEPSIYA_BOLIMLARI]
    if -1 not in orin and orin != sorted(orin):
        h.xato(fayl, "bo'limlar tartibi shablondagidek emas")
    if "TAXMINIY" not in matn:
        h.xato(fayl, "byudjet darajasida «TAXMINIY» belgisi yo'q")
    if "](../fondlar/" not in matn:
        h.ogoh(fayl, "bazadagi fond yozuvlariga havola yo'q")


def siyosat_tekshir(fayl: Path, h: Hisobot) -> None:
    matn = fayl.read_text(encoding="utf-8")
    if "LOYIHA — boshqaruv organi tasdiqlashi kerak" not in matn:
        h.xato(fayl, "«LOYIHA — boshqaruv organi tasdiqlashi kerak» belgisi yo'q")


def umumiy_matn_tekshir(h: Hisobot) -> None:
    """Hamma natija fayllari: apostrof, kirill harflari, shaxsiy ma'lumot, taxminiy son belgisi, repo ichidagi havolalar."""
    aj = ILDIZ / "tashkilot" / "aniq-malumotlar.md"
    kalitlar = dict(TAXMIN_SATR.findall(aj.read_text(encoding="utf-8"))) if aj.exists() else {}
    for papka in ("fondlar", "imkoniyatlar", "huquqiy", "tashkilot", "konsepsiyalar", "arizalar", "hisobot"):
        ildiz = ILDIZ / papka
        if not ildiz.is_dir():
            continue
        for f in sorted(ildiz.rglob("*.md")):
            if f.name in ("_INDEKS.md", "TAQVIM.md"):
                continue
            matn = f.read_text(encoding="utf-8")
            if papka != "arizalar" and EGRI_APOSTROF.search(matn):
                h.ogoh(f, "qiyshiq apostrof bor — oddiy apostrof (') ishlating")
            if papka != "arizalar" and "-ru" not in f.stem and len(KIRILL.findall(sarlavha_va_matn(matn)[1])) > 60:
                h.ogoh(f, "matnda kirill harflari ko'p — natija lotin yozuvida bo'lishi kerak")
            if q := QOLDIQ.search(matn):
                h.xato(f, f"to'ldirilmagan shablon joyi: {q.group(0)[:60]}")
            if f != aj:
                togri = TAXMIN.findall(matn)
                if len(TAXMIN_BOSHI.findall(matn)) != len(togri):
                    h.xato(f, "[TAXMIN …] belgisi noto'g'ri yozilgan — to'g'risi: [TAXMIN 600 · markaz_oqitgan]")
                for qiymat, kalit in togri:
                    if kalit not in kalitlar:
                        h.xato(f, f"[TAXMIN …]: «{kalit}» kaliti tashkilot/aniq-malumotlar.md da yo'q")
                    elif qiymat != kalitlar[kalit]:
                        h.xato(f, f"[TAXMIN {qiymat} · {kalit}]: jadvalda {kalitlar[kalit]} — python3 tools/aniqlash.py --almashtir")
            if "[STATISTIKA" in matn:
                h.ogoh(f, f"to'ldirilmagan statistika joyi: {matn.count('[STATISTIKA')} ta")
            havolasiz = re.sub(r"https?://[^\s)\"'>]+", " ", matn)  # maqola raqami JShShIR deb olinmasin
            for naqsh, nima in SHAXSIY:
                if naqsh.search(havolasiz):
                    h.ogoh(f, f"shaxsiy ma'lumot bo'lishi mumkin: {nima}")
            for havola in re.findall(r"\]\(([^)\s]+)\)", matn):
                if re.match(r"^(https?:|mailto:|#)", havola) or "<" in havola:
                    continue
                if not (f.parent / havola.split("#")[0]).exists():
                    h.ogoh(f, f"repo ichidagi havola ochilmaydi: {havola}")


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
            f"{s.get('keyingi_muddat') if not bosh(s.get('keyingi_muddat')) else (s.get('muddat_turi') or '—')} | {s.get('holat') or '—'} |"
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
    ap.add_argument("--fayl", nargs="+", default=None, help="faqat shu fayl yoki papkalardagi kamchiliklarni ko'rsatish")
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

    kp = ILDIZ / "konsepsiyalar"
    if kp.is_dir():
        for f in sorted(kp.glob("*.md")):
            if f.name != "README.md":
                konsepsiya_tekshir(f, h)
    sp = ILDIZ / "tashkilot" / "siyosatlar"
    if sp.is_dir():
        for f in sorted(sp.glob("*.md")):
            if f.name != "README.md":
                siyosat_tekshir(f, h)
    umumiy_matn_tekshir(h)

    if a.indeks:
        fp.mkdir(exist_ok=True)
        indeks_yoz(fondlar, tanlovlar, arizalar, h)

    if a.fayl:
        yollar = [_nisbiy(Path(x) if Path(x).is_absolute() else ILDIZ / x).rstrip("/") for x in a.fayl]
        yoq = [y for y in yollar if not (ILDIZ / y).exists()]
        if yoq:
            print("XATO  bunday yo'l yo'q: " + ", ".join(yoq))
            return 1
        kerak = lambda q: any(q.split("  ", 1)[1].startswith((y + ":", y + "/")) for y in yollar)  # noqa: E731
        x, o = [q for q in h.xatolar if kerak(q)], [q for q in h.ogohlantirishlar if kerak(q)]
        for q in x + o:
            print(q)
        print(f"\nXULOSA (faqat ko'rsatilgan {len(yollar)} ta yo'l): {len(x)} xato, {len(o)} ogohlantirish. " + ("O'TMADI" if x else "O'TDI"))
        return 1 if x else 0

    if not a.jim:
        for q in h.xatolar + h.ogohlantirishlar:
            print(q)
    print(
        f"\nXULOSA: {len(fondlar)} fond, {len(tanlovlar)} tanlov, {len(arizalar)} ariza; "
        f"{len(h.xatolar)} xato, {len(h.ogohlantirishlar)} ogohlantirish. " + ("O'TMADI" if h.xatolar else "O'TDI")
    )
    if any(x["taxmin"] for x in arizalar):
        print(f"Arizalarda {sum(x['taxmin'] for x in arizalar)} ta taxminiy son bor ({sum(1 for x in arizalar if x['taxmin'])} to'plamda): "
              "yuborishdan oldin aniq songa almashtiriladi (python3 tools/aniqlash.py).")
    return 1 if h.xatolar else 0


if __name__ == "__main__":
    sys.exit(main())
