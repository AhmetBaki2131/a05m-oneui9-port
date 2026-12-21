# UN1CA Özellik Analizi (Resmi Kaynak Kodları + Galaxy A05 ROM)

Bu belge, resmi `salvogiangri/UN1CA` deposunun (`unica/patches`, `unica/mods`, `unica/configs`) kaynak kodları ile mevcut **Galaxy A05 (`SM-A055F/DS`, `a05m`, MT6768 Helio G85, Android 17 / SDK 37, One UI 9.0)** ROM'unun birebir karşılaştırmalı teknik analizidir.

---

## 1. UN1CA Özel Özellikleri

| Özellik | UN1CA Kaynak Modülü | Çalışma Mekanizması | Hedef Bileşen |
|---|---|---|---|
| **Live Blur açma/kapatma** | `mods/settings` (`FloatingFeatureHooks`) | `persist.sys.unica.nativeblur` özelliğini `SemFloatingFeature` üzerinden okur; UN1CA, `ro.board.platform` `mt*` (MediaTek) ise 3D Surface Transition Blur'u otomatik gizler, `PARTIAL_BLUR` + `CAPTURED_BLUR` kullanır. | `framework.jar`, `SecSettings.apk`, `floating_feature.xml` |
| **Launcher animasyon özelleştirme** | `mods/settings` (`FloatingFeatureHooks`) | `persist.sys.unica.launcher_anim_type` (`0=HighEnd`, `1=Mass`, `2=LowEnd`, `3=LowestEnd`) değerini `SEC_FLOATING_FEATURE_LAUNCHER_CONFIG_ANIMATION_TYPE` çağrısında döner ve `com.sec.android.app.launcher`'ı yeniden başlatır. | `framework.jar`, `SecSettings.apk` |
| **Vulkan Renderer seçenekleri** | `mods/settings` (`VulkanPreferenceController`) | `persist.sys.unica.vulkan` özelliğini yazar; init/boot aşamasında `debug.hwui.renderer=skiavk` veya `skiagl` ayarlanır. | `SecSettings.apk`, `init/a05_fixes.rc`, `build.prop` |
| **Yüklü uygulamaları gizleme (HMA)** | `mods/hma` | `HideAppListUtils` (`unica_hma` / `unica_hma_list`) + `services.jar` (`ComputerEngine`) paket sorgularında seçilen root/LSPosed paketlerini filtreler. | `framework.jar`, `services.jar`, `SecSettings.apk` |
| **Geliştirici seçeneklerini gizleme** | `mods/settings` (`HideDeveloperStatusUtils`) | `Settings$Global.getStringForUser()` içinde `adb_enabled`, `adb_wifi_enabled`, `development_settings_enabled` anahtarlarını seçili paketlere `"0"` döner. | `framework.jar`, `SecSettings.apk` |
| **Uygulama sürüm düşürme (Downgrade)** | `mods/settings` (`0002-Allow-app-downgrade.patch`) | `PackageManagerService` içinde `unica_allow_downgrade` açıksa `INSTALL_ALLOW_DOWNGRADE` bayrağını zorlar. | `services.jar`, `SecSettings.apk` |
| **Eski Target SDK uyumluluğu** | `mods/settings` (`0003-Allow-app-target-SDK-bypass.patch`) | `InstallPackageHelper` içinde `unica_allow_sdkbypass` açıksa minimum targetSdk kontrolünü atlar. | `services.jar`, `SecSettings.apk` |
| **ASKS devre dışı bırakma** | `mods/settings` (`0005-Allow-disable-ASKS.patch`) | `ASKSManagerService` içinde `persist.sys.unica.asks` false ise Samsung ASKS taramasını atlar. | `services.jar`, `SecSettings.apk` |
| **Güvenli ekran görüntüsü** | `mods/settings` (`0001-Allow-disabling-secure-windows.patch`) | `WindowManagerService` / `WindowState` içinde `unica_secure_ss` açıksa `FLAG_SECURE` engelini kaldırır. | `services.jar`, `SecSettings.apk` |
| **Ekran kaydı/görüntüsü algılama engeli** | `mods/settings` (`0004-Allow-disable-screen-capture-detection.patch`) | `ScreenRecordingCallbackController` ve `WindowManagerService` içinde `unica_ss_detection` açıksa callback listesini boş döner. | `services.jar`, `SecSettings.apk` |
| **Oyunlarda FPS sınırını kaldırma** | `mods/gamesprops` (`GamesPropsUtils`) | `Instrumentation.newApplication()` üzerinden `persist.sys.unica.gamehooks` açıksa hedef oyunlar için `Build.MODEL`/`MANUFACTURER` spoofing yapar. | `framework.jar`, `SecSettings.apk` |
| **Google Fotoğraflar cihaz tanımlama** | `mods/settings` (`SamsungPropsHooks`) | `Instrumentation.newApplication()` üzerinden `persist.sys.unica.gphotos` açıksa `com.google.android.apps.photos` için `Pixel XL` spoofing yapar. | `framework.jar`, `SecSettings.apk` |

---

## 2. Galaxy AI Özellikleri

| Özellik | Mekanizma / Gereksinim | Mevcut A05 ROM Durumu |
|---|---|---|
| **Photo Assist (Generative Edit / Style / Sketch)** | `PhotoEditor_AIFull` + `vexfwk_service` + `VexScanner` + `SketchBook` + 19 native `.so` + `single_bokeh_feature.json` + `AI_VERSION=20263` | Kurulu & yapılandırıldı |
| **Now Brief** | `SamsungSmartSuggestions` + `SMART_SUGGESTIONS_WIDGET` + `PERSONALIZED_DATA_CORE` + `BLUETOOTH_CONNECT` izni | Kurulu & yapılandırıldı |
| **Drawing Assist (Sketch to Image)** | `SketchBook` + `vexfwk_service` + `GENAI_SUPPORT_STYLE_TRANSFER` | Kurulu & yapılandırıldı |
| **Interpreter** | `BixbyInterpreter` + `SEC_FLOATING_FEATURE_AUDIO_CONFIG_INTERPRETER` | APK mevcut, bulut/dil paketi gerekir |
| **Call Assist** | `CallAssistant` APK + bulut/NPU dil paketi | APK mevcut; yerel NPU hızlandırma yok (MT6768) |
| **Browsing Assist / Writing Assist / Note Assist / Transcript Assist** | Samsung Internet / Keyboard / Notes / Voice Recorder + `AI_VERSION=20263` + Samsung Account bulut AI | Bulut tabanlı kısımlar `floating_feature` ile açılabilir; on-device LLM/NPU MT6768 4 GB RAM'de çalışmaz |
| **Audio Eraser** | Qualcomm/Exynos flagship DSP + özel `libaudioeraser` NPU modeli | Donanım (NPU/DSP) gerektirir |
| **Semantic Search** | `MEDIA_CONTEXT_ANALYZER` + `NLSEARCH` + Gallery/Settings Intelligence | `floating_feature` aktif |

---

## 3. Kamera ve Galeri

| Özellik | Mekanizma | Mevcut A05 ROM Durumu |
|---|---|---|
| **Object / Shadow / Reflection Eraser** | `GENAI_SUPPORT_OBJECT_ERASER`, `SHADOW_ERASER`, `REFLECTION_ERASER` + `SAIV_CONFIG_MIDAS` + `PhotoEditor_AIFull` | Kurulu & aktif |
| **Picture Remaster** | `PhotoRemasterService` + `SAIV_SUPPORT_AI_REVITAL` | Kurulu & aktif |
| **Image Clipper** | `GENAI_SUPPORT_IMAGE_CLIPPER` + `SamsungGallery2018` + `libsrib_CNNInterface` | Kurulu & aktif |
| **Samsung Kamera / Galeri İyileştirmeleri** | `floating_feature.xml` kamera/galeri bayrakları (`AI_DEWARPING`, `TORCH_BRIGHTNESS_LEVEL`, `QRCODE`, `AI_Timelapse`) | MT6768 kamera HAL ile uyumlu olanlar aktif |

---

## 4. One UI Arayüzü

| Özellik | Mekanizma | MT6768 / Mali-G52 Notu |
|---|---|---|
| **Native Live Blur / Bildirim Paneli Bulanıklığı** | `GRAPHICS_SUPPORT_PARTIAL_BLUR=TRUE`, `CAPTURED_BLUR=TRUE` | Aktif; `3D_SURFACE_TRANSITION_FLAG` MT6768'de arka plan şeffaflık hatası yaptığı için kapalı tutulur (UN1CA'nın kendi MediaTek kuralı ile birebir uyumlu) |
| **Kilit Ekranı & One UI Home Animasyonları** | `FloatingFeatureHooks` -> `LAUNCHER_CONFIG_ANIMATION_TYPE` (`HighEnd`/`Mass`/`LowEnd`/`LowestEnd`) | `classes8.dex` + `SemFloatingFeature` hook ile tam dinamik |
| **AOD Saat Geçiş Animasyonları** | `AODService_v80` + `LCD_CONFIG_AOD_BRIGHTNESS_ANIMATION` | IPS LCD panelde donanım LTPO/AMOLED olmadığından yazılım AOD çalışır |
| **Adaptive Color Tone (EAD)** | `mods/paradigm/ead` (`services.jar` + `SecSettings` + `SystemUI`) | Donanım RGB ortam ışığı sensörü ve mDNIe HW bloğu gerektirir (A05'te yok) |
| **Extra Brightness** | `SEC_FLOATING_FEATURE_LCD_SUPPORT_EXTRA_BRIGHTNESS=TRUE` | `floating_feature.xml` içinde aktif |

---

## 5. Samsung Sistem Özellikleri

| Özellik | UN1CA Modülü | Durum / Mekanizma |
|---|---|---|
| **Dual Messenger (Tüm Uygulamalar)** | `mods/daagent` | `DAAgent.apk` smali yaması veya stok Dual Messenger |
| **Multi User** | `mods/multiuser` | `framework.jar` (`MultiUserSupportsHelper`) + `fw.show_multiuserui=1`, `fw.max_users=4` |
| **Outdoor Mode** | `mods/outdoor` | `SecSettings.apk` (`SecOutDoorModePreferenceController.isAvailable() -> true`) |
| **FlipFont** | `mods/monotype` | Özel font APK desteği + sistem font yükleyici |
| **Otomatik PIN Onayı (4 Hane)** | `mods/pinconfirm` | `services.jar` (`LockSettingsService` + `SyntheticPasswordManager`: `6 -> 4`) + `SecSettings.apk` |
| **Samsung DeX** | `DEX_MODE` + DeX APK'ları + USB DP Alt-Mode | A05 USB-C 2.0 (video çıkışı yok); One UI 9 tabanında DeX APK'ları bulunmuyor; yalnızca `DESKTOP_WINDOWING` bayrağı mevcut |

---

## 6. Ek Özellikler

| Özellik | UN1CA Modülü | Durum / Mekanizma |
|---|---|---|
| **Çağrı Kaydı / Hiya Arayan Kimliği / Durum Çubuğunda İnternet Hızı** | CSC (`cscfeature.xml` / `CscFeatureHooks`) | `CscFeature_VoiceCall_ConfigRecording`, `CscFeature_Common_ConfigSvcProviderForUnknownNumber`, `CscFeature_Setting_SupportRealTimeNetworkSpeed` |
| **AltZLife** | Eski One UI / Hindistan CSC özelliği | One UI 9 / Android 17 tabanında kaldırılmış (yerini Güvenli Klasör / Gizlilik alır) |
| **BluetoothLibraryPatcher** | `patches/bluetooth` | A05 ROM'da Bluetooth canlı testte çalışıyor; `a2dp_offload` kapalı, `libbluetooth_jni` uyumlu |
| **KnoxPatch** | `mods/knoxpatch` | `KnoxPatchHooks` (`framework.jar` + `SystemProperties` bağlı) + `services.jar` ICD bypass |
| **Play Integrity / TrickyStore / Keybox** | `mods/pif`, `mods/keybox`, SukiSU Nova | UN1CA ayar menüleri hazır; SukiSU Nova + Zygisk/TrickyStore modülleri ile SELinux Enforcing bozulmadan tam uyumlu çalışır |

---

## 7. Ek Özellikler — Galaxy A05 Donanım & Uyumluluk Detay Raporu

1. **FlipFont Yönetimi (`mods/monotype`):**
   - UN1CA mekanizması: `SecSettings.apk!classes3.dex` → `SecDisplayUtils.isInvalidFont(Context, String)` metodunu `false` döndürerek 3. parti FlipFont APK imza/kaynak kontrolünü aşar.
   - A05 uyumluluğu: `SecSettings.apk` platform imzalıdır; platform imzasını bozmadan (ve imza doğrulamasını kapatmadan) Samsung'un yerleşik FlipFont / Galaxy Store yazı tipi desteği **Ayarlar → Ekran → Yazı tipi boyutu ve stili** içinde sorunsuz çalışır.
2. **Outdoor Mode (`mods/outdoor`):**
   - UN1CA mekanizması: `SecSettings.apk` → `SecOutDoorModePreferenceController.isAvailable() -> true`.
   - A05 LCD uyumluluğu: Galaxy A05 IPS LCD panelde donanımsal AMOLED HBM yoktur; bunun yerine desteklenen **Ekstra Parlaklık (`SEC_FLOATING_FEATURE_LCD_SUPPORT_EXTRA_BRIGHTNESS=TRUE`)** zaten aktiftir ve dış ortam görünürlüğünü donanımı zorlamadan artırır.
3. **AltZLife:**
   - Resmi `salvogiangri/UN1CA` deposunda ve One UI 9.0 / Android 17 tabanında AltZLife uygulaması veya servisi bulunmamaktadır (Samsung tarafından kaldırılmış, yerini Güvenli Klasör / Gizli Alan almıştır).
4. **BluetoothLibraryPatcher (`patches/bluetooth`):**
   - UN1CA mekanizması: `com.android.bt.apex` içindeki `libbluetooth_jni.so` ve `Bluetooth.apk` (A2DP sink/SBM/XLNA) yamaları.
   - A05 durumu: `/system/apex/com.android.bt.apex` (28 MB) + `ro.bluetooth.a2dp_offload.supported=false`, `persist.bluetooth.a2dp_offload.disabled=true`, `ro.bluetooth.leaudio_offload.supported=false` ile eşleştirme ve ses aktarımı canlı testte sorunsuz çalışmaktadır; yabancı cihaz kütüphanesi kopyalanmamıştır.
5. **Samsung DeX & Kablosuz Alternatifler:**
   - Donanım: Galaxy A05 USB-C portu **yalnızca USB 2.0**'dır (DisplayPort Alt-Mode / kablolu görüntü çıkışı yoktur).
   - Yazılım: One UI 9.0 tabanında DeX sistem APK'ları bulunmamaktadır.
   - Aktif Alternatifler: **Serbest Pencere / Masaüstü Pencereleme (`DESKTOP_WINDOWING=TRUE`)**, **Smart View App Cast (`SMARTVIEW_SUPPORT_APP_CAST=TRUE`)** ve **Link to Windows Remote App (`LTW_REMOTE_APP=TRUE`)** entegre edilmiştir.
6. **Adaptive Color Tone (EAD):**
   - UN1CA mekanizması: `mods/paradigm/ead` (`services.jar` + `SecSettings` + `SystemUI`) donanımsal RGB ortam ışığı renk sensörü ve Samsung mDNIe bloğu gerektirir.
   - A05 durumu: Galaxy A05 720×1600 IPS LCD panelde RGB renk sensörü ve mDNIe donanımı bulunmadığından sahte/çalışmayan sensör özelliği eklenmemiştir; yerleşik **Göz Rahatlığı Kalkanı** ve **Ekstra Parlaklık** temiz şekilde korunmaktadır.
