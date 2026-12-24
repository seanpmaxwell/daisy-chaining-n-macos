# Fix using BetterDisplay

The idea is to export the monitor's EDID, make a copy without 120 Hz, and have BetterDisplay give that copy to macOS. The monitor itself isn't changed. The names below are from BetterDisplay 5.4.2.

> [!WARNING]
> Never use **Write EDID to Device**. That writes to the monitor's own memory, and a bad write can permanently damage it. Nothing in the steps below writes to the monitor.

<p align="center">· · ·</p>

## Before you start

- You need **BetterDisplay Pro** (or its trial) to apply an EDID. Exporting is free.
- Keep the **MacBook's lid open**, so you still have a screen if something goes wrong.
- Connect **only** the high refresh rate monitor.
- You lose 120 Hz on that monitor from this Mac. With two monitors I couldn't use it anyway. Other computers aren't affected.

<p align="center">· · ·</p>

## 1. Export the EDID

1. Open **BetterDisplay > Settings > Displays >** *your monitor* **> Display EDID**.
2. Click **Retrieve EDID…**, choose **OS managed (recommended)**, then click **Retrieve EDID Data**.
3. Click **Export EDID Data…** and keep this file as your backup. The example below assumes it's on your Desktop as `exported.bin`.

This file and the 60 Hz copy both contain your monitor's serial numbers. Keep them out of any public repo. To share one, [make a redacted copy](assets/README.md).

<p align="center">· · ·</p>

## 2. Make the 60 Hz copy

**Dell U4025QW:** use the script in this repo. It needs Python 3 and nothing else. Run it from the top folder of the repo:

```bash
python3 assets/scripts/cap_u4025qw_edid.py ~/Desktop/exported.bin ~/Desktop/U4025QW_60Hz_EDID.bin
```

It removes 120 Hz from all three places this monitor lists it, and stops if the file isn't what it expects or the new file already exists. See [what-changed.diff](assets/edid/what-changed.diff).

**Any other monitor:** the script will refuse. Use [edid-refresh-cap](https://github.com/rennerdo30/edid-refresh-cap) or an EDID editor. Check its options first: by default it caps at 120 Hz and drops the last block of the file, which would have been wrong for my monitor.

Either way, check the result with [`edid-decode`](https://git.linuxtv.org/v4l-utils.git). Homebrew had no `edid-decode` formula when I wrote this, so you may need to build it from source.

```bash
edid-decode ~/Desktop/U4025QW_60Hz_EDID.bin
```

There should be no checksum errors and no 120 Hz modes. Some conformity warnings are normal, and my monitor's original file has them too. The capped file also warns that some old 75 Hz modes are above the new 60 Hz limit, which is expected.

<p align="center">· · ·</p>

## 3. Apply it

1. In **Display EDID**, click **Load Custom EDID…**, then **Load EDID Data…**, and choose the 60 Hz file.
2. Click **Apply Custom EDID Now** and confirm. The screen may flicker.
3. Open **System Settings > Displays** and check that "120 Hertz" is gone. If it isn't, stop here.
4. Connect the second monitor. It should come on, even though it was connected second.

<p align="center">· · ·</p>

## 4. Make it stick

![The automatic switch in BetterDisplay](assets/images/betterdisplay-auto-apply-switch.png)

1. Turn on **Automatically apply custom EDID upon detection of this display**. It's off in this screenshot.
2. Set BetterDisplay to open at login, and leave it running. By default, quitting it restores the original EDID.
3. Go back to one cable, then unplug and reconnect at least five times.
4. Restart twice, including once with the lid closed.

<p align="center">· · ·</p>

## Other user accounts on the same Mac

BetterDisplay keeps separate settings for each user:

1. **Settings > Application > Advanced Settings & Privacy… > Manage App Settings > Export…**, and save to `/Users/Shared`.
2. In each other account, use **Export…** first if you want to keep its current settings. Then **Import…** the file from `/Users/Shared` and restart BetterDisplay. This replaces the existing settings.
3. Check that Pro is active in each account, and that the automatic switch and open at login are on.

Don't publish that export. It can contain your monitor's serial number.

<p align="center">· · ·</p>

## If something goes wrong

| Problem | What to do |
|---|---|
| Bad or missing picture | Unplug the monitor and reconnect it. If the automatic switch is on, the bad file may be applied again, so use the next row |
| BetterDisplay keeps applying a bad file | Hold **Shift** while opening it, then turn the automatic switch off |
| You want to undo it | Turn the automatic switch off, then click **Reset Factory EDID (Unapply)** |
| 120 Hz is back | Check that BetterDisplay is running, then click **Apply Custom EDID Now** |
| 120 Hz is gone, but the second monitor is black | Turn the big monitor off and on with its button |
| Second monitor is black at the login screen | Log in. BetterDisplay isn't running before that |

After a monitor firmware update, export the EDID again and make a new copy.

<p align="center">· · ·</p>

## Without BetterDisplay

- **Power button:** turn the big monitor off, connect the Mac, wait for the second monitor, then turn it back on.
- **HDMI:** connecting the second monitor to the Mac's own HDMI port worked for me, but needs a second cable.

Next: [Claude's mistakes](05-claude-mistakes.md)
