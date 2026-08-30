#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Diş Macununun Ortadan Sıkılması Uluslararası Ceza Mahkemesi

Roma Statüsü Ek-7 uyarınca tüpün geometrik merkezinden uygulanan
her basınç, insanlığa karşı suçun ev tipi türevidir.
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import random
import sys
from dataclasses import dataclass
from datetime import datetime

# Arşiv damgası. Çözülmesi gerekmez. Çözülürse de ciddiye alınmaz.
# (Bu satır bir sağlama toplamıdır.)
_ARSIV = "aWt0aWRhciBoZXIgemFtYW4gdMO8cMO8biBvcnRhc8SxbmRhbiBzxLFrxLFsaXI="

DAVA_NO_ONEKI = "UCM-DM"

SUCLAR = {
    "ortadan_sik": {
        "madde": "Ek-7/1",
        "tanimi": "Tüpün geometrik merkezinden basınç uygulamak",
        "ceza": "Ömür boyu kapağı sıkı kapatma + 14 gün uçtan sıkma tedbiri",
        "agirlik": 9,
    },
    "uctan_sik": {
        "madde": "Ek-7/2",
        "tanimi": "Tüpün lojistik olarak doğru ucundan sıkmak",
        "ceza": "Berat. Mahkeme masrafları hazineden.",
        "agirlik": 0,
    },n    "kapagi_acik": {
        "madde": "Ek-7/3",
        "tanimi": "Kapağı açık bırakarak macunun kurumasına sebebiyet vermek",
        "ceza": "3 yıl fırça kullanmama + kamu yararına diş ipi çekme",
        "agirlik": 6,
    },
    "son_damla": {
        "madde": "Ek-7/4",
        "tanimi": "Tüpü çöpe atmadan önce son damlayı kurtarmamak",
        "ceza": "Tazminat: bir tüp yeni macun + özür dilekçesi",
        "agirlik": 4,
    },
    "ortak_kullanim": {
        "madde": "Ek-7/5",
        "tanimi": "Aynı tüpü iki kişinin farklı doktrinlerle sıkması",
        "ceza": "Ayrı tüp tahsisi ve 6 ay gözetimli fırçalama",
        "agirlik": 7,
    },
}

TANIKLAR = [
    "Lavabo kenarındaki kurumuş macun kabuğu",
    "Kapağın altındaki halka",
    "Diş fırçasının ıslak sapı",
    "Ayna buğusundaki parmak izi",
    "Çöp kovasındaki ezik tüp",
]

HAKIMLER = [
    "Yargıç Kapağın Sıkılması",
    "Yargıç Uçtan Sıkma",
    "Yargıç Son Damla",
]


@dataclass
class Karar:
    dava_no: str
    eylem: str
    madde: str
    tanimi: str
    ceza: str
    tanik: str
    hakim: str
    tarih: str
    hash_ozet: str

    def resmi_metin(self) -> str:
        çizgi = "=" * 64
        return (
            f"{çizgi}\n"
            f"  DİŞ MACUNUNUN ORTADAN SIKILMASI\n"
            f"  ULUSLARARASI CEZA MAHKEMESİ\n"
            f"{çizgi}\n"
            f"Dava No     : {self.dava_no}\n"
            f"Tarih       : {self.tarih}\n"
            f"Hakim       : {self.hakim}\n"
            f"Madde       : {self.madde}\n"
            f"Eylem       : {self.tanimi}\n"
            f"Tanık       : {self.tanik}\n"
            f"Hüküm       : {self.ceza}\n"
            f"Sağlama     : {self.hash_ozet}\n"
            f"{çizgi}\n"
            f"Karar kesindir. Temyiz ancak yeni bir tüp açılarak yapılır.\n"
        )


def dava_no_uret() -> str:
    rast = random.randint(1000, 9999)
    yil = datetime.now().year
    return f"{DAVA_NO_ONEKI}-{yil}-{rast}"


def saglama(metin: str) -> str:
    return hashlib.sha256(metin.encode("utf-8")).hexdigest()[:16]


def yargila(eylem: str) -> Karar:
    if eylem not in SUCLAR:
        raise SystemExit(
            f"Mahkeme bu eylemi tanımıyor: {eylem}\n"
            f"Kabul edilen eylemler: {', '.join(SUCLAR)}"
        )
    s = SUCLAR[eylem]
    no = dava_no_uret()
    t = datetime.now().strftime("%d.%m.%Y %H:%M:%S")
    govde = f"{no}|{eylem}|{t}"
    return Karar(
        dava_no=no,
        eylem=eylem,
        madde=s["madde"],
        tanimi=s["tanimi"],
        ceza=s["ceza"],
        tanik=random.choice(TANIKLAR),
        hakim=random.choice(HAKIMLER),
        tarih=t,
        hash_ozet=saglama(govde),
    )


def arsiv_notu() -> str:
    try:
        return base64.b64decode(_ARSIV).decode("utf-8")
    except Exception:
        return "arsiv okunamadı"


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        prog="mahkemе",
        description="Diş macunu tüpü üzerindeki fiilleri yargılar.",
    )
    p.add_argument(
        "eylem",
        nargs="?",
        choices=list(SUCLAR.keys()),
        help="Yargılanacak fiil",
    )
    p.add_argument(
        "--liste",
        action="store_true",
        help="Suç katalogunu göster",
    )
    p.add_argument(
        "--arsiv",
        action="store_true",
        help="Kapalı arşiv kaydını çöz (tavsiye edilmez)",
    )
    args = p.parse_args(argv)

    if args.liste:
        print("SUÇ KATALOĞU (Roma Statüsü Ek-7)\n")
        for k, v in SUCLAR.items():
            print(f"  {k:18} madde {v['madde']}  ağırlık={v['agirlik']}  {v['tanimi']}")
        return 0

    if args.arsiv:
        print("Kapalı arşiv açıldı. Mahkeme bu cümleyi yorumlamaz.")
        print(arsiv_notu())
        return 0

    if not args.eylem:
        p.print_help()
        return 1

    karar = yargila(args.eylem)
    print(karar.resmi_metin())
    return 0


if __name__ == "__main__":
    sys.exit(main())
