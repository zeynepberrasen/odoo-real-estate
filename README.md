# Real Estate (`estate`) — Odoo 19 Modülü

Odoo 19 için geliştirilmiş Gayrimenkul (Real Estate) yönetim modülü. Gayrimenkul ilanlarını, tiplerini, etiketlerini, müşteri tekliflerini ve satış süreçlerini tek bir uygulama altında yönetmenizi sağlar.

## Özellikler

- **Gayrimenkul Yönetimi (`estate.property`):**
  - İlan başlığı, açıklama, müsaitlik tarihi, oda sayısı, yaşam alanı, bahçe alanı ve otomatik hesaplanan toplam alan.
  - Durum takibi: `Yeni` → `Teklif Alındı` → `Teklif Kabul Edildi` → `Satıldı` / `İptal Edildi`.
  - En yüksek teklifin (`best_price`) otomatik hesaplanması.
  - Filtreleme ve gruplama destekli arama görünümü (Uygun İlanlar, Satılanlar, Tip / Durum / Emlakçı bazlı gruplama).
- **Teklif Yönetimi (`estate.property.offer`):**
  - Her gayrimenkul için teklif ekleme, teklif kabul etme ve reddetme işlemleri.
  - İlk teklif eklendiğinde ilan durumunun otomatik olarak `Teklif Alındı` durumuna geçmesi.
  - Bir teklif kabul edildiğinde alıcı (`buyer_id`) ve satış fiyatının (`selling_price`) ilana otomatik işlenmesi.
- **Tipler ve Etiketler (`estate.property.type`, `estate.property.tag`):**
  - Benzersiz gayrimenkul tipleri (Daire, Villa, Arsa vb.) ve tipe bağlı ilan listesi.
  - Renkli ve benzersiz etiketler (`many2many_tags`).
- **Kullanıcı Entegrasyonu (`res.users`):**
  - Kullanıcı formunda ilgili emlakçının aktif (`Yeni` / `Teklif Alındı`) gayrimenkullerini gösteren **Gayrimenkuller** sekmesi.
- **İş Kuralları ve Doğrulamalar:**
  - Beklenen fiyat ve teklif fiyatları 0'dan büyük olmalıdır.
  - Satış fiyatı negatif olamaz ve beklenen fiyatın %90'ından düşük olamaz.
  - Satılmış gayrimenkul iptal edilemez; iptal edilmiş gayrimenkul satılamaz.
  - Sadece `Yeni` veya `İptal Edildi` durumundaki ilanlar silinebilir.
  - Kabul edilmiş teklif reddedilemez; satılmış, iptal edilmiş veya zaten teklifi kabul edilmiş ilana yeni teklif kabul edilemez / eklenemez.

## Proje Yapısı

```text
odoo-real-estate/
├── .gitignore
├── README.md
└── estate/
    ├── __init__.py
    ├── __manifest__.py
    ├── models/
    │   ├── __init__.py
    │   ├── estate_property.py
    │   ├── estate_property_offer.py
    │   ├── estate_property_tag.py
    │   ├── estate_property_type.py
    │   └── res_users.py
    ├── security/
    │   └── ir.model.access.csv
    └── views/
        ├── estate_menus.xml
        ├── estate_property_offer_views.xml
        ├── estate_property_tag_views.xml
        ├── estate_property_type_views.xml
        ├── estate_property_views.xml
        └── res_users_views.xml
```

## Gereksinimler

- **Odoo 19.0**
- **Python 3.12+**

## Kurulum

1. Depoyu bilgisayarınıza klonlayın:
   ```bash
   git clone https://github.com/<kullanici-adiniz>/odoo-real-estate.git
   ```

2. `odoo.conf` dosyanızdaki `addons_path` satırına bu klasörün yolunu ekleyin (veya `estate` klasörünü mevcut `custom_addons` dizininize kopyalayın):
   ```ini
   addons_path = /path/to/odoo/addons,/path/to/odoo-real-estate
   ```

3. Odoo servisini yeniden başlatın.

4. Odoo arayüzünde **Geliştirici Modunu (Developer Mode)** açın, **Uygulamalar → Uygulama Listesini Güncelle** seçeneğine tıklayın.

5. Arama çubuğunda **Real Estate** yazarak modülü yükleyin.

## Geliştirici

- **Zeynep Berra Şen**

## Lisans

Bu proje **LGPL-3** lisansı ile lisanslanmıştır.
