# Symptoms and setup

I wanted one Thunderbolt cable from my MacBook Pro to run two monitors:

```
MacBook Pro ──Thunderbolt──> Dell U4025QW (40") ──USB-C to DisplayPort──> Dell P2421D (24", portrait)
```

The 24" plugs into the U4025QW's Thunderbolt 4 downstream port (40 Gb/s, 15 W), which is the one meant for daisy-chaining a second display.

It worked until I unplugged the Mac. When I plugged it back in, the 40" returned and the 24" stayed black.

<p align="center">· · ·</p>

## Symptoms

- The 24" showed "No DP signal from your device", and macOS didn't list it at all.
- The 40" sometimes came back at 3200 × 1350 instead of my usual 3360 × 1418.
- Restarting the Mac could trigger it too, apparently at random.
- Turning the 40" off and on with its power button brought the 24" back.
- A Windows laptop on the same monitors reconnected without trouble.

![No DP signal message on the P2421D](assets/images/no-dp-signal.png)

<p align="center">· · ·</p>

## Hardware and software

**Computers**

| Device | Details |
|---|---|
| MacBook Pro | M4 Pro, macOS 27.3.1, usually lid closed in a vertical stand |
| Dell XPS 15 7590 | Windows 11, Thunderbolt 3. Used for comparison |
| Windows tower | Shares both monitors: DisplayPort to the 40", HDMI to the 24" |

**Monitors**

| Device | Details |
|---|---|
| Dell UltraSharp U4025QW | 40", 5120 × 2160, up to 120 Hz, Thunderbolt 4, firmware M3T106 |
| Dell P2421D | 24", 2560 × 1440, 60 Hz, DisplayPort and HDMI |
| Dell P2422HE | 24", 1920 × 1080, 60 Hz, USB-C. A spare, used for testing |

**Cables and adapters**

| Item | Used for |
|---|---|
| Dell Thunderbolt 4 active cable, 1.5 m (came with the U4025QW) | Mac to 40" |
| Anker Thunderbolt 5 cable | Mac to 40", before switching to Dell's |
| UGREEN USB-C to DisplayPort 1.4 cable, 2 m, one-way | 40" to 24", or Mac to 24" |
| USB-C to HDMI adapter | Testing the 24" over HDMI |
| Braided USB-C cable | Testing the P2422HE |
| Short flat USB-C extension leads, marked 40Gbps / 240W | Strain relief at the Mac |

**Software**

| App | Role |
|---|---|
| BetterDisplay Pro | The fix |
| Dell Display and Peripheral Manager | Not running during the tests |

Next: [How we diagnosed it](02-how-we-diagnosed-it.md)
