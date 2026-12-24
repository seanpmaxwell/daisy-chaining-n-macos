# How we diagnosed it

This took far longer than it needed to, so the dead ends are here too. Roughly in order:

<p align="center">· · ·</p>

## 1. Settings, firmware and cables

| Tried | Result |
|---|---|
| Update the U4025QW firmware | Already on M3T106, the latest. Its release notes don't mention this |
| Switch the monitor's **Thunderbolt Daisy Chain** between Standard and Optimized | Seemed to fix logging out. No effect on unplugging |
| Swap the Anker Thunderbolt 5 cable for Dell's | Seemed to fix restarts. That turned out to be chance |
| Reseat the P2421D's cable at the U4025QW | Didn't help |
| Set the 40" to 60 Hz in macOS | Didn't help. **This misled us for hours** |
| Quit Dell's display software | It wasn't running |
| Allow accessories to connect: Always | Didn't help |
| Displays have separate Spaces: on | Didn't help |

<p align="center">· · ·</p>

## 2. Sleep and the lid

My Mac sits closed in a stand, so unplugging it also puts it to sleep. That looked promising.

| Tried | Result |
|---|---|
| Reconnect with the lid open | Still failed |
| Sleep and wake without unplugging | Works normally |
| Sleep, unplug, reconnect, wake | Still failed |
| Restart while the 24" is black | Still failed |

<p align="center">· · ·</p>

## 3. Swapping parts

| Tried | Result | What it told us |
|---|---|---|
| Disconnect the Windows tower | Still failed | The other computer isn't involved |
| 24" over a USB-C to HDMI adapter from the 40" | Still failed | Changing the cable type doesn't help while the signal still comes from the U4025QW's Thunderbolt 4 downstream port |
| P2422HE over USB-C instead of the P2421D | Still failed | It isn't the 24" monitor |
| Dell XPS 15 on Windows, same monitors | **Works** | The monitors and ports can recover, which pointed to the Mac. I left Windows on its default refresh rate and didn't compare it with the Mac's, so it isn't an exact comparison |

While it was failing, the Mac still had a full-speed link to the 40":

![Thunderbolt/USB4 details in System Information](assets/images/thunderbolt-system-information.png)

<p align="center">· · ·</p>

## 4. The macOS Shortcut

Turning the 40" off made the 24" appear, so we tried to automate that. In Apple's Shortcuts app, using BetterDisplay's actions:

1. **Connect or Disconnect a Display**: U4025QW, **Off**
2. **Wait** 10 seconds
3. **Connect or Disconnect a Display**: U4025QW, **On**

It ran fine when both monitors were already working. It did not rescue a black 24", even with a 60 second wait. Only the monitor's physical power button did.

<p align="center">· · ·</p>

## 5. The tests that cracked it

| Test | Result |
|---|---|
| Turn the 40" off while the 24" is black | The 24" comes on **through the 40"**, which is still off |
| Connect the 24" straight to the Mac, with the 40" already running | **Still fails.** So it was never about daisy-chaining |
| Connect the 24" to the Mac's built-in HDMI port, with no adapter | Works |
| Connect the 24" **first**, then the 40" | **Works** |
| Connect the 40" first, then the 24" | Fails |

Over USB-C, the order mattered, not the cable. The built-in HDMI port was the exception. That suggested the 40" was using something up.

<p align="center">· · ·</p>

## 6. Confirming it

We compared the U4025QW's refresh rate menu in both states:

| | Only the 40" working | Both working |
|---|---|---|
| Highest refresh rate | **120 Hz** | **60 Hz** |
| 3840 × 1620 offered | Yes | No |

The Mac appeared to give the 40" everything when it was alone, and less when it had to share.

We also checked whether the monitor could limit itself. With Thunderbolt Daisy Chain on Standard, 120 Hz was still offered, so that setting couldn't provide the limit. That left the Mac's side.

<p align="center">· · ·</p>

## If I did this again

1. **Try the connection order first.** It takes a minute and splits the problem in half.
2. **Take the daisy chain out early.** Connect the second monitor directly. If it still fails, stop looking at the chain.
3. **Compare a working state with a broken one**, and look for anything that differs.
4. **Repeat every test at least five times.** Some of these failures were random, and single successes fooled us more than once.
5. **Change one thing at a time**, and write down the result.

Next: [The cause](03-what-was-the-issue.md)
