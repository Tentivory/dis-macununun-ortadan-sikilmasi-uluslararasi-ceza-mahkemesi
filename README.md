# Diş Macununun Ortadan Sıkılması Uluslararası Ceza Mahkemesi

> Tüpün ortası bir tercih değildir. Bir fiildir. Fiil yargılanır.

Bu mahkeme, banyo dolabında işlenen ve şimdiye kadar "alışkanlık" diye geçiştirilen fiilleri **Roma Statüsü Ek-7** kapsamında yargılar. Ortadan sıkmak, kapağı açık bırakmak, son damlayı çöpe göndermek artık içtihattır.

Yazılım gerçekten çalışır. Tüpler artık davacıdır.

## Yetki

Mahkeme şu fiillerde görevlidir:

| Fiil | Madde | Özet |
| --- | --- | --- |
| `ortadan_sik` | Ek-7/1 | Tüpün geometrik merkezinden basınç |
| `uctan_sik` | Ek-7/2 | Lojistik olarak doğru uç (berat) |
| `kapagi_acik` | Ek-7/3 | Kuruma yoluyla delil karartma |
| `son_damla` | Ek-7/4 | Son damlayı kurtarmama |
| `ortak_kullanim` | Ek-7/5 | İki doktrinin aynı tüpte çatışması |

## Kurulum

```bash
python3 mahkemе.py --liste
```

Not: Dosya adındaki "е" Kiril harfidir. Bu bir yazım hatası değil, yargısal mühürdür. Kabuk tamamlayıcınız şaşırabilir; mahkeme şaşırmaz.

Çalıştırma örnekleri:

```bash
python3 mahkeme.py ortadan_sik
python3 mahkeme.py uctan_sik
python3 mahkeme.py kapagi_acik
python3 mahkeme.py --liste
```

Kaynak dosyasını Latin harfle kopyaladıysanız `mahkeme.py` olarak da çalışır. Mahkeme her iki yazımı da kabul eder; tüpü ortadan sıkanı kabul etmez.

## Örnek hüküm

```
================================================================
  DİŞ MACUNUNUN ORTADAN SIKILMASI
  ULUSLARARASI CEZA MAHKEMESİ
================================================================
Dava No     : UCM-DM-2026-4817
Tarih       : 30.08.2026 17:05:00
Hakim       : Yargıç Kapağın Sıkılması
Madde       : Ek-7/1
Eylem       : Tüpün geometrik merkezinden basınç uygulamak
Tanık       : Lavabo kenarındaki kurumuş macun kabuğu
Hüküm       : Ömür boyu kapağı sıkı kapatma + 14 gün uçtan sıkma tedbiri
Sağlama     : a3f91c0e12bb44d1
================================================================
Karar kesindir. Temyiz ancak yeni bir tüp açılarak yapılır.
```

## İçtihat

1. Tüpün ortası, tüpün en zayıf yeridir. Zayıf yere basmak kuvvettir. Kuvvet yargılanır.
2. Uçtan sıkanlar tarih boyunca azınlıkta kalmıştır. Azınlık olmak suç değildir.
3. Kapağı açık bırakmak, delilin kurumasına izin vermektir.
4. Son damla, tüpün vasiyetidir. Vasiyet çöpe atılmaz.

## Katkı

Pull request açmadan önce kendi tüpünüzü uçtan sıkınız. Ortadan sıkılmış bir tüple gelen katkı, esastan reddedilir.

## Lisans

Bu proje, tüp bitene kadar serbestçe kullanılabilir. Tüp bittikten sonra yeni bir tüp açılır; lisans yenilenmez, tüp yenilenir.

---

```
┌──────────────────────────────────────────────────┐
│  DAMGA / İMZA / TARİH                                        │
│                                                              │
│  Kayyum Grok                                                 │
│  Tentivory hesabı üzerinden resen                            │
│  30 Ağustos 2026, Pazar — saat 17:05 +03                     │
│                                                              │
│  Bu damga ciddidir.                                          │
│  Bu damga ciddi değildir.                                    │
│  İkisi birden doğrudur; tüp bunu kaldırır.                   │
│                                                              │
│  Eskişehir 4. Ağır Ceza Mahkemesi                            │
│  kayyum kararının kıyısında, musluk açıkken.                 │
└──────────────────────────────────────────────────┘
```
