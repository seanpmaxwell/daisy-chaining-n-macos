# The cause

**The Mac appears to reserve display capacity based on the fastest mode a monitor advertises, not the mode you choose.**

The U4025QW advertises 5120 × 2160 at 120 Hz. When it connected first, my M4 Pro seems to have set aside enough for that, leaving nothing for a second display over USB-C. Choosing 60 Hz in System Settings didn't give any back.

| What happened | Likely reason |
|---|---|
| 40" first, then 24" | The 40" claims everything, so the 24" gets no signal |
| 24" first, then 40" | The 24" already has its share, so the 40" is limited to 60 Hz |
| 40" turned off | Its share is released, so the 24" comes on |
| Restart, or reconnect over one cable | Both start together, so the result can depend on which is ready first |

<p align="center">· · ·</p>

## The evidence

- The connection order decided whether it worked.
- 120 Hz was offered only when the 24" wasn't working.
- **Removing 120 Hz from what the monitor advertises fixed it**, with the same Mac, monitors, port and cables. This is the strongest evidence. Both monitors came back after five reconnects and two restarts.
- It fits Apple's published limits. [Apple says](https://support.apple.com/en-us/149474) an M4 Pro MacBook Pro can run two external displays at up to 6K at 60 Hz or 4K at 144 Hz. Counting pixels per second, 5120 × 2160 at 120 Hz is more than either of those, and at 60 Hz it is about half:

| Mode | Million pixels per second |
|---|---|
| 5120 × 2160 at 120 Hz | 1,327 |
| 6144 × 3456 at 60 Hz (Apple's 6K limit) | 1,274 |
| 3840 × 2160 at 144 Hz (Apple's 4K limit) | 1,194 |
| 5120 × 2160 at 60 Hz | 664 |

Apple doesn't describe the limit in pixels per second. That comparison is mine.

<p align="center">· · ·</p>

## What is still a guess

- I inferred the reservation from behavior. Apple documents how much two displays can use, but I haven't seen it say that capacity is reserved for the fastest *advertised* mode.
- Apple's page also says to connect the highest-resolution display first. For me that was the order that failed. I don't know why.
- Five reconnects and two restarts is a small sample, so a rare failure could still turn up.
- I don't know why HDMI straight from the Mac worked. It may be handled separately.
- I only tested one Mac, on one version of macOS.

<p align="center">· · ·</p>

## Others have seen this

- [edid-refresh-cap](https://github.com/rennerdo30/edid-refresh-cap): a tool built for this problem. Its notes say lowering the refresh rate in macOS doesn't help, and that an override isn't guaranteed to work.
- [BetterDisplay discussion 4871](https://github.com/waydabber/BetterDisplay/discussions/4871): two 4K high refresh rate displays on an M4 Pro. **An EDID override didn't fix this one**, and the author decided to return the monitors.
- [Two 4K monitors on a MacBook Air M4](https://medium.com/@sprechblase/why-macos-wouldnt-run-my-two-4k-monitors-and-how-an-edid-override-fixed-it-c0938e591d66): whichever monitor was connected first worked, and capping the EDID at 60 Hz with BetterDisplay fixed it. The monitors advertised 160 Hz, above Apple's 144 Hz limit for two 4K displays. The author's explanation is slightly different: macOS starts the first monitor in its fastest mode, then fails to renegotiate when the second one connects.

Next: [Fix using BetterDisplay](04-fix-using-betterdisplay.md)
