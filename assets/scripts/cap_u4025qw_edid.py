#!/usr/bin/env python3
"""Make a 60 Hz copy of a Dell U4025QW EDID so an Apple silicon Mac reserves less for it.

    python3 cap_u4025qw_edid.py exported.bin capped.bin     # cap at 60 Hz
    python3 cap_u4025qw_edid.py --redact exported.bin safe_to_share.bin

This only reads one file and writes a new one. It never talks to a monitor, and
it never overwrites an existing file. The capped copy keeps your real serial
numbers, so do not publish it.

It was written for one layout (Thunderbolt input, firmware M3T106) and stops
if the file looks different, rather than guessing. For other monitors, see
https://github.com/rennerdo30/edid-refresh-cap
"""
import argparse
import sys

BLOCK = 128


def need(ok, message):
    if not ok:
        sys.exit(f"Stopped, nothing written: {message}")


# Offsets of the four 18-byte descriptors in the base block.
DESCRIPTORS = (54, 72, 90, 108)


def fix_checksum(block):
    block[127] = -sum(block[:127]) % 256


def load(path):
    with open(path, "rb") as f:
        data = f.read()
    need(len(data) == 3 * BLOCK, f"expected 384 bytes, got {len(data)}")
    blocks = [bytearray(data[i:i + BLOCK]) for i in range(0, len(data), BLOCK)]
    need(blocks[0][:8] == b"\x00\xff\xff\xff\xff\xff\xff\x00", "not an EDID file")
    need(all(sum(b) % 256 == 0 for b in blocks), "a block checksum is wrong")
    need(blocks[0][8:12] == b"\x10\xac\x08\x43", "not the U4025QW model this was written for")
    return blocks


def cap(blocks):
    base, cta, did = blocks

    # 1. Base block, Display Range Limits: 48-120 Hz / 1500 MHz -> 48-60 Hz / 750 MHz
    at = next((o for o in DESCRIPTORS if base[o:o + 4] == b"\0\0\0\xfd"), None)
    need(at is not None and base[at + 6] == 120, "no 120 Hz range limit (already capped?)")
    base[at + 4] = 0          # no offsets added to the values below
    base[at + 5] = 48         # min vertical, Hz
    base[at + 6] = 60         # max vertical, Hz
    base[at + 7] = 30         # min horizontal, kHz
    base[at + 8] = 136        # max horizontal, kHz
    base[at + 9] = 750 // 10  # max pixel clock, in 10 MHz steps

    # 2. CTA-861 block: remove VIC 193 (5120x2160 at 120 Hz) from the video list
    need(cta[0] == 0x02 and cta[4] >> 5 == 2 and cta[5] == 193, "VIC 193 is not where expected")
    cta[:] = cta[:5] + cta[6:127] + b"\0\0"
    cta[2] -= 1               # detailed timings start one byte earlier
    cta[4] -= 1               # the video block is one byte shorter

    # 3. DisplayID block: remove the 5120x2160 at 120 Hz detailed timing
    need(did[0] == 0x70, "no DisplayID block")
    head = did.find(b"\x03\x01\x50")
    need(head > 0, "DisplayID timings are not laid out as expected")
    at = head + 3 + 2 * 20    # third of four 20-byte timings
    clock = int.from_bytes(did[at:at + 3], "little") + 1
    need(clock == 148500, "the third DisplayID timing is not the 1485 MHz, 120 Hz one")
    did[:] = did[:at] + did[at + 20:126] + bytes(20) + b"\0\0"
    did[head + 2] -= 20
    did[126] = -sum(did[1:126]) % 256


def redact(blocks):
    base = blocks[0]
    base[12:16] = bytes(4)    # numeric serial number
    base[16] = 0              # week of manufacture
    for o in DESCRIPTORS:
        if base[o:o + 4] == b"\0\0\0\xff":  # serial number text (Dell Service Tag)
            base[o + 5:o + 18] = b"REDACTED\n".ljust(13)


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("source")
    p.add_argument("target")
    p.add_argument("--redact", action="store_true",
                   help="only remove the serial numbers, for sharing; do not cap")
    a = p.parse_args()
    blocks = load(a.source)
    (redact if a.redact else cap)(blocks)
    for b in blocks:
        need(len(b) == BLOCK, "internal error, wrong block size")
        fix_checksum(b)
    try:
        with open(a.target, "xb") as f:  # "x" refuses to overwrite anything
            f.write(b"".join(blocks))
    except FileExistsError:
        need(False, f"{a.target} already exists; choose a new name")
    print(f"Wrote {a.target}")


if __name__ == "__main__":
    main()
