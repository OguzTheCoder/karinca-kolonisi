# Hata Kaydı

Her kayıtta hatanın belirtisi, doğrulanan nedeni ve çözümün sonucu yer alır. Çözüm doğrulanana kadar kayıt açık kalır.

## 4 Aralık 2026 · İlk Git kaydı hazırlığı

Varsayılan çalışma oturumu `.git/config` dosyasına yazamadı. Yetkilendirilmiş çağrıda `origin` tanımlandı. `git diff --cached --check`, README sonundaki fazladan boş satırı buldu. Boş satır kaldırıldı ve Git kontrolü yeniden çalıştırıldı.

## 4 Aralık 2026 · openrouteservice canlı test erişimi

**Durum.** Açık, önceki sağlayıcıya ait. Çalışma ortamında openrouteservice anahtarı bulunmadı. Sürüş matrisi ve rota çizgisi için Geoapify seçildi.

HeiGIT hesap sayfası 4 Aralık 2026, Türkiye saatiyle 10.30–14.30 arasında planlı bakım ve kısıtlı erişim duyurdu. Yenilemeden sonra da giriş formu yüklenmedi.

## 4 Aralık 2026 · OSM Overpass erişimi

**Çözüm.** Eski Overpass adresi çözümlenemedi. Güncel iki Overpass sunucusu sırasıyla JSON olmayan yanıt ve HTTP 502 döndürdü. Mağaza nesneleri resmi OpenStreetMap API’sinden kimlikleriyle veya küçük alan sorgularıyla alındı. Muratpaşa sınırı Nominatim’de OSM ilişkisinden doğrulandı.

## 4 Aralık 2026 · Google Cloud proje kurulumu

Otomatik onay denetimi, diğer projelerin özel bilgilerini korumak için tüm projelerin listelenmesini engelledi. Ayrı proje oluşturma işlemi de açık izin gerektirdiği için durduruldu. Oğuz oluşturmayı onayladı ve `Karinca Kolonisi` projesi oluşturuldu. Yeni projenin konsolda seçili olduğu doğrulandı.

## 4 Aralık 2026 · Google Maps faturalandırması

**Durum.** Açık, önceki sağlayıcıya ait. Faturalandırma hesabı konsolda açıldı. `Karinca Kolonisi` projesi bağlı bir hesap göstermedi. Routes API etkinleştirme adımı faturalandırma kurulumuna yönlendirdi. Proje OSM ve Geoapify ile ilerliyor.

[Maps Demo Key](https://developers.google.com/maps/demo-key) destek listesinde `Compute Route Matrix` bulunmuyor. [Standart API erişimi](https://developers.google.com/maps/get-started/) faturalandırması etkin bir proje gerektiriyor. Son başarısız ödeme adımının hata kodu ve nedeni henüz doğrulanmadı.

## 4 Aralık 2026 · Aday mağaza kaynakları

Eski mağaza listesinde yer alan Cebesoy ve Varlık şubeleri harita kaynağında kapalı göründü. İki aday elendi ve farklı adreslerdeki şubelerle değiştirildi.

## 4 Aralık 2026 · Git dışlama kontrolü

**Belirti ve neden.** `git check-ignore --quiet` birden fazla dosya yolu verilince hata döndürdü. Bu seçenek tek bir yol kabul ediyor.

**Çözüm.** Birden fazla dosyayı `git check-ignore -- <yollar>` ile kontrol ettik. Çıkış kodu `1`, kontrol edilen repo belgelerinin dışlanmadığını doğruladı. Yerel `AGENTS.md` için dışlama kuralı ayrıca doğrulandı.

## 4 Aralık 2026 · Streamlit kurulumu

**Belirti.** `pip`, `pypi.org` alan adını çözümleyemediği için Streamlit’i indiremedi.

**Çözüm.** Streamlit bağımlılıkları proje içindeki yalıtılmış test klasörüne kuruldu. Windows Uygulama Denetimi, bu kurulumdaki Pandas `tzconversion` bileşenini engelledi. Yerel çalışma ortamıyla gelen Pandas kullanıldığında tam Streamlit AppTest geçti. İki mağazayla canlı Geoapify çağrıları, ziyaret tablosu ve harita bileşeni doğrulandı.
