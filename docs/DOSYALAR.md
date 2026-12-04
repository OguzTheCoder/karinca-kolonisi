# Dosya Rehberi

Projeye bir dosya eklendiğinde görevi ve içeriği bu tabloya yazılır.

| Dosya | Görevi ve içeriği |
| --- | --- |
| `.gitignore` | Git dışında tutulan yerel dosyalar ve çıktılar. |
| `AGENTS.md` | Yerel çalışma kuralları ve belge yönlendirmeleri. |
| `README.md` | Projenin amacı, kurulumu ve çalıştırılması. |
| `kko.pdf` | Ödev senaryoları, teslim koşulları ve puanlama ölçütleri. |
| `requirements.txt` | Python bağımlılıkları. |
| `main.py` | Streamlit ekranı, canlı rota haritası, demo şeması ve iterasyon grafiği. |
| `core/__init__.py` | Optimizasyon paketinin tanımı. |
| `core/ant_algorithm.py` | ACO parametreleri ve rota araması. |
| `core/google_maps.py` | Önceki Google Maps yaklaşımının mağaza araması, yönlü sürüş matrisi ve rota çizgisi istemcisi. |
| `core/geoapify.py` | Geoapify yönlü sürüş matrisi ve GeoJSON rota istemcisi. |
| `data/__init__.py` | Veri paketinin tanımı. |
| `data/demo.py` | Kurgusal duraklar ve örnek mesafe matrisi. |
| `data/stores.csv` | Muratpaşa’daki 20 mağazanın adresleri, koordinatları, OSM kaynakları ve araç erişim noktaları. |
| `data/stores.py` | CSV’den mağaza adlarını ve koordinatlarını okuyan ortak işlev. |
| `kargo_rotasi.ipynb` | Teslim bilgileri ve gerçek sürüş matrisiyle ACO çalıştırması. |
| `docs/DOSYALAR.md` | Proje dosyalarının görev ve içerik rehberi. |
| `docs/ILERLEME.md` | Son doğrulanan adım ve güncel proje durumu. |
| `docs/TAMAMLANANLAR.md` | Her işin sonunda eklenen sonuç ve doğrulama kaydı. |
| `docs/HATALAR.md` | Hatalar ve doğrulanan çözümleri. |

İlk aday listesinin adresleri işletmelerin yayımladığı listelerden derlendi. Son listedeki OSM doğrulamaları ve dört mağaza değişikliği [ilerleme kaydında](ILERLEME.md) yer alıyor. [CarrefourSA](https://www.carrefoursa.com/kampanya/boyner-magazalar) · [Migros Toptan](https://toptan.migros.com.tr/magazalarimiz) · [Watsons](https://www.watsons.com.tr/magazalarimiz) · [D&R](https://www.dr.com.tr/magazalar)
