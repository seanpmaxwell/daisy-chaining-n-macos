# Assets

| Path | What it is |
|---|---|
| `images/refresh-rate-comparison.png` | The deciding evidence: 120 Hz is only offered when the 24" isn't working (50 Hz is selected in both halves) |
| `images/no-dp-signal.png` | What the 24" showed while failing |
| `images/thunderbolt-system-information.png` | The U4025QW's link while the 24" was black, with the unique ID removed |
| `images/missed-clue-120hz.png` | The early photo that already showed 120 Hz |
| `images/betterdisplay-auto-apply-switch.png` | The switch that keeps the fix in place |
| `scripts/cap_u4025qw_edid.py` | Makes a 60 Hz copy of a U4025QW EDID, or a copy with serial numbers removed |
| `edid/U4025QW_original_redacted.bin` | EDID as exported, serial numbers removed |
| `edid/U4025QW_60Hz_redacted.bin` | The same with 120 Hz removed |
| `edid/*_decoded.txt` | Both files in readable form, from `edid-decode` |
| `edid/what-changed.diff` | The differences between the two decoded files, without the raw hex |

**The `.bin` files are examples to read, not to apply.** Their serial numbers have been removed, so macOS could treat your monitor as a different one. Export your own and run the script on it.

To share your own EDID, remove its serial numbers first. Run this from the top folder of the repo:

```bash
python3 assets/scripts/cap_u4025qw_edid.py --redact ~/Desktop/exported.bin ~/Desktop/safe_to_share.bin
```

The redacted copy still shows the model and year of manufacture.
