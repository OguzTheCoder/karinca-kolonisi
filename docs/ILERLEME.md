# Proje İlerlemesi

## 4 Aralık 2026 · Teslim bilgileri ve GitHub deposu

Notebook’un ilk hücresindeki ad, soyad ve öğrenci numarası alanları dolduruldu. [GitHub deposu](https://github.com/OguzTheCoder/karinca-kolonisi) özel olarak oluşturuldu ve bağlantısı aynı hücreye eklendi. 18 proje dosyası `main` dalına yüklendi ve uzak commit yerel commit ile eşleşti. Geoapify anahtarı ve yerel çalışma dosyaları `.gitignore` kapsamındadır.

## 4 Aralık 2026 · Proje dosyaları ve teslim alanları denetlendi

19 proje dosyası dosya rehberiyle eşleşiyor. Streamlit ve notebook ortak OSM mağaza listesini ve Geoapify istemcisini kullanıyor. 20 OSM kaydı, Python 3.10 sözdizimi, demo rotası ve yerel anahtarın dışlama kuralı doğrulandı. `kko.pdf` önceki doğrulanmış sürümle aynı. Pydeck doğrudan bağımlılık olarak belirtildi ve belge açıklamaları güncellendi. Yerel klasörde Git meta verisi bulunmadı. Notebook’ta ad, soyad, öğrenci numarası ve depo bağlantısı için dört yer tutucu var.

## 4 Aralık 2026 · 20 mağazalı rota doğrulandı

20 mağaza koordinatının [Muratpaşa’nın OSM ilçe sınırı](https://www.openstreetmap.org/relation/1727535) içinde olduğu kontrol edildi ve OSM kaynakları `data/stores.csv` dosyasına yazıldı. Şube konumu güvenle eşleşmeyen dört adayın yerine A101 Meydankavağı Perge Bulvarı, Migros Jet Falez Caddesi, BİM Altındağ Yüzüncü Yıl Bulvarı ve Rossmann Kaleiçi seçildi. G-Mall, Shemall, MarkAntalya ve TerraCity’de OSM araç erişim noktaları kullanıldı. Yükleme girişleri sahada doğrulanmadı.

Geoapify 20 × 20 matristeki 380 yönlü sürüş mesafesini döndürdü. 190 gidiş-dönüş çiftinin 189’unda mesafe farklıydı. Tüm noktalar araç ağına en fazla 23,9 m uzakta eşleşti. Sabit tohum 42 ile ACO, Watsons Beach Park’tan Migros Toptan’a 36,115 km’lik açık rota buldu. Aynı sıranın GeoJSON çizgisi 19 etap içerdi. Geoapify’ın çizgi mesafesi 36,123 km idi. Streamlit canlı testinde 20 benzersiz ziyaret ve harita bileşeni görüldü. Notebook, canlı matrisle 20 ziyareti ve 36,115 km sonucunu yeniden üretti.

## 4 Aralık 2026 · Geoapify canlı pilotu tamamlandı

Geoapify’da `Karınca Kolonisi` projesi Free planla oluşturuldu. Projenin anahtarı yalnızca Git dışında tutulan yerel Streamlit ayarında saklandı. G-Mall → MarkAntalya 4.920 m, MarkAntalya → G-Mall 5.007 m ölçüldü. ACO 4.920 m’lik sırayı seçti. Geoapify 149 koordinatlı rota geometrisi döndürdü. Canlı Streamlit AppTest, 4,92 km sonucunu, iki mağazanın sırasını ve harita bileşenini doğruladı.

## 4 Aralık 2026 · Geoapify entegrasyonu

Oğuz, sürüş matrisi ve rota çizgisi için Geoapify’a geçilmesini onayladı. `core/geoapify.py` yönlü sürüş matrisi ve GeoJSON rota çıktısını Streamlit’teki Geoapify seçeneğine bağlar. `data/stores.csv` dosyasına iki OSM deneme noktası eklendi. Örnek yanıtlarla 2 × 2 ve 20 × 20 matris, ACO sırası ve rota geometrisi doğrulandı. İzole Streamlit testi demo, eksik anahtar ve örnek Geoapify akışında geçti.

## 4 Aralık 2026 · Karınca Kolonisi için ayrı openrouteservice anahtarı

Oğuz bu proje için ayrı bir anahtar hazırlanmasına izin verdi. HeiGIT hesap sayfası bakım duyurusu gösterdi ve giriş formu yüklenmedi. Bu denemede openrouteservice anahtarı oluşturulmadı.

## 4 Aralık 2026 · İki mağazalık OSM denemesi

CarrefourSA Gurme G-Mall için `36.86416, 30.72934` ([OSM bina kaydı](https://mapcarta.com/W299684031), [CarrefourSA adresi](https://www.carrefoursa.com/kampanya/boyner-magazalar)) ve D&R MarkAntalya için `36.89291, 30.70415` ([OSM AVM kaydı](https://mapcarta.com/W1152366389), [D&R adresi](https://www.dr.com.tr/magazalar)) deneme noktaları olarak belirlendi. İkinci koordinat AVM merkezine ait. İki koordinat da teslimat girişini göstermiyor.

## 4 Aralık 2026 · İlk OpenStreetMap ve openrouteservice kararı

Oğuz, mağaza koordinatları için OpenStreetMap (OSM), yönlü sürüş matrisi ve rota çizgisi için başlangıçta openrouteservice’i seçti. [Ödev dosyasındaki](../kko.pdf) Google Maps’e özgü şart kaldırıldı. Gerçek koordinatlar, sürüş mesafesi matrisi ve API anahtarı güvenliğiyle ilgili maddeler korundu.

## 4 Aralık 2026 · Google Maps eğitim kredileri ve ücretsiz erişim

[Google Cloud denemesi](https://docs.cloud.google.com/free/docs/free-cloud-features) uygun yeni müşterilere 90 gün için 300 ABD doları kredi sunuyor ve ödeme yöntemi doğrulaması istiyor. [Google Maps eğitim programında](https://developers.google.com/maps/billing-and-pricing/public-programs#faculty) başvuruyu öğretim elemanı yapıyor. Onay sonrası öğrenci okul e-postasını doğrulayıp [ders kuponunu](https://docs.cloud.google.com/billing/docs/how-to/edu-grants) kullanabiliyor. Bu araştırma önceki sağlayıcı değerlendirmesine ait.

## 4 Aralık 2026 · Google Maps kota hazırlığı

Ödeme hesabı konsolda açıldı. `Karinca Kolonisi` projesinin faturalandırma ekranı bağlı hesap olmadığını gösterdi. Etkin API listesinde Places API (New) ve Routes API yer almadı. Routes API etkinleştirme adımı faturalandırma kurulumuna yönlendirdi. Kota değişikliği kaydedilmedi.

## 4 Aralık 2026 · Tamamlanan işler kaydı

[TAMAMLANANLAR.md](TAMAMLANANLAR.md) oluşturuldu. Tamamlanan sonuçlar ve doğrulama bilgileri her işin sonunda bu kayda eklenecek.

## 4 Aralık 2026 · Google Maps modülü

`core/google_maps.py` eklendi. Mağaza araması, yönlü 20 × 20 sürüş matrisi, daha büyük matrislerin bölünmesi ve rota çizgisi örnek API yanıtlarıyla doğrulandı. Dosya rehberi güncellendi.

## 4 Aralık 2026 · Aday mağazalar

`data/stores.csv` dosyasına 20 aday eklendi. Listedeki adlar ve adresler benzersizdi ve adreslerin tamamı Muratpaşa’daydı. OSM doğrulaması bu ilk listeden başladı.

## 4 Aralık 2026 · Dosya rehberi

[Dosya rehberi](DOSYALAR.md) oluşturuldu. Mevcut 14 dosyanın rehberde yer aldığı doğrulandı. Yeni dosyaları rehbere ekleme kuralı yerel `AGENTS.md` dosyasına yazıldı.

## 4 Aralık 2026 · İlk adım önerisi

Ödevin 4. senaryosu ve veri hazırlığı ölçütleri yeniden incelendi. İlk adım olarak Muratpaşa’daki 20 farklı mağazanın adını ve açık adresini doğrulamak önerildi. Mağaza seçimi ve dosya biçimi Oğuz ile netleştirilecek.

## 4 Aralık 2026 · Yerel ajan dosyasının Git dışında tutulması

Kökteki yerel `AGENTS.md` dosyası için `.gitignore` kuralı eklendi. `git check-ignore` ile kuralın çalıştığı ve repo belgelerinin eklenebilir olduğu doğrulandı.

## 4 Aralık 2026 · Yeni sohbetler için proje kuralları

Proje kökünde yerel `AGENTS.md` oluşturuldu. Dosya, yeni sohbetlerde proje tanımına, son doğrulanmış adıma ve hata kaydına yönlendiriyor. Altı çalışma kuralının ve belge bağlantılarının yer aldığı doğrulandı.

## 4 Aralık 2026 · Takip dosyaları

Proje ilerlemesi için bu dosya oluşturuldu. [Hata kaydı](HATALAR.md) oluşturuldu ve önceki Streamlit kurulum hatası açık olarak kaydedildi.

## Mevcut durum

- Ödevin 4. senaryosu, Antalya’nın Muratpaşa ilçesinde 20 mağazaya birer kez uğrayan bir kargo rotası bulmayı hedefliyor.
- Streamlit ve notebook 20 mağazanın OSM koordinatlarını ve Geoapify sürüş mesafelerini kullanıyor. Canlı matris, rota ve Streamlit akışı doğrulandı.
- Teslim bilgileri tamamlandı ve özel GitHub deposunun bağlantısı notebook’a eklendi.

## Sıradaki adım

Depo bağlantısı teslimde kullanılacak. Özel deponun içeriğini yalnızca erişim verilmiş hesaplar görebilir.
