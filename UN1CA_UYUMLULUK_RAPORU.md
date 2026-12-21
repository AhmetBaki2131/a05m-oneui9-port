# UN1CA Uyumluluk Raporu — Samsung Galaxy A05 (SM-A055F/DS / a05m)

**Hedef Donanım:** MT6768 Helio G85 | ARM Mali-G52 MC2 | 4 GB RAM | 720×1600 IPS LCD | Android 17 (SDK 37) | Linux 6.6.163 | SELinux Enforcing | SukiSU Nova

### Sınıflandırma Anahtarı
- **A)** Doğrudan entegre edilebilir (config / prop / overlay / init)
- **B)** Framework / `services.jar` değişikliği gerekiyor
- **C)** Samsung'a özel bağımlılıklar / APK / bulut servisleri gerekiyor
- **D)** Donanım desteği gerekiyor (A05'te sınırlı veya yok)
- **E)** Uyumsuz veya uygulanamaz

---

## Tam Özellik Uyumluluk Matrisi

| # | Kategori | Özellik | Sınıf | A05 Uyumluluğu & Teknik Not |
|---|---|---|---|---|
| 1 | UN1CA Özel | Live Blur açma/kapatma | **B** | `PARTIAL_BLUR` + `CAPTURED_BLUR` çalışır; `3D_SURFACE_TRANSITION_FLAG` MT6768'de görsel bozulma yaptığı için UN1CA kuralıyla kapalı tutulur. |
| 2 | UN1CA Özel | Launcher animasyon özelleştirme | **B** | `FloatingFeatureHooks` -> `SemFloatingFeature` hook ile %100 uyumlu. |
| 3 | UN1CA Özel | Vulkan Renderer seçenekleri | **A** | `persist.sys.unica.vulkan` -> `init` tetikleyicisi ile `debug.hwui.renderer=skiavk/skiagl` (Mali-G52 Vulkan 1.1 destekli). |
| 4 | UN1CA Özel | Yüklü uygulamaları gizleme (HMA) | **B** | `HideAppListUtils` (`classes8.dex`) + `services.jar` (`ComputerEngine`) hook ile %100 çalışır. |
| 5 | UN1CA Özel | Geliştirici seçeneklerini gizleme | **B** | `HideDeveloperStatusUtils` + `Settings$Global` hook (Entegre & boot doğrulandı). |
| 6 | UN1CA Özel | Uygulama sürüm düşürme (Downgrade) | **B** | `services.jar` (`PackageManagerService`) hook ile %100 çalışır. |
| 7 | UN1CA Özel | Eski Target SDK uyumluluğu | **B** | `services.jar` (`InstallPackageHelper`) hook ile %100 çalışır. |
| 8 | UN1CA Özel | ASKS devre dışı bırakma | **B** | `services.jar` (`ASKSManagerService`) hook ile %100 çalışır. |
| 9 | UN1CA Özel | Güvenli ekran görüntüsü | **B** | `services.jar` (`WindowManagerService` / `WindowState`) hook ile %100 çalışır. |
| 10 | UN1CA Özel | Ekran kaydı algılama engeli | **B** | `services.jar` (`ScreenRecordingCallbackController` + `WMS`) hook ile %100 çalışır. |
| 11 | UN1CA Özel | Oyunlarda FPS sınırını kaldırma | **B** | `GamesPropsUtils` + `Instrumentation` hook (Entegre & boot doğrulandı). |
| 12 | UN1CA Özel | Google Fotoğraflar cihaz tanımlama | **B** | `SamsungPropsHooks` + `Instrumentation` hook (Entegre & boot doğrulandı). |
| 13 | Galaxy AI | Photo Assist (Fotoğraf Düzenleyici) | **C** | `PhotoEditor_AIFull` + `vexfwk_service` + 19 native lib + `single_bokeh_feature.json` entegre edildi. |
| 14 | Galaxy AI | Drawing Assist | **C** | `SketchBook` + `vexfwk_service` entegre edildi. |
| 15 | Galaxy AI | Now Brief | **C** | `SamsungSmartSuggestions` + izin XML + `a05_fixes.rc` `BLUETOOTH_CONNECT` izni entegre edildi. |
| 16 | Galaxy AI | Semantic Search | **A/C** | `MEDIA_CONTEXT_ANALYZER` + `NLSEARCH` aktif. |
| 17 | Galaxy AI | Interpreter / Call Assist | **C/D** | APK'lar mevcut; MT6768'de NPU olmadığı için yalnızca bulut/çevrimiçi dil paketleriyle sınırlı çalışır. |
| 18 | Galaxy AI | Browsing / Writing / Note / Transcript Assist | **C** | Bulut AI özellikleri Samsung uygulamaları + Samsung Account ile çalışır; on-device LLM 4 GB RAM/NPU sınırından dolayı çalışmaz. |
| 19 | Galaxy AI | Audio Eraser | **D** | Özel flagship DSP/NPU modeli gerektirir; MT6768 donanımı desteklemez. |
| 20 | Kamera/Galeri | Object / Shadow / Reflection Eraser | **C** | `PhotoEditor_AIFull` + `MIDAS` native kütüphaneleriyle entegre edildi. |
| 21 | Kamera/Galeri | Picture Remaster & Image Clipper | **C** | `PhotoRemasterService` + `SamsungGallery2018` + `GENAI_SUPPORT_IMAGE_CLIPPER` entegre edildi. |
| 22 | Kamera/Galeri | Samsung Kamera & Galeri iyileştirmeleri | **A** | MT6768 kamera HAL'ı bozmayacak `floating_feature` bayrakları aktif. |
| 23 | One UI Arayüz | Native Live Blur & Bildirim Paneli Blur | **A** | `PARTIAL_BLUR` + `CAPTURED_BLUR` aktif. |
| 24 | One UI Arayüz | Kilit Ekranı & One UI Home Animasyonları | **B** | `FloatingFeatureHooks` ile özelleştirilebilir. |
| 25 | One UI Arayüz | AOD Saat Geçiş Animasyonları | **D** | Yazılım AOD çalışıyor; donanımsal LTPO/AMOLED geçiş animasyonu IPS LCD panelde desteklenmez. |
| 26 | One UI Arayüz | Adaptive Color Tone | **D** | RGB ortam ışığı sensörü ve mDNIe donanım bloğu gerektirir (A05'te yok). |
| 27 | One UI Arayüz | Extra Brightness | **A** | `SEC_FLOATING_FEATURE_LCD_SUPPORT_EXTRA_BRIGHTNESS=TRUE` aktif. |
| 28 | Sistem | Dual Messenger | **C** | Samsung `DAAgent` ile desteklenir. |
| 29 | Sistem | Multi User | **B** | `MultiUserSupportsHelper` + `fw.show_multiuserui=1`, `fw.max_users=4` ile %100 çalışır. |
| 30 | Sistem | Outdoor Mode | **C** | `SecSettings` `SecOutDoorModePreferenceController` ile açılabilir (IPS LCD'de yüksek parlaklık modu). |
| 31 | Sistem | FlipFont | **A/C** | Samsung Monotype/FlipFont desteği `SecSettings` içinde mevcut. |
| 32 | Sistem | Otomatik PIN Onayı (4 hane) | **B** | `services.jar` (`LockSettingsService` + `SyntheticPasswordManager`) `6 -> 4` yaması ile %100 çalışır. |
| 33 | Sistem | Samsung DeX | **E** | A05 USB-C 2.0 (DP Alt-Mode yok) ve One UI 9 sistem imajında DeX APK'ları mevcut değil; yalnızca serbest pencere (`DESKTOP_WINDOWING`) desteklenir. |
| 34 | Ek | Çağrı Kaydı / Hiya / İnternet Hızı | **B/C** | `SemCscFeature` / `CscFeatureHooks` üzerinden güvenli şekilde etkinleştirilebilir (RIL/IMS'yi bozmadan). |
| 35 | Ek | AltZLife | **E** | Samsung tarafından One UI 9 / Android 17'de tamamen kaldırıldı. |
| 36 | Ek | BluetoothLibraryPatcher | **A** | Mevcut ROM'da Bluetooth sorunsuz çalışıyor; A2DP offload kapalı. |
| 37 | Ek | KnoxPatch | **B** | `KnoxPatchHooks` (`framework.jar` + `SystemProperties`) entegre edildi; `services.jar` ICD bypass eklenebilir. |
| 38 | Ek | Play Integrity & TrickyStore | **B/C** | UN1CA PIF/Keybox arayüzü hazır; SukiSU Nova + TrickyStore ile SELinux Enforcing korunarak tam uyumlu. |
