# Tamamlanan İşler

Her işin sonunda tarih, tamamlanan sonuç ve sonucun nasıl doğrulandığı kısa bir maddeyle kaydedilir. Güncel durum ve sıradaki adım [ILERLEME.md](ILERLEME.md) dosyasından izlenir.

## 4 Aralık 2026

- **Teslim bilgileri ve GitHub deposu.** Notebook’un ilk hücresi dolduruldu. `karinca-kolonisi` deposunun özel görünürlüğü doğrulandı. Depo bağlantısı notebook’a işlendi. Yüklenen `main` dalının commit’i yerel commit ile eşleşti ve Geoapify anahtarının teslim dosyalarında bulunmadığı doğrulandı.
- **Proje dosyalarının güncellik denetimi.** 19 dosya rehberle karşılaştırıldı. Aktif giriş noktaları, 20 OSM kaydı, PDF ve anahtar dışlama kuralı doğrulandı. Pydeck bağımlılığı açıkça belirtildi ve eski sağlayıcı denemeleri belge kayıtlarında geçmişe alındı.
- **20 mağazalı gerçek sürüş rotası.** OSM kaynaklı 20 nokta ilçe sınırı içinde doğrulandı. Canlı Geoapify matrisi 380 yönlü sürüş mesafesini, rota geometrisi 19 etabı döndürdü. Streamlit canlı testi 20 benzersiz ziyaret ve harita bileşenini, notebook testi sabit tohumla 36,115 km’lik sonucu doğruladı.
- **Geoapify canlı pilotu.** Karınca Kolonisi için Free plan ve yerel API anahtarı doğrulandı. G-Mall ve MarkAntalya arasında 4.920 m ve 5.007 m yönlü mesafeler alındı. 149 koordinatlı rota geometrisi ve 4,92 km’lik Streamlit çıktısı canlı testle doğrulandı.
- **Geoapify bağlantısının hazırlanması.** Streamlit’e veri kaynağı seçimi, CSV’ye OSM deneme noktaları ve projeye Geoapify istemcisi eklendi. 2 × 2 ve 20 × 20 matris, yönlü mesafeler, ACO sırası ve GeoJSON ayrıştırması örnek yanıtlarla doğrulandı.
- **HeiGIT alternatifi araştırması.** Geoapify’ın kart gerektirmeyen ücretsiz planı, 20 × 20 matris kapasitesi ve GeoJSON rota çıktısı sağlayıcı belgelerinden doğrulandı.
- **openrouteservice anahtarı ön kontrolü.** Önceki sağlayıcı denemesinde yerel anahtar bulunmadığı ve HeiGIT sayfasının bakım duyurusu gösterdiği doğrulandı.
- **İki mağazalık OSM deneme noktaları.** G-Mall ve MarkAntalya konumları OSM kaynaklı bina kayıtlarıyla, şube adresleri işletmelerin listeleriyle doğrulandı.
- **Google Maps şartının kaldırılması ve sağlayıcı kararı.** PDF’deki altı sağlayıcıya özgü satır düzenlendi. İki sayfanın metni ve görselleri karşılaştırılarak diğer içeriğin korunduğu doğrulandı. OSM ve openrouteservice kararı README, ajan kuralları ve ilerleme kaydına işlendi.
- **Street View ve OpenStreetMap değerlendirmesi.** Ödevin koordinat ve sürüş matrisi ölçütleri iki sayfalık yönergede kontrol edildi. Street View kapsamı ve openrouteservice sınırları sağlayıcı belgelerinden doğrulandı.
- **Google Maps erişim seçenekleri.** Ücretsiz denemenin ödeme yöntemi şartı, ders kredisi başvurusu ve Demo Key’in matris kapsamı Google belgelerinden doğrulandı. openrouteservice matris ve rota sınırları 20 durakla karşılaştırıldı.
- **Google Maps kota hazırlığı.** Üç çağrı türünün kullanım birimleri ve 20 duraklı çalıştırma ihtiyacı modülden ve Google belgelerinden hesaplandı. Projeye bağlı faturalandırma hesabı olmadığını konsoldaki Linked account ekranı doğruladı.
- **Demo Key iptali.** Anahtar Google Cloud’da silindi. Etkin anahtar listesinde kaldırıldığı ve yerel çalışma ortamında anahtar kalmadığı doğrulandı.
- **Demo planının geri alınması.** Yerel anahtar dosyası kaldırıldı ve yokluğu doğrulandı. Dosya rehberi ve proje kayıtları geri alma sonucuna göre güncellendi.
- **Google Cloud projesi.** Oğuz’un onayıyla `Karinca Kolonisi` oluşturuldu. Projenin konsolda seçili olduğu doğrulandı.
- **Google Cloud hazırlığı.** Oturum açıldığı doğrulandı ve bu çalışma için ayrı proje formu hazırlandı.
- **Canlı test ön kontrolü.** Yerel anahtar ayarları kontrol edildi. İki test adayı mağaza listesinde doğrulandı.
- **Tamamlanan işler kaydı.** Kayıt oluşturuldu. Dosya rehberindeki açıklama ve yerel ajan kurallarındaki bağlantı doğrulandı.
- **Google Maps modülü.** Mağaza araması, sürüş matrisi ve rota çizgisi örnek API yanıtlarıyla test edildi.
- **Aday mağaza listesi.** Muratpaşa için 20 adayın adı ve adresi kaydedildi. Adların ve adreslerin benzersizliği kontrol edildi.
- **Dosya rehberi.** Rehber oluşturuldu ve dosya listesiyle karşılaştırıldı.
- **Yerel çalışma kuralları.** `AGENTS.md` oluşturuldu. Belge bağlantıları ve Git dışlama kuralı doğrulandı.
- **Takip belgeleri.** İlerleme ve hata kayıtları oluşturuldu, aralarındaki bağlantı kontrol edildi.
