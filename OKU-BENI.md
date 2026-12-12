# Ölümüne Döngü: Android projesi

Bu klasör, oyunu (www/index.html) Android uygulamasına çevirir. APK ve AAB'yi GitHub kendi sunucusunda üretir, bilgisayarına bir şey kurman gerekmez.

## 1. GitHub'a yükle
1. GitHub'da yeni bir depo aç. **Private (özel)** yap.
2. Bu zip'in içindekileri depoya yükle (`.github` klasörü dahil, gizli klasördür, mutlaka yüklenmeli).
   Web'den klasör yüklenmezse: Add file > Create new file de, adına `.github/workflows/android.yml` yaz, dosyanın içini yapıştır. `anahtar-olustur.yml` için de aynısını yap.

## 2. APK ve AAB üret
1. Depoda **Actions** sekmesine gir > **APK ve AAB üret** > **Run workflow**.
2. 5-10 dakika bekle. Bitince sayfanın altında **olumune-dongu-apk-aab** adlı bir paket çıkar, indir.
3. İçinden:
   - `olumune-dongu-test.apk`: Telefona kur ve dene. **Test reklamları** gelir (güvenli).
   - AAB: Play Store içindir, **gerçek reklamlarla** üretilir.

## 3. Play Store için imzalı AAB (yayına çıkarken)
1. Actions > **İmza anahtarı oluştur** > Run workflow. Biten işin altından **ANAHTAR-SAKLA-VE-PAYLASMA** paketini indir (3 gün durur).
2. Settings > Secrets and variables > Actions > New repository secret ile 4 gizli değer ekle (içindeki .txt dosyalarının içeriği):
   - `KEYSTORE_BASE64`, `KEYSTORE_PASSWORD`, `KEY_PASSWORD`, `KEY_ALIAS`
3. `upload.jks` dosyasını güvenli bir yere yedekle. Kaybedersen uygulamayı güncelleyemezsin.
4. "APK ve AAB üret"i tekrar çalıştır. Bu sefer `olumune-dongu.aab` imzalı çıkar, Play Console'a bunu yükle.

## Notlar
- Paket adı `capacitor.config.json` içinde: `com.olumunedongu.oyun`. Play Console'da uygulamayı oluşturmadan önce değiştirmek istersen buradan değiştir. Yayından sonra değişmez.
- Ekran dikey olarak kilitlendi.
- Uygulama simgesi şimdilik Capacitor'un varsayılan simgesi. Kendi simgeni sonra ekleriz.
- Her çalıştırmada sürüm numarası otomatik artar (Play Store bunu ister).
