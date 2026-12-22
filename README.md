# Samsung Galaxy A05 (SM-A055F/DS) — One UI 9.0 / Android 17 (SDK 37) XGSI Port (V1 Release)

> **CRITICAL DEVICE WARNING/STRICT DEVICE WARNING**
This package is ONLY for the Samsung Galaxy A05 (`SM-A055F/DS`, codename `a05m`, MediaTek MT6768 Helio G85, 4 GB RAM, 720×1600 60 Hz LCD)**.
> **DO NOT install this on `SM-A055M`, `SM-A057F` (A05s / Snapdragon), `SM-A055G` or any other device — there is a risk of hard-brick/modem damage.**

---

## 1. Overview / Build Information

- **Baz Sistem (XGSI):** Galaxy F07 (`SM-E075F`, `E075FXXS7DZK3`) One UI 9.0 / Android 17 (SDK 37) MysticGSI
- **Target Device & Base:** Samsung Galaxy A05 (`SM-A055F/DS`, `a05m`, stock base `A055FXXSHDZF1`, Vendor API 34)
- **Required Kernel:** `6.6.163-android15-8-ge73a22da718a-4k` (`A05m-AOSP-6.6.163-SukiSU-Nova-Fixed-OrangeFox.zip`)
- **Security:** **SELinux Enforcing** (all system and patched vendor contexts verified, `secilc EXIT=0`, `UNLABELED_COUNT=0`, `e2fsck -fn EXIT=0`)
- **Region / CSC:** Dynamic (36+ global CSC regions are automatically recognized via `ro.boot.sales_code`; fixed `TUR` is not embedded)

---

## 2. Feature Status Table (Honest Test Report)

### ✅ Working Features (Verified on Device)
| Feature | Status | Notes |
|---|---|---|
| Boot & SELinux Enforcing | **Working** | Clean boot, `e2fsck -fn EXIT=0`, `fsck.erofs PASS` |
| Dual SIM & 4G LTE | **Working** | SIM1 + SIM2 detection and mobile data activated |
| Voice Calls (Handset + Speaker + Microphone) | **Working** | Clear two-way audio with `libaudiopolicymanagerdefault.so` voice policy patch |
| Dual SIM SMS (Sending & Receiving) | **Working** | `libsec-ril.so` genuine operator SMSC patch (Turkcell & Türk Telekom verified) |
| Rear & Front Camera (`WingCam-N28`) | **Working** | Local A05 MediaTek camera libraries & SELinux permissions |
| Wi-Fi & Charging / Battery | **Working** | Stable connection and charging notification |
| Media Sound & Short UI/Keyboard/Lock Sounds | **Working** | Fixed SmartPA interruption with `ro.audio.flinger_standbytime_ms=5000` |
| Instant Power Button Screen On/Off | **Working** | Patched `libcomposer_ext.so` 2.11 sec HIDL wait error (~190 ms) |
| Samsung Bixby (Side Button / App) | **Working** | S23 One UI 9 Bixby + dynamic post-boot CSC; *Opens with Side Button → Press and hold → Bixby* |
| Photo Editor (`PhotoEditor_Lite`) | **Working** | Crash-free MediaTek One UI 9 editor + Object/Shadow/Reflection Remover |
| Game Booster & EasterEgg | **Working** | Fully functional |

### ❌ Non-working / Hardware and Vendor Restrictions (Known Limits)
- **Samsung DeX (Wired & Wireless):** The A05 USB-C port is USB 2.0 (no DP Alt Mode) and the A05 `/vendor` does not include MediaTek WFD/Miracast HAL (`libwfd*`).
- **Always On Display (AOD):** The A05 has an IPS/PLS LCD screen (not OLED); it is turned off to reduce battery drain and the risk of backlight failure.
- **Edge Panel:** F07 is disabled because `EdgeSettingMainActivity` crashed on `HoneySpace`.
- **"Hi Bixby" Screen Off Voice Wake-Up & Bixby Turkish Voice:** The A05 MT6768 DSP chip does not have Samsung Barge-In firmware (`VoiceWakeup status = -1`); also, Samsung servers do not support Bixby Turkish voice. (Note: In One UI 7/8/9, Samsung uses Google Gemini as the `Default Digital Assistant`; Bixby is assigned via *Settings → Advanced features → Side button*.)
- **S23 Generative AI Photo Editor (`PhotoEditor_AIFull`):** It will not work on MT6768 + 385 MB `/vendor` because it requires Qualcomm Snapdragon/SNPE and 241 MB S23 `/vendor/etc/saiv` files; the crash-free `PhotoEditor_Lite` is used instead.

### ⚠️ Untested / Final Optimization Note
- **Bluetooth voice/calls, GPS location lock, VoLTE/VoWiFi, FM Radio, HotSpot:** Extensive field testing has not been conducted.
- **`V3-Opt-6` last 7 fluidity settings** (triple buffering, 60Hz SF, GL pre-boot, 4GB DHA and `vm.stat_interval=10`, live verified on stock A05): verified with `e2fsck -fn EXIT=0` but not further tested on a final DSU boot (all match stock A05 values exactly).

---

## 3. Package Contents & SHA-256 Validation Hashes

Always verify the SHA-256 values before installation:

| File | Description | SHA-256 |
|---|---|---|
| `OneUI9_A05_V1V2V3.img` | Patched One UI 9.0 System Image (EXT4, 7.8 GB) | `59fcdb6bdd1f23bead5156a5e9ed609fa9e3dcfd76628330e33b08cacb2e6fcc` |
| `A055F_OneUI9_Install_Vendor_Patched.zip` | OrangeFox Yamalı Vendor v6 ZIP (EROFS + SEPolicy + RIL SMSC) | `e6616a7179dd69f2abff0a1e90c1d2bc1c2cd230caa629abdd37282b994ac598` |
| `A055F_OneUI9_Restore_Vendor_Orig.zip` | One-Click Stock Vendor Restore ZIP | `ec322febc3dd12b7429ccb666a94e462d45aab7e4e93fdb50990b3eec4f036d5` |
| `A05m-AOSP-6.6.163-SukiSU-Nova-Fixed-OrangeFox.zip` | Zorunlu 6.6.163 Kernel ZIP | `42ef2e2b17917380e82b27df374e4563d6ef996d66572eb26f6c39c3a8cac48a` |
| `odm.img` | Stock `A055FXXSHDZF1` ODM section (749 KB, for different stock bases) | `84a710f66933146715de3c93f88600bc5986072fb000ce456566ddf1d961e077` |
| `odm_dlkm.img` | Stock `A055FXXSHDZF1` ODM_DLKM section (348 KB, for different stock bases) | `b0f7699482ca30d695c55c9ce7b043944da0c0a99c46873d5b8e5fffad9b983d` |

---

## 4. Installation Guide

### Requirements
1. Unlocked Bootloader (`OEM Unlocking` enabled, **Knox 0x1 permanently triggered**).
2. **OrangeFox Recovery** must be installed.
3. The device must have the **stock `A055FXXSHDZF1`** base (if you are on a different stock One UI version, match the `odm.img` and `odm_dlkm.img` sections in the package via `fastbootd`).
4. **Important:** Make sure all your data and stock vendor backup is on the SD card/PC.

### Method A — Secure Installation with DSU Sideloader (Recommended)
1. Log in to **OrangeFox Recovery**.
2. Flash the `A05m-AOSP-6.6.163-SukiSU-Nova-Fixed-OrangeFox.zip` file.
3. Flash the `A055F_OneUI9_Install_Vendor_Patched.zip` file (it will automatically perform SHA-256 read verification).
4. Open the stock system normally, then open the **DSU Sideloader** application.
5. Select the `OneUI9_A05_V1V2V3.img` file as the system image (a user data size of at least 8–16 GB is recommended) and start the installation.
6. Switch to One UI 9.0 by tapping **"Restart"** from the notification bar.

### Method B — Permanent `super` Installation (For Advanced Users)
- The Galaxy A05 `super` partition is `9,126,805,504` bytes (~8.50 GB) in size. To fit the `OneUI9_A05_V1V2V3.img` file into the `super` partition, it needs to be reduced to approximately 7.2 GB using `e2fsck -f` + `resize2fs -M` before permanent installation. Then, the stock `product` / `system_ext` partitions must be deleted (`delete-logical-partition`) on `fastbootd`, and the `system`, `vendor`, `odm`, and `odm_dlkm` partitions must be written. Finally, **Format Data** must be performed.

### One-Click Rollback to Stock Vendor
1. Log in to **OrangeFox Recovery**.
2. Flash the `A055F_OneUI9_Restore_Vendor_Orig.zip` file.
3. Restart — the original stock `vendor` partition will be restored exactly as it was.

---

## 5. Changelog (V1 / V2 / V3 Summary)

- **V1 (Basic Boot & Hardware):** A05 `leds_mtk` backlight refresh (`a05_fixes.rc`), 60 Hz LCD & HDR-off SurfaceFlinger compatibility, basic system/vendor compatibility under `SELinux Enforcing`.
- **V2 (Phone, Ses, SMS & Camera):**
  - `V2-Fix-17`: Patch `/system/lib64/libaudiopolicymanagerdefault.so` (`0xcd908`) — completely resolved the error of no sound coming from the other end during calls (MTK `mVoiceVolumeIndex=0` mute).
  - `V2-Fix-18/19` (Vendor v4/v5/v6): Patch `/vendor/lib64/libsec-ril.so` (`0x26d83c` + `0x35ec54..0x35ec70`) — Fixed Samsung stock NULL/x3 error, correcting Dual SIM real operator SMSC reading and SMS sending.
  - Camera (`WingCam-N28`) & SELinux rules have been corrected.
- **V3 (Bixby, Screen Wake-up, Sound Quality & Optimization):**
  - `V3-Fix-14g/14h/17/22`: S23 One UI 9 `Bixby` + `BixbyWakeup` added; `ro.csc.sales_code` and `ro.csc.countryiso_code` for regions 36+ are only set with local `init` after `sys.boot_completed=1` to prevent RILD `PWR_PHONE_RESET`; read permission added to `vendor_csc_prop` in `vendor_sepolicy.cil` (Vendor v6).
  - `V3-Fix-16/18-REVERT`: Crash-free MediaTek One UI 9 `PhotoEditor_Lite` + Object/Shadow/Reflection Remover preserved.
  - `V3-Fix-20`: Patch `/system/system_ext/lib64/libcomposer_ext.so` (`0x18ac8`) — Removed the HIDL loop that locked `SurfaceFlinger` for 2.11 seconds on every screen turn on/off (~2.35 sec → ~190 ms).
  - `V3-Fix-21`: Fixed the MTK SmartPA interruption of short UI sounds such as keyboard/lock sounds with `ro.audio.flinger_standbytime_ms=5000`.
  - `V3-Opt-2/4/5/6`: Temporary log service (`mystic.rc`) removed; secure debloat (`FBInstaller_NS`, `FBServices`, `MAPSAgent`, `ChromeCustomizations`, `Google Duo`); stock A05 certified Vulkan HWUI, PowerHAL hint manager, `ro.launcher.blur.appLaunch=0`, triple buffering (`max_frame_buffer_acquired_buffers=3`), 4 GB RAM DHA/LMKD/ZRAM and eMMC 5.1 I/O settings implemented.

---

## 6. Legal Notice & License Compliance

- **Disclaimer:** This software is provided "as is" (AS-IS). Unlocking the bootloader will permanently set the Samsung Knox counter to `0x1` and affect warranty/Samsung Pass/Secure Folder functionality. The user is responsible for any data loss or device malfunctions that may occur.
- **Acknowledgements & Sources:**
  - Base XGSI image: **MysticGSI** (Galaxy F07 `E075FXXS7DZK3` One UI 9.0 / Android 17).
  - Linux Kernel `6.6.163` + SukiSU Nova: Licensed under **GPLv2**.
  - Android Open Source Project (AOSP) components: are licensed under the **Apache License 2.0**.
  - Samsung One UI applications, libraries, and MediaTek vendor binaries are the property of their respective owners (Samsung Electronics Co., Ltd. / MediaTek Inc.).

---

## 7. One-Piece All-in-One OrangeFox ROM ZIP (`OneUI9_0_A055F_AllInOne_V1.zip`)

For those who don't want to flash the kernel, vendor, ODM, and system individually, this package combines all the components into a single ZIP file:
- **File:** `OneUI9_0_A055F_AllInOne_V1.zip` (3.71 GB — standard 32-bit ZIP, can be flashed from anywhere including FAT32 SD cards!)
- **SHA-256:** `01b7fa0b1eb8a18c3cca9a19c0809116d79ab1835fd6a51cded8fdf1b91f3281`
- **Contents:** `boot.img` (Kernel 6.6.163 SukiSU Nova) + `vendor_boot.img` + `vendor_dlkm.img` + `system_dlkm.img` + `odm.img` + `odm_dlkm.img` + `vendor.img` (Patched v6) + `system.img.xz (2 parts)` (One UI 9.0) + `lptools_static` (automatic `super` resizing and SHA-256 read validation for each partition).
- **Installation (OrangeFox Recovery):**
  1. Select and flash the `OneUI9_0_A055F_AllInOne_V1.zip` file using OrangeFox (takes 2-4 minutes).
  2. Once the process is complete, go to **Wipe → Format Data → type `yes`** and confirm.
  3. **Reboot System** — The first boot may take 2–4 minutes.
KRİTİK CİHAZ UYARISI / STRICT DEVICE WARNING Bu paket YALNIZCA Samsung Galaxy A05 (SM-A055F/DS, kod adı a05m, MediaTek MT6768 Helio G85, 4 GB RAM, 720×1600 60 Hz LCD) içindir. SM-A055M, SM-A057F (A05s / Snapdragon), SM-A055G veya başka herhangi bir cihaza KESİNLİKLE yüklemeyin — hard-brick / modem bozulması riski vardır.
________________________________________
1. Genel Bakış / Build Bilgileri
•	Baz Sistem (XGSI): Galaxy F07 (SM-E075F, E075FXXS7DZK3) One UI 9.0 / Android 17 (SDK 37) MysticGSI
•	Hedef Cihaz & Taban: Samsung Galaxy A05 (SM-A055F/DS, a05m, stok taban A055FXXSHDZF1, Vendor API 34)
•	Zorunlu Kernel: 6.6.163-android15-8-ge73a22da718a-4k (A05m-AOSP-6.6.163-SukiSU-Nova-Fixed-OrangeFox.zip)
•	Güvenlik: SELinux Enforcing (tüm sistem ve yamalı vendor bağlamları doğrulandı, secilc EXIT=0, UNLABELED_COUNT=0, e2fsck -fn EXIT=0)
•	Bölge / CSC: Dinamik (ro.boot.sales_code üzerinden 36+ küresel CSC bölgesi otomatik tanınır; sabit TUR gömülü değildir)
________________________________________
2. Özellik Durum Tablosu (Dürüst Test Raporu)
✅ Çalışan Özellikler (Cihazda Doğrulandı)
Özellik	Durum	Notlar
Boot & SELinux Enforcing	Çalışıyor	Temiz açılış, e2fsck -fn EXIT=0, fsck.erofs PASS
Çift SIM (Dual SIM) & 4G LTE	Çalışıyor	SIM1 + SIM2 algılama ve mobil veri aktif
Sesli Aramalar (Ahize + Hoparlör + Mikrofon)	Çalışıyor	libaudiopolicymanagerdefault.so ses politikası yaması ile iki yönlü net ses
Çift SIM SMS (Gönderme & Alma)	Çalışıyor	libsec-ril.so gerçek operatör SMSC yaması (Turkcell & Türk Telekom doğrulandı)
Arka & Ön Kamera (WingCam-N28)	Çalışıyor	Yerel A05 MediaTek kamera kütüphaneleri & SELinux izinleri
Wi-Fi & Şarj / Batarya	Çalışıyor	Stabil bağlantı ve şarj bildirimi
Medya Sesi & Kısa UI/Klavye/Kilit Sesleri	Çalışıyor	ro.audio.flinger_standbytime_ms=5000 ile SmartPA kesilmesi düzeltildi
Anlık Güç Tuşu Ekran Açma/Kapama	Çalışıyor	libcomposer_ext.so 2,11 sn HIDL bekleme hatası yamalandı (~190 ms)
Samsung Bixby (Yan Tuş / Uygulama)	Çalışıyor	S23 One UI 9 Bixby + dinamik post-boot CSC; Yan tuş → Basılı tut → Bixby ile açılır
Fotoğraf Düzenleyici (PhotoEditor_Lite)	Çalışıyor	Çökmesiz MediaTek One UI 9 düzenleyici + Nesne/Gölge/Yansıma Silici
Game Booster & EasterEgg	Çalışıyor	Tam çalışır durumda
❌ Çalışmayanlar / Donanım ve Vendor Kısıtları (Bilinen Limitler)
•	Samsung DeX (Kablolu & Kablosuz): A05 USB-C portu USB 2.0 (DP Alt Mode yok) ve A05 /vendor içinde MediaTek WFD/Miracast HAL (libwfd*) bulunmuyor.
•	Always On Display (AOD): A05 IPS/PLS LCD ekranlıdır (OLED değildir); batarya tüketimi ve arka ışık takılması riski nedeniyle kapalıdır.
•	Edge Panel: F07 HoneySpace üzerinde EdgeSettingMainActivity çöktüğü için devre dışıdır.
•	"Hi Bixby" Ekran Kapalı Sesli Uyandırma & Bixby Türkçe Ses: A05 MT6768 DSP çipinde Samsung Barge-In firmware yoktur (VoiceWakeup status = -1); ayrıca Samsung sunucuları Bixby Türkçe sesini desteklemez. (Not: One UI 7/8/9'da Samsung, Varsayılan Dijital Asistan olarak Google Gemini'yi kullanır; Bixby Ayarlar → Gelişmiş özellikler → Yan tuş üzerinden atanır.)
•	S23 Üretken Yapay Zeka Fotoğraf Düzenleyici (PhotoEditor_AIFull): Qualcomm Snapdragon/SNPE ve 241 MB S23 /vendor/etc/saiv dosyaları gerektirdiği için MT6768 + 385 MB /vendor üzerinde çalışmaz; yerine çökmesiz PhotoEditor_Lite kullanılır.
⚠️ Test Edilmeyenler / Son Optimizasyon Notu
•	Bluetooth ses/arama, GPS konum kilidi, VoLTE/VoWiFi, FM Radyo, HotSpot: Kapsamlı saha testi yapılmamıştır.
•	V3-Opt-6 son 7 akıcılık ayarı (stok A05'te canlı doğrulanan üçlü tamponlama, 60 Hz SF, GL ön-başlatma, 4 GB DHA ve vm.stat_interval=10): e2fsck -fn EXIT=0 ile doğrulandı ancak son bir DSU boot'unda ayrıca test edilmedi (tamamı stok A05 değerleriyle birebir eşleşir).
________________________________________
3. Paket İçeriği & SHA-256 Doğrulama Özetleri
Kurulumdan önce mutlaka SHA-256 değerlerini doğrulayın:
Dosya	Açıklama	SHA-256
OneUI9_A05_V1V2V3.img	Yamalı One UI 9.0 Sistem İmajı (EXT4, 7.8 GB)	59fcdb6bdd1f23bead5156a5e9ed609fa9e3dcfd76628330e33b08cacb2e6fcc
A055F_OneUI9_Install_Vendor_Patched.zip	OrangeFox Yamalı Vendor v6 ZIP (EROFS + SEPolicy + RIL SMSC)	e6616a7179dd69f2abff0a1e90c1d2bc1c2cd230caa629abdd37282b994ac598
A055F_OneUI9_Restore_Vendor_Orig.zip	Tek Tık Stok Vendor Geri Dönüş ZIP	ec322febc3dd12b7429ccb666a94e462d45aab7e4e93fdb50990b3eec4f036d5
A05m-AOSP-6.6.163-SukiSU-Nova-Fixed-OrangeFox.zip	Zorunlu 6.6.163 Kernel ZIP	42ef2e2b17917380e82b27df374e4563d6ef996d66572eb26f6c39c3a8cac48a
odm.img	Stok A055FXXSHDZF1 ODM bölümü (749 KB, farklı stok tabanlar için)	84a710f66933146715de3c93f88600bc5986072fb000ce456566ddf1d961e077
odm_dlkm.img	Stok A055FXXSHDZF1 ODM_DLKM bölümü (348 KB, farklı stok tabanlar için)	b0f7699482ca30d695c55c9ce7b043944da0c0a99c46873d5b8e5fffad9b983d
________________________________________
4. Kurulum Rehberi
Gereksinimler
1.	Kilidi açılmış Bootloader (OEM Unlocking açık, Knox 0x1 kalıcı olarak tetiklenir).
2.	OrangeFox Recovery kurulu olmalı.
3.	Cihazda stok A055FXXSHDZF1 tabanı bulunmalı (farklı bir stok One UI sürümündeyseniz paketteki odm.img ve odm_dlkm.img bölümlerini fastbootd üzerinden eşleştirin).
4.	Önemli: Tüm verilerinizin ve stok vendor yedeğinizin SD kart/PC üzerinde olduğundan emin olun.
Yöntem A — DSU Sideloader ile Güvenli Kurulum (Önerilen)
1.	OrangeFox Recovery'ye girin.
2.	A05m-AOSP-6.6.163-SukiSU-Nova-Fixed-OrangeFox.zip dosyasını flaşlayın.
3.	A055F_OneUI9_Install_Vendor_Patched.zip dosyasını flaşlayın (otomatik SHA-256 okuma doğrulaması yapacaktır).
4.	Stok sisteme normal şekilde açılın, DSU Sideloader uygulamasını açın.
5.	Sistem imajı olarak OneUI9_A05_V1V2V3.img dosyasını seçin (Userdata boyutunu en az 8–16 GB önerilir) ve kurulumu başlatın.
6.	Bildirim çubuğundan "Restart" diyerek One UI 9.0'a geçin.
Yöntem B — Kalıcı super Kurulumu (İleri Düzey Kullanıcılar İçin)
•	Galaxy A05 super bölümü 9,126,805,504 bayt (~8.50 GB) boyutundadır. OneUI9_A05_V1V2V3.img dosyasının super içine sığması için kalıcı kurulumdan önce e2fsck -f + resize2fs -M ile ~7.2 GB'a küçültülmesi ve fastbootd üzerinde stok product / system_ext bölümleri silinerek (delete-logical-partition) system, vendor, odm, odm_dlkm bölümlerinin yazılması gerekir. Ardından Format Data yapılmalıdır.
Tek Tıkla Stok Vendor'a Geri Dönüş (Rollback)
1.	OrangeFox Recovery'ye girin.
2.	A055F_OneUI9_Restore_Vendor_Orig.zip dosyasını flaşlayın.
3.	Yeniden başlatın — orijinal stok vendor bölümü birebir geri yüklenir.
________________________________________
5. Değişiklik Günlüğü (V1 / V2 / V3 Özeti)
•	V1 (Temel Boot & Donanım): A05 leds_mtk arka ışık tazeleme (a05_fixes.rc), 60 Hz LCD & HDR-off SurfaceFlinger uyumu, SELinux Enforcing altında temel sistem/vendor uyumluluğu.
•	V2 (Telefon, Ses, SMS & Kamera): 
o	V2-Fix-17: /system/lib64/libaudiopolicymanagerdefault.so (0xcd908) yaması — aramalarda karşıdan ses gelmeme (MTK mVoiceVolumeIndex=0 mute) hatası tamamen çözüldü.
o	V2-Fix-18/19 (Vendor v4/v5/v6): /vendor/lib64/libsec-ril.so (0x26d83c + 0x35ec54..0x35ec70) yaması — Samsung stok NULL/x3 hatası düzeltilerek Çift SIM gerçek operatör SMSC okuması ve SMS gönderimi düzeltildi.
o	Kamera (WingCam-N28) & SELinux kuralları düzeltildi.
•	V3 (Bixby, Ekran Uyanma, Ses Kalitesi & Optimizasyon): 
o	V3-Fix-14g/14h/17/22: S23 One UI 9 Bixby + BixbyWakeup eklendi; ro.csc.sales_code ve 36+ bölge için ro.csc.countryiso_code yalnızca sys.boot_completed=1 sonrasında yerel init ile ayarlanarak RILD PWR_PHONE_RESET engellendi; vendor_sepolicy.cil içine vendor_csc_prop okuma izni eklendi (Vendor v6).
o	V3-Fix-16/18-REVERT: Çökmesiz MediaTek One UI 9 PhotoEditor_Lite + Nesne/Gölge/Yansıma Silici korundu.
o	V3-Fix-20: /system/system_ext/lib64/libcomposer_ext.so (0x18ac8) yaması — her ekran açma/kapamada SurfaceFlinger'ı 2,11 sn kilitleyen HIDL döngüsü kaldırıldı (~2,35 sn → ~190 ms).
o	V3-Fix-21: ro.audio.flinger_standbytime_ms=5000 ile klavye/kilit gibi kısa UI seslerindeki MTK SmartPA kesilmesi giderildi.
o	V3-Opt-2/4/5/6: Geçici log servisi (mystic.rc) kaldırıldı; güvenli debloat (FBInstaller_NS, FBServices, MAPSAgent, ChromeCustomizations, Google Duo); stok A05 onaylı Vulkan HWUI, PowerHAL hint manager, ro.launcher.blur.appLaunch=0, üçlü tamponlama (max_frame_buffer_acquired_buffers=3), 4 GB RAM DHA/LMKD/ZRAM ve eMMC 5.1 I/O ayarları uygulandı.
________________________________________
6. Yasal Uyarı & Lisans Uyumluluğu
•	Sorumluluk Reddi: Bu yazılım "olduğu gibi" (AS-IS) sunulur. Bootloader kilidini açmak Samsung Knox sayacını kalıcı olarak 0x1 yapar ve garanti/Samsung Pass/Secure Folder işlevlerini etkiler. Oluşabilecek veri kaybı veya cihaz arızalarından kullanıcı sorumludur.
•	Teşekkür & Kaynaklar: 
o	Temel XGSI imajı: MysticGSI (Galaxy F07 E075FXXS7DZK3 One UI 9.0 / Android 17).
o	Linux Kernel 6.6.163 + SukiSU Nova: GPLv2 lisansına tabidir.
o	Android Open Source Project (AOSP) bileşenleri: Apache License 2.0 lisansına tabidir.
o	Samsung One UI uygulamaları, kütüphaneleri ve MediaTek vendor ikili dosyaları ilgili hak sahiplerinin (Samsung Electronics Co., Ltd. / MediaTek Inc.) mülkiyetindedir.
________________________________________
7. Tek Parça Hepsi-Bir-Arada OrangeFox ROM ZIP (OneUI9_0_A055F_AllInOne_V1.zip)
Tek tek kernel, vendor, odm ve sistem flaşlamak istemeyenler için tüm parçaları tek ZIP içinde toplayan paket:
•	Dosya: OneUI9_0_A055F_AllInOne_V1.zip (3.71 GB — standart 32-bit ZIP, FAT32 SD kartlar dahil her yerden flaşlanabilir!)
•	SHA-256: 01b7fa0b1eb8a18c3cca9a19c0809116d79ab1835fd6a51cded8fdf1b91f3281
•	İçerik: boot.img (Kernel 6.6.163 SukiSU Nova) + vendor_boot.img + vendor_dlkm.img + system_dlkm.img + odm.img + odm_dlkm.img + vendor.img (Yamalı v6) + system.img.xz (2 parça) (One UI 9.0) + lptools_static (otomatik super yeniden boyutlandırma ve her bölüm için SHA-256 okuma doğrulaması).
•	Kurulum (OrangeFox Recovery): 
1.	OneUI9_0_A055F_AllInOne_V1.zip dosyasını OrangeFox ile seçip flaşlayın (2–4 dk sürer).
2.	İşlem bitince Wipe → Format Data → yes yazıp onaylayın.
3.	Reboot System — ilk açılış 2–4 dakika sürebilir.

