# UN1CA Değişiklik Günlüğü — Galaxy A05 (SM-A055F/DS)

## 2026-12-21 — V2 + UN1CA Faz 1 & Optimizasyon
- **Canlı Sinyal Çubuğu:** `framework.jar!classes4.dex` (`SignalStrength.getVendorLevel` / `semGetVendorLevel`) + `telephony-common.jar` — **DSU'da doğrulandı.**
- **IMS / VoLTE:** `vendor_sepolicy.cil` içine `system_app_202604` / `radio_202604` -> `proc_net_202604`, `rild_socket`, `imsd` ve `imsd` `net_admin`/`net_raw` kuralları eklendi — **DSU'da doğrulandı.**
- **Yüz Tanıma:** `vendor_work/lib64/libcamera_metadata.so`, `libispcameraca.so`, `face.jdm-service` (`0x187e0 -> nop`) + `hal_face_default` SELinux kuralları — **DSU'da kayıt & kilit açma doğrulandı.**
- **UN1CA Ayarlar & `classes8.dex` Hook'ları:**
  - Android 17 `d8` ile sıfırdan derlenen `classes8.dex` kendi çalışan `framework.jar`'ımıza eklendi (`dex2oat64 STRICT verify EXIT: 0`).
  - `Instrumentation.newApplication` -> `SamsungPropsHooks.init` (Google Fotoğraflar + `GamesPropsUtils` + `KnoxPatchHooks`).
  - `SystemProperties.get` -> `KnoxPatchHooks.onSystemPropertiesGet`.
  - `Settings$Global.getStringForUser` -> `HideDeveloperStatusUtils.shouldHideDevStatus`.
  - **DSU'da açılış ve Sistem Aldatma menülerinin (`Donanım doğrulamasını aldat`, `Play Integrity Fix`, `Yüklü uygulamaları gizle`, `Geliştirici seçeneklerini gizle`) tamamı doğrulandı.**
- **Galaxy AI & One UI 9 Özellikleri:** `PhotoEditor_AIFull`, `vexfwk_service`, `VexScanner`, `SketchBook`, 19 native `.so`, `single_bokeh_feature.json`, `Now Brief` izinleri.
- **Helio G85 / 4 GB RAM Optimizasyonları:** `dalvik.vm.usap_pool_enabled=true`, `pm.dexopt.bg-dexopt=speed-profile`, `debug.sf.latch_unsignaled=1`, `LMKD` (PSI/thrashing) ayarı, `vfs_cache_pressure=60`, `watermark_scale_factor=20`, `power_efficient` workqueue, `persist.ims.disableADBLogs=1`.

## 2026-12-21 — V3 UN1CA Faz 2 & Faz 3 Entegrasyonu (DSU Testine Hazır)
- **`framework.jar` (`classes6.dex` + `classes8.dex`, `dex2oat64 STRICT verify EXIT: 0`):**
  - `FloatingFeatureHooks` (`SemFloatingFeature.getString`/`getBoolean`): **Launcher Animasyon Türü** (`HighEnd`/`Mass`/`LowEnd`/`LowestEnd`) + **Live Blur** kontrolü.
  - `CscFeatureHooks` (`SemCscFeature.get`): **Çağrı Kaydı** (`RecordingAllowed`), **Hiya Arayan Kimliği** (`whitepages,whitepages,on`), **Durum Çubuğunda Gerçek Zamanlı İnternet Hızı** (`TRUE`).
  - `MultiUserSupportsHelper.getConfigStatusMultiUser() -> true` + `build.prop` (`fw.show_multiuserui=1`, `fw.max_users=4`).
- **`services.jar` (`dex2oat64 STRICT verify EXIT: 0`):**
  - `LockSettingsService` + `SyntheticPasswordManager`: **4 Haneli Otomatik PIN Onayı** (`0x6 -> 0x4`).
  - `WindowState.isSecureLocked()`: **Güvenli Ekran Görüntüsü** (`unica_secure_ss`).
  - `ScreenRecordingCallbackController.dispatchCallbacks()`: **Ekran Kaydı Algılama Engeli** (`unica_ss_detection`).
  - `InstallPackageHelper.preparePackage()`: **Eski Target SDK Uyumluluğu** (`unica_allow_sdkbypass`).
  - `PackageManagerService.verifyReplacingVersionCode()`: **Uygulama Sürüm Düşürme / Downgrade** (`unica_allow_downgrade`).
- **Init (`a05_fixes.rc`):** `persist.sys.unica.vulkan` -> `debug.hwui.renderer` (`skiavk` / `skiagl`) tetikleyicisi eklendi.
- **V2 Yedek Recovery ZIP (100% Round-Trip SHA-256 Doğrulandı):**
  - `/storage/FF3D-FE40/ROM/OneUI9_0_A055F_V2_UN1CA.zip` (4.23 GiB)
  - SHA-256: `caf073cd8fd8282b0bef032c14411f3879acd27dba24bdb24176f2d4d9150072`

- **V3 Final Recovery ZIP (100% Round-Trip SHA-256 Doğrulandı, Sıfır Tekrarlı):**
  - `/storage/FF3D-FE40/ROM/OneUI9_0_A055F_V3_UN1CA.zip` (4.23 GiB, `4545329019` bayt)
  - SHA-256: `4a7a64cc38871d93a6f63d07c531261a2441c63387ea261297282b9bd96670f3`
