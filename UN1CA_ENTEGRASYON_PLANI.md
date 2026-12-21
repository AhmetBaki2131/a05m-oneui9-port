# UN1CA Entegrasyon Planı — Galaxy A05 (One UI 9.0 / Android 17)

## Temel Prensip
- **Kendi çalışan A05 `framework.jar`, `services.jar`, `vendor.img`, RIL, IMS, Yüz Tanıma ve kamera yapımızı koru.**
- S23'ten kör kopyalama yapma; her UN1CA özelliğini kendi A05 DEX'lerimize cerrahi smali yamaları ve Android 17 `d8` ile derlenen `classes8.dex` üzerinden ekle.
- Her aşamada **`dex2oat64 --compiler-filter=verify --abort-on-hard-verifier-error`**, **`e2fsck -fn`** ve **DSU canlı açılış testi (`userdata_gsi` silinmeden)** zorunludur.

---

## Faz 1 — Temel UN1CA Çekirdeği (TAMAMLANDI & DOĞRULANDI)
- [x] UN1CA `SecSettings.apk`, `unica_blocklist.xml`, `ro.unica.*` özellikleri
- [x] `classes8.dex` (`SamsungPropsHooks`, `GamesPropsUtils`, `KnoxPatchHooks`, `HideDeveloperStatusUtils`, `HideAppListUtils`, `CscFeatureHooks`, `PlayIntegrityHooks`, `KeyboxImitationHooks`)
- [x] `framework.jar` hook'ları: `Instrumentation.newApplication`, `SystemProperties.get`, `Settings$Global.getStringForUser`
- [x] Galaxy AI Photo Editor (`PhotoEditor_AIFull` + 19 native lib + `single_bokeh_feature.json`), Now Brief, SketchBook, VexScanner
- [x] Helio G85 / 4 GB RAM / Mali-G52 performans, LMKD, USAP ve pil optimizasyonları

## Faz 2 — Gelişmiş `framework.jar` & `init` UN1CA Özellikleri (SONRAKİ ADIM)
1. **`FloatingFeatureHooks` (`classes8.dex` + `SemFloatingFeature`):**
   - `SEC_FLOATING_FEATURE_LAUNCHER_CONFIG_ANIMATION_TYPE` -> `persist.sys.unica.launcher_anim_type` (`HighEnd`/`Mass`/`LowEnd`/`LowestEnd`)
2. **Vulkan Renderer Init Tetikleyicisi (`a05_fixes.rc`):**
   - `on property:persist.sys.unica.vulkan=true` -> `setprop debug.hwui.renderer skiavk`
   - `on property:persist.sys.unica.vulkan=false` -> `setprop debug.hwui.renderer skiagl`
3. **Multi User (`framework.jar` + `build.prop`):**
   - `MultiUserSupportsHelper` + `fw.show_multiuserui=1`, `fw.max_users=4`
4. **CSC Özellikleri (`CscFeatureHooks` -> `SemCscFeature`):**
   - Çağrı kaydı (`CscFeature_VoiceCall_ConfigRecording=RecordingAllowed`)
   - Hiya arayan kimliği (`CscFeature_Common_ConfigSvcProviderForUnknownNumber=whitepages,whitepages,on`)
   - Durum çubuğunda gerçek zamanlı internet hızı (`CscFeature_Setting_SupportRealTimeNetworkSpeed=TRUE`)

## Faz 3 — Gerçek `services.jar` UN1CA Hook'ları
1. **App Downgrade (`PackageManagerService.smali`):** `unica_allow_downgrade`
2. **Old Target SDK Bypass (`InstallPackageHelper.smali`):** `unica_allow_sdkbypass`
3. **ASKS Toggle (`ASKSManagerService.smali`):** `persist.sys.unica.asks`
4. **Secure Screenshot (`WindowManagerService` / `WindowState`):** `unica_secure_ss`
5. **Screen Capture Detection Disable (`ScreenRecordingCallbackController` + `WMS`):** `unica_ss_detection`
6. **4 Haneli Otomatik PIN Onayı (`LockSettingsService` + `SyntheticPasswordManager`):** `6 -> 4`
7. **Gerçek Hide My Applist (`ComputerEngine.smali`):** `HideAppListUtils.shouldHideAppList`

## Faz 4 — Doğrulama ve Final Paketleme
- `dex2oat64 STRICT verify EXIT: 0` (`framework.jar` + `services.jar`)
- `e2fsck -fn system.img EXIT=0`, `fsck.erofs vendor.img EXIT=0`, `UNLABELED_COUNT=0`
- DSU canlı açılış ve özellik doğrulama testi
- UN1CA tarzı brotli + SHA-256 doğrulamalı Final Recovery ZIP üretimi
