# UN1CA Bağımlılıklar Haritası (Galaxy A05 / Android 17)

## 1. Framework (`framework.jar`) Bağımlılıkları
- **`classes8.dex` (Android 17 `d8` ile sıfırdan derlenen temiz UN1CA sınıfları):**
  - `io.mesalabs.unica.SamsungPropsHooks` (Google Fotoğraflar spoofing + birleşik güvenli giriş noktası)
  - `io.mesalabs.unica.GamesPropsUtils` (Oyun FPS spoofing)
  - `io.mesalabs.unica.KnoxPatchHooks` (`ro.boot.warranty_bit=0` spoofing)
  - `io.mesalabs.unica.HideDeveloperStatusUtils` (`adb_enabled` / `development_settings_enabled` gizleme)
  - `io.mesalabs.unica.HideAppListUtils` (`unica_hma` / `unica_hma_list` yönetimi)
  - `io.mesalabs.unica.FloatingFeatureHooks` (Launcher animasyon türü + Live Blur kontrolü)
  - `io.mesalabs.unica.CscFeatureHooks` (Çağrı kaydı, Hiya, durum çubuğunda internet hızı, ülke kodu)
  - `io.mesalabs.unica.PlayIntegrityHooks` & `io.mesalabs.unica.KeyboxImitationHooks` (SecSettings entegrasyonu)
- **Hook Noktaları (Kendi çalışan A05 `framework.jar` tabanında):**
  - `classes.dex`: `android.app.Instrumentation.newApplication` -> `SamsungPropsHooks.init`
  - `classes3.dex`: `android.os.SystemProperties.get` -> `KnoxPatchHooks.onSystemPropertiesGet`
  - `classes3.dex`: `android.provider.Settings$Global.getStringForUser` -> `HideDeveloperStatusUtils.shouldHideDevStatus`
  - `classes4.dex`: `android.telephony.SignalStrength` (Canlı Sinyal Çubuğu yaması korunur)
  - `classes6.dex`: `com.samsung.android.feature.SemFloatingFeature` -> `FloatingFeatureHooks`, `com.samsung.android.core.pm.multiuser.MultiUserSupportsHelper` -> Multi User

## 2. System Server (`services.jar`) Bağımlılıkları
- `com.android.server.pm.PackageManagerService` -> `unica_allow_downgrade`
- `com.android.server.pm.InstallPackageHelper` -> `unica_allow_sdkbypass`
- `com.android.server.pm.ComputerEngine` -> `HideAppListUtils.shouldHideAppList` (gerçek HMA filtreleme)
- `com.android.server.asks.ASKSManagerService` -> `persist.sys.unica.asks`
- `com.android.server.wm.WindowManagerService` / `WindowState` -> `unica_secure_ss`
- `com.android.server.wm.ScreenRecordingCallbackController` & `WindowManagerService` -> `unica_ss_detection`
- `com.android.server.locksettings.LockSettingsService` & `SyntheticPasswordManager` -> 4 haneli otomatik PIN onayı

## 3. Sistem Uygulamaları ve Native Kütüphaneler
- **UN1CA Ayarlar:** `system/priv-app/SecSettings/SecSettings.apk` + `/system/etc/unica_blocklist.xml`
- **Galaxy AI Photo Editor:** `PhotoEditor_AIFull`, `vexfwk_service`, `VexScanner`, `SketchBook`, `/system/cameradata/portrait_data/single_bokeh_feature.json`, 19 native `.so` (`vexfwk`, `midas`, `arcsoft_photoeditor`, `libtensorflowlite_c`, `libsrib_CNNInterface`, `libbeautyshot`, `libBeauty_v4`, `libFace_Landmark_API`, `libDLInterface_aidl`, `libsnap_aidl`, `vendor.samsung.hardware.snap-V3-ndk`).
- **Now Brief:** `SamsungSmartSuggestions` + `default-permissions-com.samsung.android.smartsuggestions.xml` + `BLUETOOTH_CONNECT`.

## 4. SELinux & Init Bağımlılıkları (Enforcing Korunur)
- `vendor_sepolicy.cil`: Yüz tanıma (`hal_face_default` -> `hal_graphics_allocator_client`, `gz_device`) + IMS/VoLTE (`system_app_202604` / `radio_202604` -> `proc_net_202604`, `rild_socket`, `imsd`, `net_admin`/`net_raw`).
- `plat_property_contexts`: `ro.unica.*` bağlamları; `persist.sys.unica.*` standart `system_prop` altındadır.
- `/system/etc/init/a05_fixes.rc`: LCD backlight, ZRAM/VM optimizasyonu, dinamik `ro.csc.countryiso_code`, `persist.sys.unica.vulkan` tetikleyicisi.
