# Mevcut ROM vs UN1CA Envanter ve Çakışma Denetimi (Galaxy A05 / SM-A055F/DS)

## 1. Sıfır Çakışma / Tekrar Denetimi (Audit Sonuçları)
- **Uygulama Klasörleri (`app` + `priv-app`):** `272` klasör → **0 tekrar**
- **Overlay'ler (`system`/`product`/`system_ext`):** `48` overlay → **0 tekrar / çakışma**
- **Init Servisleri (`/system/etc/init/*.rc`):** `103` servis → **0 tekrar**
- **`/system/build.prop`:** 17 tekrarlı anahtar temizlendi → **0 tekrar**
- **`/system/etc/floating_feature.xml`:** **0 tekrarlı etiket**
- **`framework.jar` & `services.jar`:** **0 tekrarlı DEX**, `dex2oat64 STRICT verify EXIT: 0`
- **Dosya Sistemleri:** `system.img e2fsck EXIT=0`, `vendor.img fsck.erofs EXIT=0`, `UNLABELED_COUNT=0`

---

## 2. Özellik Bazlı Envanter & UN1CA Karşılaştırması

### ALREADY IMPLEMENTED AND WORKING (Dokunulmayacak / Korunacak)
- **Temel A05 Donanım Yamaları:** IMEI & Çift SIM (4G LTE), Canlı Sinyal Çubuğu (`SignalStrength` + `telephony-common.jar`), IMS / VoLTE (`vendor_sepolicy.cil` + `imsd`), Yüz Tanıma (kayıt + kilit açma), Bluetooth (`com.android.bt.apex` + offload kapalı), Ses/Alarm, Çentik RRO, Kilit Ekranı PIN/Şifre, Alt Gezinme Çubuğu, SELinux Enforcing.
- **UN1CA Ayarları & Framework/Services Hook'ları:**
  - `SecSettings` UN1CA menüsü + `ro.unica.*` + `unica_blocklist.xml`
  - **Vulkan Renderer** (`ro.hwui.use_vulkan=true` ile sistemde varsayılan aktif)
  - **Launcher Animasyon Türü** (`FloatingFeatureHooks`, varsayılan `1=Mass`)
  - **Uygulama Sürüm Düşürme / App Downgrade** (`services.jar` `PackageManagerService`)
  - **Eski Target SDK Bypass** (`services.jar` `InstallPackageHelper`)
  - **ASKS Devre Dışı Bırakma** (`services.jar` `ASKSManagerService` + `persist.sys.unica.asks=true`)
  - **Güvenli Ekran Görüntüsü (`FLAG_SECURE`)** (`services.jar` `WindowState.isSecureLocked`)
  - **Ekran Yakalama Tespitini Devre Dışı Bırakma** (`services.jar` `ScreenRecordingCallbackController`)
  - **Gerçek Hide My Applist** (`services.jar` `ComputerEngine` + `HideAppListUtils`)
  - **Geliştirici Seçeneklerini Gizle** (`framework.jar` `Settings$Global` + `HideDeveloperStatusUtils`)
  - **Oyunlarda Yüksek FPS Spoofing** (`framework.jar` `GamesPropsUtils`)
  - **Sınırsız Google Fotoğraflar** (`framework.jar` `SamsungPropsHooks`)
  - **KnoxPatch (`warranty_bit=0`)** (`framework.jar` `KnoxPatchHooks` + `SystemProperties`)
  - **4 Haneli Otomatik PIN Onayı** (`services.jar` `LockSettingsService` + `SyntheticPasswordManager`)
  - **Çoklu Kullanıcı (Multi User)** (`MultiUserSupportsHelper` + `fw.show_multiuserui=1`, `fw.max_users=4`)
  - **Çağrı Kaydı, Hiya Arayan Kimliği, Durum Çubuğunda Gerçek Zamanlı İnternet Hızı** (`SemCscFeature` + `CscFeatureHooks`)
- **Galaxy AI & Kamera/Galeri:** `PhotoEditor_AIFull` + `vexfwk_service` + `SketchBook` + `VexScanner` + 19 native lib + `single_bokeh_feature.json`, `PhotoRemasterService`, `SamsungGallery2018` (Object/Shadow/Reflection Eraser, Image Clipper, Picture Remaster), `Now Brief` (`SamsungSmartSuggestions`), `Semantic Search` (`NLSEARCH`).
- **One UI Arayüz & Optimizasyon:** Native `PARTIAL_BLUR` + `CAPTURED_BLUR`, `Extra Brightness`, `Edge Panel`, `AOD`, `Dual Messenger`, `FlipFont` (yerleşik Samsung desteği), `Desktop Windowing`, `Smart View App Cast`, Helio G85 / 4 GB RAM (`USAP`, `LMKD`, `ZRAM`, `vfs_cache_pressure=60`, `power_efficient`).

### PARTIALLY IMPLEMENTED
- **Play Integrity Fix & Keybox (UN1CA menüsü):** Menü ve ayar anahtarları mevcut; gerçek sertifika zinciri spoofing için SukiSU Nova + TrickyStore / PIF modülü ile birlikte çalışır (platform imzalarını ve SELinux Enforcing'i bozmamak için doğrudan KeyStore2 ikilisi değiştirilmedi).
- **Interpreter / Call Assist / Writing / Note / Transcript Assist:** APK ve `floating_feature` altyapısı mevcut; MT6768'de NPU olmadığı için yalnızca Samsung Account bulut AI kısmı çalışır.
- **FlipFont 3. Parti İmza Aşımı & Outdoor Mode Anahtarı:** Yerleşik Samsung FlipFont ve `Extra Brightness` çalışıyor; 3. parti FlipFont imza aşımı (`SecDisplayUtils.isInvalidFont`) ve `SecOutDoorModePreferenceController` yamaları `SecSettings.apk` platform imzasını bozacağı için imza koruması nedeniyle uygulanmadı.

### IMPLEMENTED BUT NOT WORKING
- **Yok** *(tüm bozuk/tekrarlı öğeler temizlendi; 17 tekrarlı `build.prop` anahtarı ayıklandı).*

### COMPLETELY MISSING
- **Yok** *(Galaxy A05 ile uyumlu ve imza/SELinux bozmadan entegre edilebilecek tüm UN1CA özellikleri entegre edildi).*

### INCOMPATIBLE WITH GALAXY A05
- **Audio Eraser:** Flagship NPU/DSP gerektirir (MT6768 desteklemez).
- **Adaptive Color Tone (EAD):** Donanımsal RGB ortam ışığı renk sensörü ve mDNIe HW bloğu gerektirir (A05'te yok).
- **AOD LTPO/AMOLED Geçiş Animasyonları:** A05 720×1600 IPS LCD paneldir (yazılım AOD çalışır).
- **3D Surface Transition Live Blur Anahtarı:** UN1CA'nın kendi kodu MediaTek (`mt6768`) Mali-G52'de arka plan şeffaflık hatası nedeniyle gizler (`PARTIAL_BLUR` + `CAPTURED_BLUR` aktiftir).
- **Samsung DeX (Kablolu/Tam Mod):** A05 USB-C 2.0 (DP Alt-Mode yok) ve One UI 9 tabanında DeX APK'ları bulunmuyor (`DESKTOP_WINDOWING` ve `Smart View App Cast` alternatif olarak aktiftir).
- **AltZLife:** Samsung tarafından One UI 9 / Android 17'de kaldırıldı.
