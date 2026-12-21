import hashlib
import os
import subprocess
import time
import zipfile

W = "/data/data/com.termux/files/home/a05_oneui9_v2_work"
IMGS = f"{W}/extracted/images"
STAGE = f"{W}/unica_stage"
UNICA_ZIP = "/storage/FF3D-FE40/ROM/UN1CA_3.2.1-09efb7a_20261215_a05m-sign.zip"
OUT_ZIP = "/storage/FF3D-FE40/ROM/OneUI9_0_A055F_V3_UN1CA.zip"

os.makedirs(f"{STAGE}/META-INF/com/google/android", exist_ok=True)
os.makedirs(f"{STAGE}/META-INF/com/android", exist_ok=True)

ZERO_BLK = b"\x00" * 4096

def convert_and_verify(name, quality=5):
    raw_path = f"{IMGS}/{name}.img"
    sz = os.path.getsize(raw_path)
    assert sz % 4096 == 0, f"{name}.img not 4K aligned!"
    total_blks = sz // 4096
    print(f"[{name}] Starting raw -> transfer.list + new.dat.br ({total_blks} blocks, {sz/1048576:.1f} MB)...", flush=True)
    t0 = time.time()

    br_path = f"{STAGE}/{name}.new.dat.br"
    tl_path = f"{STAGE}/{name}.transfer.list"
    pd_path = f"{STAGE}/{name}.patch.dat"
    open(pd_path, "wb").close()

    # Pass 1: stream non-zero blocks to brotli, record new_ranges & zero_ranges, hash raw
    proc = subprocess.Popen(["brotli", f"-q", str(quality), "-f", "-o", br_path], stdin=subprocess.PIPE)
    raw_sha = hashlib.sha256()
    zero_ranges = []
    new_ranges = []
    cur_type = None # 'z' or 'n'
    cur_start = 0

    def flush_range(rtype, start, end):
        if start >= end: return
        if rtype == 'z':
            zero_ranges.append((start, end))
        else:
            # Chunk new ranges into <= 512 blocks (2MB) per command
            s = start
            while s < end:
                e = min(s + 512, end)
                new_ranges.append((s, e))
                s = e

    with open(raw_path, "rb") as f:
        for bi in range(total_blks):
            blk = f.read(4096)
            raw_sha.update(blk)
            is_zero = (blk == ZERO_BLK)
            bt = 'z' if is_zero else 'n'
            if not is_zero:
                proc.stdin.write(blk)
            if bt != cur_type:
                if cur_type is not None:
                    flush_range(cur_type, cur_start, bi)
                cur_type = bt
                cur_start = bi
        if cur_type is not None:
            flush_range(cur_type, cur_start, total_blks)

    proc.stdin.close()
    rc = proc.wait()
    assert rc == 0, f"brotli failed on {name}: rc={rc}"

    new_blks = sum(e - s for s, e in new_ranges)
    zero_blks = sum(e - s for s, e in zero_ranges)
    assert new_blks + zero_blks == total_blks

    # Write Android OTA v4 transfer.list
    # Line 1: version (4)
    # Line 2: total blocks written by new + zero
    # Line 3: max stash entries (0)
    # Line 4: max stash blocks (0)
    with open(tl_path, "w") as tl:
        tl.write("4\n")
        tl.write(f"{total_blks}\n")
        tl.write("0\n")
        tl.write("0\n")
        # Group zero ranges up to 64 pairs per line
        for i in range(0, len(zero_ranges), 64):
            chunk = zero_ranges[i:i+64]
            nums = []
            for s, e in chunk:
                nums.append(str(s)); nums.append(str(e))
            tl.write(f"zero {len(nums)},{','.join(nums)}\n")
        for s, e in new_ranges:
            tl.write(f"new 2,{s},{e}\n")

    br_sz = os.path.getsize(br_path)
    print(f"[{name}] Compressed in {time.time()-t0:.1f}s: raw={sz/1048576:.1f}MB -> br={br_sz/1048576:.1f}MB (new={new_blks}, zero={zero_blks})", flush=True)

    # Pass 2: ROUND-TRIP VERIFICATION! Replay transfer.list + brotli -dc -> verify SHA-256 == raw_sha!
    print(f"[{name}] Round-trip verifying {name}.new.dat.br + {name}.transfer.list...", flush=True)
    # Verify exact block order matches raw_sha
    # Build block map of zero vs new ranges (our ranges are strictly monotonically sorted!)
    vproc = subprocess.Popen(["brotli", "-dc", br_path], stdout=subprocess.PIPE)
    ver_sha = hashlib.sha256()
    # Merge sorted zero_ranges and new_ranges
    all_ops = [(s, e, 'z') for s, e in zero_ranges] + [(s, e, 'n') for s, e in new_ranges]
    all_ops.sort(key=lambda x: x[0])
    pos = 0
    for s, e, kind in all_ops:
        assert s == pos, f"Gap/overlap at {pos} != {s}"
        cnt = e - s
        if kind == 'z':
            for _ in range(cnt):
                ver_sha.update(ZERO_BLK)
        else:
            rem = cnt * 4096
            while rem > 0:
                chunk = vproc.stdout.read(min(rem, 4 * 1024 * 1024))
                assert chunk, f"Unexpected EOF verifying {name}"
                ver_sha.update(chunk)
                rem -= len(chunk)
        pos = e
    assert pos == total_blks
    extra = vproc.stdout.read(1)
    assert extra == b"", f"Extra trailing bytes in {name}.new.dat.br!"
    vproc.stdout.close()
    assert vproc.wait() == 0
    assert ver_sha.hexdigest() == raw_sha.hexdigest(), f"SHA MISMATCH on {name}!"
    print(f"[{name}] ROUND-TRIP SHA-256 VERIFIED 100% MATCH: {ver_sha.hexdigest()}", flush=True)
    return sz, ver_sha.hexdigest()

parts = ["odm", "odm_dlkm", "system_dlkm", "vendor_dlkm", "vendor", "system"]
sizes = {}
for p in parts:
    # Use -q 4 for huge system.img (2x faster, ~3.8 GB), -q 5 for smaller partitions
    q = 4 if p == "system" else 5
    sz, _ = convert_and_verify(p, quality=q)
    sizes[p] = sz

# Extract UN1CA update-binary, unsparse_super_empty.img, otacert
with zipfile.ZipFile(UNICA_ZIP, "r") as uz:
    for entry in ["META-INF/com/google/android/update-binary", "unsparse_super_empty.img", "META-INF/com/android/otacert"]:
        outp = f"{STAGE}/{entry}"
        with open(outp, "wb") as f:
            f.write(uz.read(entry))

# Write dynamic_partitions_op_list (exact 6 partitions for One UI 9.0 V2)
dpol = f"""# Remove all existing dynamic partitions and groups before applying full OTA
remove_all_groups
# Add group main with maximum size 9122611200
add_group main 9122611200
# Add partition system to group main
add system main
# Add partition vendor to group main
add vendor main
# Add partition odm to group main
add odm main
# Add partition vendor_dlkm to group main
add vendor_dlkm main
# Add partition odm_dlkm to group main
add odm_dlkm main
# Add partition system_dlkm to group main
add system_dlkm main
# Grow partition system from 0 to {sizes['system']}
resize system {sizes['system']}
# Grow partition vendor from 0 to {sizes['vendor']}
resize vendor {sizes['vendor']}
# Grow partition odm from 0 to {sizes['odm']}
resize odm {sizes['odm']}
# Grow partition vendor_dlkm from 0 to {sizes['vendor_dlkm']}
resize vendor_dlkm {sizes['vendor_dlkm']}
# Grow partition odm_dlkm from 0 to {sizes['odm_dlkm']}
resize odm_dlkm {sizes['odm_dlkm']}
# Grow partition system_dlkm from 0 to {sizes['system_dlkm']}
resize system_dlkm {sizes['system_dlkm']}
"""
open(f"{STAGE}/dynamic_partitions_op_list", "w").write(dpol)

# Write UN1CA-style Edify updater-script
us = """getprop("ro.boot.em.model") == "SM-A055F" || getprop("ro.product.device") == "a05m" || getprop("ro.product.vendor.device") == "a05m" || abort("E3004: This package is ONLY for SM-A055F (a05m); this is a \\"" + getprop("ro.product.device") + "\\".");
ui_print(" ");
ui_print("****************************************");
ui_print("One UI 9.0 V2 for Galaxy A05 (SM-A055F)");
ui_print("Android 17 (SDK 37) + Kernel 6.6.163");
ui_print("UN1CA OTA Block-Image Format (.new.dat.br)");
ui_print("****************************************");
ui_print("Includes: SIM/IMS, BT VaultKeeper, Lockscreen,");
ui_print("Face Unlock HAL, Themes, Alarm, 3.5mm Jack,");
ui_print("Notch RRO, Edge Panel, Real AOD, Galaxy AI");
ui_print("****************************************");

# Update dynamic partition metadata
assert(update_dynamic_partitions(package_extract_file("dynamic_partitions_op_list"), package_extract_file("unsparse_super_empty.img")));

# Patch dynamic partitions
ui_print("Patching system image unconditionally...");
show_progress(0.450000, 0);
block_image_update(map_partition("system"), package_extract_file("system.transfer.list"), "system.new.dat.br", "system.patch.dat") ||
  abort("E1001: Failed to update system image.");

ui_print("Patching vendor image unconditionally...");
show_progress(0.150000, 0);
block_image_update(map_partition("vendor"), package_extract_file("vendor.transfer.list"), "vendor.new.dat.br", "vendor.patch.dat") ||
  abort("E2001: Failed to update vendor image.");

ui_print("Patching odm image unconditionally...");
show_progress(0.050000, 0);
block_image_update(map_partition("odm"), package_extract_file("odm.transfer.list"), "odm.new.dat.br", "odm.patch.dat") ||
  abort("E2001: Failed to update odm image.");

ui_print("Patching vendor_dlkm image unconditionally...");
show_progress(0.050000, 0);
block_image_update(map_partition("vendor_dlkm"), package_extract_file("vendor_dlkm.transfer.list"), "vendor_dlkm.new.dat.br", "vendor_dlkm.patch.dat") ||
  abort("E2001: Failed to update vendor_dlkm image.");

ui_print("Patching odm_dlkm image unconditionally...");
show_progress(0.050000, 0);
block_image_update(map_partition("odm_dlkm"), package_extract_file("odm_dlkm.transfer.list"), "odm_dlkm.new.dat.br", "odm_dlkm.patch.dat") ||
  abort("E2001: Failed to update odm_dlkm image.");

ui_print("Patching system_dlkm image unconditionally...");
show_progress(0.050000, 0);
block_image_update(map_partition("system_dlkm"), package_extract_file("system_dlkm.transfer.list"), "system_dlkm.new.dat.br", "system_dlkm.patch.dat") ||
  abort("E2001: Failed to update system_dlkm image.");

# Flash Kernel 6.6.163 stack
ui_print("Installing vendor_boot image...");
package_extract_file("vendor_boot.img", "/dev/block/by-name/vendor_boot");
ui_print("Installing boot image (Kernel 6.6.163 SukiSU Nova)...");
package_extract_file("boot.img", "/dev/block/by-name/boot");
show_progress(0.100000, 10);
set_progress(1.000000);
ui_print("****************************************");
ui_print("DONE! Remember to Format Data (yes) before reboot!");
ui_print("****************************************");
ui_print(" ");
"""
open(f"{STAGE}/META-INF/com/google/android/updater-script", "w").write(us)

open(f"{STAGE}/build_info.txt", "w").write(
    "device=a05m\nversion=OneUI9.0-A055F-V2\ntimestamp=1797754800\nsecurity_patch_version=2026-11-05\nincremental=0\n"
)
open(f"{STAGE}/META-INF/com/android/metadata", "w").write(
    "ota-required-cache=0\nota-type=BLOCK\npost-build=samsung/a07fxx/a07:17/CP2A.260605.016/E075FXXS7DZK3:user/release-keys\npost-build-incremental=OneUI9.0-A055F-V2\npost-sdk-level=37\npost-security-patch-level=2026-11-05\npost-timestamp=1797754800\npre-device=a05m\n"
)

# Pack final UN1CA-style OTA ZIP directly to SD card /storage/FF3D-FE40/ROM/
print(f"[ZIP] Packing {OUT_ZIP}...", flush=True)
t0 = time.time()
with zipfile.ZipFile(OUT_ZIP, "w", allowZip64=True) as zf:
    # Stored entries first (critical for block_image_update streaming!)
    zf.write(f"{STAGE}/META-INF/com/android/metadata", "META-INF/com/android/metadata", compress_type=zipfile.ZIP_STORED)
    for p in ["odm", "odm_dlkm", "system", "system_dlkm", "vendor", "vendor_dlkm"]:
        zf.write(f"{STAGE}/{p}.new.dat.br", f"{p}.new.dat.br", compress_type=zipfile.ZIP_STORED)
        zf.write(f"{STAGE}/{p}.patch.dat", f"{p}.patch.dat", compress_type=zipfile.ZIP_STORED)
    # Deflated entries
    zf.write(f"{STAGE}/META-INF/com/google/android/update-binary", "META-INF/com/google/android/update-binary", compress_type=zipfile.ZIP_DEFLATED)
    zf.write(f"{STAGE}/META-INF/com/google/android/updater-script", "META-INF/com/google/android/updater-script", compress_type=zipfile.ZIP_DEFLATED)
    zf.write(f"{STAGE}/META-INF/com/android/otacert", "META-INF/com/android/otacert", compress_type=zipfile.ZIP_DEFLATED)
    zf.write(f"{STAGE}/build_info.txt", "build_info.txt", compress_type=zipfile.ZIP_DEFLATED)
    zf.write(f"{STAGE}/dynamic_partitions_op_list", "dynamic_partitions_op_list", compress_type=zipfile.ZIP_DEFLATED)
    zf.write(f"{STAGE}/unsparse_super_empty.img", "unsparse_super_empty.img", compress_type=zipfile.ZIP_DEFLATED)
    for p in ["odm", "odm_dlkm", "system", "system_dlkm", "vendor", "vendor_dlkm"]:
        zf.write(f"{STAGE}/{p}.transfer.list", f"{p}.transfer.list", compress_type=zipfile.ZIP_DEFLATED)
    zf.write(f"{IMGS}/boot.img", "boot.img", compress_type=zipfile.ZIP_DEFLATED)
    zf.write(f"{IMGS}/vendor_boot.img", "vendor_boot.img", compress_type=zipfile.ZIP_DEFLATED)

zsz = os.path.getsize(OUT_ZIP)
print(f"[ZIP] Packed {OUT_ZIP} ({zsz} bytes, {zsz/1073741824:.2f} GiB) in {time.time()-t0:.1f}s", flush=True)

# Compute SHA-256 of final ZIP & write .sha256 sidecar (just like UN1CA!)
h = hashlib.sha256()
with open(OUT_ZIP, "rb") as f:
    for chunk in iter(lambda: f.read(4*1024*1024), b""):
        h.update(chunk)
zsha = h.hexdigest()
open(OUT_ZIP + ".sha256", "w").write(f"{zsha}  {os.path.basename(OUT_ZIP)}\n")
print(f"[SHA256] {zsha}  {OUT_ZIP}", flush=True)
