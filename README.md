# Online Retail II: Satış, Müşteri ve Ürün Analizi

🇬🇧 [English version](README.en.md)

İngiltere merkezli bir online hediyelik eşya mağazasının **2009–2011 yıllarına ait 1 milyon satırlık** satış verisi üzerinde uçtan uca bir Pandas analizi: veri temizliği, gelir trendi, müşteri segmentasyonu (RFM), kohort analizi, sepet analizi ve iade analizi.

## Öne çıkan bulgular

| | |
|---|---|
| 📈 **Gelir** | Güçlü mevsimsellik: Kasım zirvesi (~1,4 milyon £). 2011'de yıllık büyüme sadece **%2,2**. |
| 👑 **Müşteriler** | Müşterilerin **%25'i gelirin %70'ini** getiriyor. |
| ⚠️ **Risk** | Eskiden sık alışveriş yapan **%14'lük** bir grup ortalama 369 gündür gelmiyor (1,43 milyon £ geçmiş harcama). |
| 🔁 **Geri dönüş** | Müşterilerin **%72'si** en az bir kez geri geliyor; ikinci sipariş **medyan 57 gün** sonra. |
| 🧺 **Sepet** | Müşteriler **koleksiyon** alıyor: aynı ürünün farklı renkleri, tesadüften **25 kat** daha sık birlikte alınıyor. |
| ↩️ **İade** | Görünen %3,6'lık iade oranının **%77'si gerçekleşmemiş siparişler**. Gerçek iade oranı **%0,9**. |

## Grafikler

**Aylık gelir: iki yıl üst üste**
![Aylık gelir](reports/figures/01_aylik_gelir.png)

**RFM segmentleri: müşteri payı ve gelir payı**
![RFM segmentleri](reports/figures/02_rfm_segmentleri.png)

**Kohort analizi: müşteri tutma oranı**
![Kohort](reports/figures/03_kohort.png)

**İlk siparişten ikinci siparişe geçen süre**
![İkinci sipariş](reports/figures/04_ikinci_siparis.png)

**Ürün Pareto eğrisi**
![Pareto](reports/figures/05_urun_pareto.png)

## İş soruları ve cevaplar

| # | Soru | Cevap |
|---|---|---|
| 1 | Gelir nasıl değişti? | Eylül–Kasım yükselişi, Kasım zirvesi. Ocak–Kasım geliri 8,43 milyon £'dan 8,61 milyon £'a çıktı (+%2,2). |
| 2 | En değerli müşteriler kimler? | Şampiyonlar (%25 müşteri, %70 gelir). Risk altındakiler (%14 müşteri) geri kazanılmalı. |
| 3 | Müşteriler geri geliyor mu? | Her ay kohortun ~%20'si alışveriş yapıyor. Sezonda kazanılan müşteriler daha az sadık, ama bir yıl sonra aynı sezonda geri dönüyor. |
| 4 | İkinci sipariş ne zaman geliyor? | Medyan 57 gün; geri gelenlerin %64'ü ilk 90 günde. Sadıklaştıkça hızlanıyor: 10. siparişte aralık 28 gün. |
| 5 | Gelir kaç ürüne bağlı? | Ürünlerin %20'si gelirin %78'ini getiriyor. 4.890 üründen 1.052'si gelirin %80'ini oluşturuyor. |
| 6 | Hangi ürünler sezonluk? | Noel süsleri gelirinin ~%80'ini Eylül–Kasım'da yapıyor; Paskalya ve yaz ürünleri ise ilkbahar–yazda. |
| 7 | Hangi ürünler birlikte alınıyor? | Aynı ürünün renk ve desen varyantları (lift 19–25) ve tamamlayıcı ürünler (banyo–tuvalet tabelası). |
| 8 | İadeler net geliri nasıl etkiliyor? | Gerçek iade satışların %0,9'u; gerçek iadelerin yarısı sadece 89 müşteriden geliyor. |

## İş önerileri

1. **Şampiyon müşteriler** için sadakat programı: gelirin %70'i bu gruba bağlı.
2. **Risk altındaki** müşterilere geri kazanım kampanyası.
3. İkinci sipariş kampanyası **ilk siparişten 30–60 gün sonra**; 90 gün içinde geri gelmeyen müşteri "risk" sayılmalı.
4. Sezon müşterilerine **Ağustos sonunda** hatırlatma kampanyası.
5. Renk ve desen varyantlarının **set olarak** satılması, stoklarının birlikte planlanması.
6. Büyük toptan siparişlerde **onay adımı**: iptal tutarının %77'si gerçekleşmemiş siparişlerden geliyor.

## Veri temizliği

| Adım | Kalan satır | Oran |
|---|---|---|
| Ham veri | 1.067.371 | %100,0 |
| Birebir tekrarlar silindi (34.335) | 1.033.036 | %96,8 |
| İptal faturaları ayrı tabloya alındı | 1.013.932 | %95,0 |
| Adet ve fiyat > 0 | 1.007.913 | %94,4 |
| Ürün dışı kodlar (kargo, ücret, düzeltme) çıkarıldı | 1.003.365 | %94,0 |
| İptal edilen siparişler çıkarıldı | **997.185** | **%93,4** |

**İptal edilen siparişlerin eşleştirilmesi:** İptal satırları ayrıldığında, iptal edilen orijinal siparişler satışta kalıyor ve geliri şişiriyordu (örneğin aynı gün iptal edilen 80.995 adetlik, ~168 bin £'lik bir sipariş). Müşteri + ürün + adet ile yapılan basit eşleştirme, tarihi dikkate almadığı için 12.625 satırı işaretliyordu. `pd.merge_asof` ile her iptal, **kendisinden önceki en yakın** siparişle eşleştirildi: **6.180 sipariş (601.508 £)** çıkarıldı. Basit yöntem, gerçekleşmiş 264 bin £'lik satışı yanlışlıkla silecekti.

## Analizde yakalanan tuzaklar

- **İptal edilen siparişler geliri şişiriyordu** → `merge_asof` ile eşleştirildi.
- **Eksik son ay:** Veri 9 Aralık 2011'de bittiği için Aralık 2011 sahte bir düşüş gösteriyordu → analizden çıkarıldı.
- **Sol sansürleme:** Veri Aralık 2009'da başladığı için bu ayın kohortu, mağazanın mevcut müşterilerini de içeriyordu (951 müşteri, %35–50 tutma) → ortalamalardan çıkarıldı.
- **Karıştırıcı değişken:** Duvar saati gibi ürünler "sezonluk" görünüyordu; aslında 2011 sonbaharında satışa çıkmışlardı → analiz iki yıl boyunca satışta olan ürünlerle sınırlandırıldı.
- **İade oranı yanılgısı:** %3,6'lık iade oranının dörtte üçü sipariş iptaliydi → iptaller siparişlerle eşleştirilerek ayrıldı.

## Proje yapısı

```
online-retail-analizi/
├── data/                        # Veri (GitHub'a yüklenmez, bkz. data/README.md)
├── notebooks/
│   ├── 01_veri_temizligi.ipynb  # Yükleme, temizlik, iptal eşleştirme
│   ├── 02_analiz.ipynb          # Gelir trendi, RFM, kohort, iadeler
│   └── 03_ileri_analiz.ipynb    # İkinci sipariş, Pareto, sezon, sepet, net katkı
├── src/
│   └── ortak.py                 # Notebook'lar arasında ortak fonksiyonlar
├── reports/
│   ├── figures/                 # Grafikler
│   └── temizlik_raporu.csv
└── requirements.txt
```

## Nasıl çalıştırılır?

```bash
git clone https://github.com/rasimataberksahin/online-retail-analizi.git
cd online-retail-analizi
pip install -r requirements.txt
```

1. Veriyi [data/README.md](data/README.md) dosyasındaki adımlarla indirin.
2. Notebook'ları sırayla çalıştırın: `01` → `02` → `03`.

## Kullanılan araçlar

Python · Pandas · Matplotlib · Seaborn · JupyterLab · Parquet (PyArrow)

**Öne çıkan Pandas teknikleri:** `merge_asof`, kendisiyle `merge` (sepet analizi), `groupby` + `transform` / `cumcount` / `diff`, `resample`, `qcut` + `rank` (RFM), `pivot_table`, `crosstab`, `assert` ile veri doğrulama.

## Sınırlılıklar

- Veride **maliyet** bilgisi olmadığı için kâr hesaplanamadı; net gelir (satış − gerçek iade) kullanıldı.
- **Kısmi iadeler** siparişlerle eşleştirilmedi.
- İptal eşleştirmesi **aynı müşteri** şartıyla yapıldı; farklı müşteri numarasıyla girilen düzeltmeler yakalanamadı.
- Satırların **%22,7'sinde** müşteri numarası yok; bu satırlar müşteri bazlı analizlere (RFM, kohort) dahil edilmedi.

## Veri kaynağı

Chen, D. (2012). *Online Retail II* [Veri seti]. UCI Machine Learning Repository. https://archive.ics.uci.edu/dataset/502/online+retail+ii — Lisans: CC BY 4.0

---

**İletişim:** Rasim Ataberk ŞAHİN · [LinkedIn](https://www.linkedin.com/in/rasimataberksahin)
