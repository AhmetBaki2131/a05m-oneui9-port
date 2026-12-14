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
