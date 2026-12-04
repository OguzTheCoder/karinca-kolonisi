# Muratpaşa Kargo Rotası

`kko.pdf` dosyasındaki Senaryo 4, Antalya’nın Muratpaşa ilçesinde 20 farklı mağazaya günde birer kez uğrayan bir kargo aracının toplam sürüş mesafesini en aza indirmeyi hedefler. Proje bu rota için Karınca Kolonisi Optimizasyonu (ACO) kullanır. Ödevde başlangıç noktası ve dönüş şartı belirlenmediği için mevcut model açık rota kullanır.

Streamlit ekranında **Demo** ile 20 kurgusal durak, **Geoapify** ile koordinatları girilmiş gerçek duraklar kullanılabilir. Algoritma parametrelerini değiştirebilir, ziyaret sırasını, rotayı ve bulunan en iyi mesafenin iterasyonlara göre değişimini görebilirsiniz. ACO sezgisel bir yöntemdir ve ekrandaki mesafe, çalıştırma sırasında bulunan en iyi rotaya aittir.

## Kurulum ve çalıştırma

PowerShell’de Python 3.10 veya üstüyle proje klasöründe çalıştırın.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run main.py
```

## Proje yapısı

| Dosya | İşlev |
| --- | --- |
| `main.py` | Streamlit arayüzü, canlı rota haritası, demo şeması ve iterasyon grafiği |
| `core/ant_algorithm.py` | ACO parametreleri ve yönlü mesafe matrisiyle çalışan rota araması |
| `core/geoapify.py` | Geoapify sürüş matrisi ve GeoJSON rota istemcisi |
| `data/stores.csv` | Muratpaşa’daki 20 mağaza, adresleri ve OSM kaynakları |
| `data/stores.py` | Streamlit ve notebook için ortak mağaza okuyucusu |
| `data/demo.py` | Kurgusal duraklar ve örnek mesafe matrisi |
| `kargo_rotasi.ipynb` | Teslim bilgileri ve gerçek sürüş matrisiyle çalışan ACO hücresi |

## Gerçek verilerle çalıştırma

1. İlk kurulum için [Geoapify MyProjects](https://myprojects.geoapify.com/) üzerinden bir Free plan projesi oluşturun. Anahtarınızı `GEOAPIFY_API_KEY` ortam değişkeninde veya Git dışında tutulan yerel `.streamlit/secrets.toml` dosyasında aynı adla saklayın.
2. Streamlit’te veri kaynağı olarak **Geoapify**’ı seçin ve **Rotayı hesapla** düğmesine basın. Uygulama 20 × 20 yönlü sürüş matrisini alır ve ACO’nun bulduğu sırayı haritada çizer.
3. CSV’nin `konum_turu` alanı mağaza konumlarını ve araç erişim noktalarını belirtir. Araç erişimi için OSM’deki otopark girişi veya bağlantı yolu kullanılır. Yükleme alanı ve saha koşulları ayrıca doğrulanmadı.
4. Aynı mağazalarla tekrarlanabilir bir ACO çalıştırması için notebook’u açın. İlk hücreye öğrenci bilgilerini ve GitHub depo bağlantısını yazın.

Mağaza konumları [© OpenStreetMap katkıcıları](https://www.openstreetmap.org/copyright) verisine dayanır. Sürüş mesafeleri ve rota çizgisi [Geoapify](https://www.geoapify.com/) üzerinden alınır.
