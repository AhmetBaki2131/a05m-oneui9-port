# Galaxy A05 (SM-A055F/DS / a05m) One UI 9.0 — Reproducible Binary & Policy Patches

Use these exact offsets/rules to port future One UI 9.x / 9.5 XGSI builds cleanly:

1. **In-Call Downlink Audio (`V2-Fix-17`)**
   - File: `/system/lib64/libaudiopolicymanagerdefault.so`
   - Offset: `0xcd908` (`AudioPolicyManager::setVoiceVolume`)
   - Patch: `b.eq 0xcd944` → `nop` (`1f 20 03 d5`) — prevents cached boot `mLastVoiceVolume=0.625` skip leaving MTK `mVoiceVolumeIndex=0` muted.

2. **Dual-SIM Real Carrier SMSC (`V2-Fix-18/19`, Vendor v6)**
   - File: `/vendor/lib64/libsec-ril.so`
   - Offsets: `0x26d83c` (`SmsManager::OnGetSmscAddressDone`: `mov x8, #0` → `mov x3, x21`) + dual NULL guards at `0x35ec54..0x35ec70`.

3. **Instant Power-Button Screen Wake (`V3-Fix-20`)**
   - File: `/system/system_ext/lib64/libcomposer_ext.so`
   - Offset: `0x18ac8` (`ComposerExt::ClientImpl::Init`)
   - Patch: `e8 f9 ff b4` (`cbz x8, 0x18a04`) → `c8 1f 00 b4` (`cbz x8, 0x18ec0`) — removes 21×100ms (2.11s) HIDL retry stall on SurfaceFlinger main thread during every `setPowerMode(0/2)`.

4. **UI / Keyboard / Lock Sound Cleanliness (`V3-Fix-21`)**
   - File: `/system/build.prop`
   - Change: `ro.audio.flinger_standbytime_ms=1000` → `5000` (prevents premature MTK FSM SmartPA shutdown & 70ms cold-open clipping).

5. **SELinux Enforcing (`vendor_sepolicy.cil`, Vendor v6)**
   - Camera HAL (`WingCam-N28`) + `priv_app_202604`, `system_app_202604`, `platform_app_202604`, `system_server_202604` read access to `vendor_csc_prop` (`secilc EXIT=0`, `UNLABELED_COUNT=0`).

6. **Dynamic Post-Boot CSC & Bixby (`V3-Fix-14g/17/22`)**
   - `system/etc/init/a05_fixes.rc`: sets `ro.csc.sales_code=${ro.boot.sales_code}` + 36-region `ro.csc.countryiso_code` ONLY on `sys.boot_completed=1` (zero RILD `PWR_PHONE_RESET`).
   - `ro.product.{system,product,system_ext}.model=SM-S911B` (keeps `/vendor` as `SM-A055F`).

7. **Bluetooth & VaultKeeper Fallback (`V2-Fix-BT`, Zero APEX Re-sign)**
   - File: `/system/lib64/libvkmanager.so`
   - Offsets: `0x4630` (`VaultKeeperManager::isInitialized` → `mov w0, #1; ret`), `0x5510` (`VaultKeeperManager::write` → `mov w0, wzr; ret`), `0x5230` (`VaultKeeperManager::read` → writes deterministic 32-byte key to `x2`, sets `*x3 = 32`, returns `0` with NULL guards).
   - Fixes `com.android.bt.apex` (`libbluetooth_jni.so` @ `0x7c75d8..0x7c7694`) 15s VaultKeeper stall/failure without breaking APEX AVB signature.
   - Disabled unsupported A2DP offload / LE Audio ISO props in `/system/product/etc/build.prop` & `/system/build.prop` (`ro.bluetooth.a2dp_offload.supported=false`, `bluetooth.le_audio.iso_interleaved_packing.enabled=false`).

8. **Lock Screen Password Crash Fix (`V2-Fix-Lock`)**
   - File: `/system/framework/services.jar` (`classes.dex`, DEX 041 container, verified `dex2oat64 --compiler-filter=verify EXIT=0`)
   - Methods patched: `StorageManagerService.isRootedDevice()` (`0x2354e4` → `false`), `DarManagerService.checkDeviceIntegrity()` (`0x8ad804` → `true`), `DarManagerService.isDeviceRootKeyInstalled()` (`0x8ada88` → `true`), `DarManagerService.isKnoxKeyInstallable()` (`0x8adcdc` → `true`).
   - File: `/system/framework/samsungkeystoreutils.jar` (`AttestParameterSpec.isVerifiableIntegrity()` @ `0x1cb4` → `true`, verified `dex2oat64 EXIT=0`).
   - Added `ro.security.keystore.keytype=gak` in `/vendor/build.prop`.

9. **Hardware Face Unlock (`V2-Fix-Face`, Vendor v7)**
   - Integrated native A05m `vendor.samsung.hardware.biometrics.face.jdm-service` (`android.hardware.biometrics.face` v4 AIDL `IFace/default`), `Tfaceunlock_ca.default.so` + 5 NDK/camera deps, `/vendor/app/anc_face_unlock/anculk_model_tee`, `manifest_jdm_face.xml`, `.rc`, and `hal_face_default` SELinux Enforcing rules (`secilc EXIT=0`, `UNLABELED=0`).
   - Added SDK 37 `FaceService` & `smartfaceservice` to `/system/priv-app/`.

10. **SIM Stability, Real-Time Status Bar Icon & Samsung IMS (`V2-Fix-SIM-IMS`)**
    - Removed conflicting AOSP static priority-500 overlays from `/vendor/overlay/`: `FrameworkResOverlayIms.apk` (was forcing `com.android.telephony.qns`/`com.google.android.iwlan`), `TelephonyOverlayIms.apk` (was forcing `config_ims_mmtel_package=com.android.imsstack` instead of `com.sec.imsservice`), and `LineagePlatfromOverlay.apk`.
    - Removed conflicting legacy `vendor.rild.libpath=mtk-ril.so` from `/system/build.prop`; pinned `persist.radio.multisim.config=dsds`, `ro.telephony.sim_slots.count=2`, `ro.vendor.multisim.simslotcount=2`, and `persist.dbg.{ims_volte,volte_avail,vt_avail,wfc_avail}_ovr=1`.
    - Added `vendor_radio_prop` read + `sehradiomanager` binder SELinux rules for `radio_202604`, `platform_app_202604` (SystemUI), `system_app_202604`, `priv_app_202604`, `system_server_202604`.

11. **Alarm Sound, 3.5mm Jack, Notch & LCD AOD Framework Overlay (`V2-Fix-Audio-Notch`)**
    - Created `/system/media/audio/alarms/` with genuine Samsung `.ogg` tones (`Homecoming.ogg`, `Morning_Xylophone.ogg`, `Atomic_Bell.ogg`, `Dream_Chimes.ogg`, `Quantum_Bell.ogg`, `Synth_Bell.ogg`, `Alarm_Classic.ogg`) and fixed nonexistent AOSP defaults (`Alarm_Classic.ogg`/`Ring_Synth_04.ogg`/`OnTheHunt.ogg`) in `/vendor/build.prop` & `/system/build.prop`.
    - Built & installed signed static RRO `/system/product/overlay/FrameworksResOverlayA05m.apk` (priority `99`, overriding F07 `a07fxx` priority `1`; verified `idmap2 EXIT=0` with 15/15 mappings): exact A05m U-notch cutout (`M 0,0 H -25.6 V 35.2 H 25.6 V 0 H 0 Z @dp`, `status_bar_height_portrait=70px`), `config_useDevInputEventForAudioJack=true` (MT6358 accdet), IMS bools, and `config_dozeAlwaysOnDisplayAvailable=true` (default OFF).

12. **Theme Fix, Game Booster, Real Edge Panel (`CocktailBarManagerService`), Real AOD (`AODService_v80`), AI Smart Select, Now Brief & Galaxy AI (`V2-Fix-Features`)**
    - **Edge Panel / HoneySpace crash root cause fixed:** F07's `services.jar` was compiled WITHOUT `com.android.server.cocktailbar.*` (`CocktailBarManagerService`), causing `TouchWizHome_2017` (`EdgeSettingMainActivity`) to crash on `ServiceManager.getService("CocktailBarService") == null`. Replaced `services.jar` with matched S23 One UI 9.0 SDK 37 `services.jar` (all 25 `CocktailBar` classes + UN1CA deknox/knoxpatch), ported all 3 A05m `BatteryService`/`HealthRegCallbackAidl`/`HealthServiceWrapperAidl$$Lambda0` live-5s `IHealth/default` patches + 4 Lockscreen/Knox patches (`dex2oat64 --compiler-filter=verify EXIT=0`), added `com.sec.feature.cocktailbar.xml` + `com.sec.feature.cocktailpanel.xml` + `ro.factory.model=SM-A055F` (Edge Lighting corner radius), and installed S23 `TouchWizHome_2017`, `TaskEdgePanel_v3.2`, `ClipboardEdge`, `CocktailQuickTool`, `PeopleStripe`.
    - **Real Always On Display (`AODService_v80`):** Replaced `ClockPack_v80` with official Samsung-signed One UI 9.0 SDK 37 `AODService_v80.apk` (`v8.9.67.3`, identical Samsung platform cert SHA-256 `34:DF:0E:7A:...`), added `com.samsung.feature.aodservice_v10.xml` + `privapp-permissions-com.samsung.android.app.aodservice.xml`, set `SEC_FLOATING_FEATURE_FRAMEWORK_CONFIG_AOD_ITEM=aodversion=8` (LCD-safe non-fullscreen/non-LTPO mode), and configured LCD-safe DOZE backlight (`config_screenBrightnessDoze=15`, `config_dozeAlwaysOnDisplayAvailable=true`, default OFF) in `FrameworksResOverlayA05m.apk` (`idmap2 EXIT=0`).
    - **Themes, Game Booster & Galaxy AI:** Removed China-only `LOCAL_THEME_DOWNLOAD` from `floating_feature.xml`, updated `ThemeCenter`/`ThemeStore` to S23 SDK 37, and installed `GameTools_Dream`, S23 `SmartCapture` (111 MB, AI Smart Select), `Moments`, `SamsungSmartSuggestions`, `BixbyInterpreter`, `BixbyVisionFramework3.5`, `VisionIntelligence3.7`, `PhotoRemasterService`, `LiveEffectService`, `AdaptSound_C`, `VisualCloudCore`, and `/system/saiv/{image_understanding,textrecognition}` (keeping MTK-safe `PhotoEditor_Lite`).
