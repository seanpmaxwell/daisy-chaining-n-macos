# Troubleshooting multiple-monitor, daisy-chain setup on macOS

## Table of Contents

| File | What's in it |
|---|---|
| [Symptoms and setup](01-what-was-the-problem.md) | What went wrong, and the full hardware list |
| [How we diagnosed it](02-how-we-diagnosed-it.md) | Everything tried, including the dead ends |
| [The cause](03-what-was-the-issue.md) | The likely cause, the evidence, and what is still a guess |
| [Fix using BetterDisplay](04-fix-using-betterdisplay.md) | Step by step, with recovery steps |
| [Claude's mistakes](05-claude-mistakes.md) | Where the AI I used went wrong, and what to learn from it |
| [assets](assets/) | Screenshots, sample EDID files and the script |

<p align="center">· · ·</p>

## Summary

I run two monitors from a MacBook Pro over one Thunderbolt cable: a 40" Dell U4025QW, with a 24" Dell P2421D connected through it. The 24" went black every time I unplugged and reconnected the Mac. The cables, ports and monitors were all fine.

**Cause:** the Mac appears to reserve display capacity for the fastest refresh rate a monitor *advertises*, not the rate you select. My 40" advertises 120 Hz. When it connected first, there seemed to be nothing left for the 24", even with the 40" set to 60 Hz.

**Fix:** use BetterDisplay to give macOS a copy of the monitor's EDID (the data a monitor uses to describe itself) with 120 Hz removed. Both monitors now come back over one cable, through five reconnects and two restarts. It worked for me, but it [doesn't work for everyone](03-what-was-the-issue.md#others-have-seen-this).

<p align="center">· · ·</p>

## Is this your problem?

You may have the same issue if all three are true:

1. The second monitor works if you connect it **first**, but not if you connect it second.
2. Turning the big monitor off makes the second one appear.
3. **System Settings > Displays** offers 120 Hz on the big monitor when it is the only external display, but not when both are working.

![Refresh rate menu with one monitor and with both](assets/images/refresh-rate-comparison.png)

*Both screenshots were taken with 50 Hz selected. What matters is the highest rate offered.*

The third check takes a minute and needs no tools. I wish I had started there.

If your two monitors are the same model, also check whether they report the same serial number. That can cause similar symptoms and needs a different fix.

**Quick workaround:** turn the big monitor off, connect the Mac, wait for the second monitor, then turn the big one back on.

<p align="center">· · ·</p>

## About this write-up

I worked through this with Claude, Anthropic's AI model, over one long evening in December 2026, after some attempts of my own earlier that month. It also drafted these files. "I" is me, and "we" is both of us.

This is one person's setup, not a lab test. Serial numbers, Service Tags and unique device IDs have been removed.

<p align="center">· · ·</p>

## License

[MIT](LICENSE)
