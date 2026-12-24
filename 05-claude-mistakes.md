# Claude's mistakes

I used Claude for the whole investigation. It got to the answer, but took plenty of wrong turns. They're listed because most are easy for a person to make too.

<p align="center">· · ·</p>

## The one that mattered most

**It had the key clue almost at the start and explained it away.**

I took this photo early on, while the 24" was missing. That isn't visible in the picture, but the 40" at **120 Hz** is. Claude read it as proof that the connection was healthy.

![Early photo showing 120 Hz](assets/images/missed-clue-120hz.png)

Much later it did suggest that the 40" was using up the Mac's capacity. When I said the monitor was set to 60 Hz, it dropped the idea. It had assumed that *the rate you select* decides *the capacity the Mac reserves*, which doesn't seem to be true. That unchecked assumption cost hours.

**Lesson:** when evidence seems to rule out a theory, check the assumption that connects the two.

<p align="center">· · ·</p>

## Declaring victory too early

- **It blamed the U4025QW's Thunderbolt port**, said the cause had been found, and drafted a support report for Dell. The Windows laptop then worked on the same port.
- **It called the BetterDisplay shortcut a breakthrough.** It never fixed the broken state.
- **It told me several times to stop testing** and accept the workaround. The fix was still out there.

**Lesson:** "I can't think of anything else" is not the same as "there is nothing else".

<p align="center">· · ·</p>

## Trusting single results

Some of the failures were random. Claude still credited fixes to changes that had worked once:

- The monitor's Optimized setting "fixed" logging out.
- Dell's cable "fixed" restarting.
- Restarting while logged in "worked", and became a rule for a short while.

**Lesson:** with an intermittent fault, one success means very little. Repeat it five times before believing it.

<p align="center">· · ·</p>

## Recommending things it hadn't tested

- **It repeatedly called two cables the reliable fix.** When I connected the 24" directly, it failed in the same way.
- **It said my USB-C cable was charge-only.** The cable was fine. The port was stuck from the previous test.
- **It suspected my extension leads** after they had already carried a working picture.

**Lesson:** say "I expect" until someone has tried it.

<p align="center">· · ·</p>

## Not asking, or misreading

- It didn't ask early on what I had already tried. My own notes from weeks before would have saved several tests.
- It described the monitor's ports wrongly at first, and thought the 24" was plugged into an input.
- It built a theory on the USB ports failing. My mouse was just switched off. (That one was on me.)
- We talked past each other about "the power button". It meant the monitor's, and I meant the laptop's.

**Lesson:** agree on the facts and the names of things before forming a theory.

<p align="center">· · ·</p>

## Searching for the symptom, not the cause

Early searches were about monitors not reconnecting, and found general advice. The answer was already online, but it only turned up once we searched for refresh rate, EDID and display limits.

**Lesson:** each time the theory changes, search again using its words.

<p align="center">· · ·</p>

## What it did well

- It turned my idea of testing with a Windows laptop into a fair comparison, using the same monitors and ports.
- It suggested connecting the 24" first, and comparing the refresh rate menus. Those two tests settled it.
- It corrected itself when a result contradicted it, and updated the report instead of defending it.
- It edited the EDID, checked the changes with a decoder, and warned me off the option that could damage the monitor.

<p align="center">· · ·</p>

## What I'd tell someone troubleshooting with AI

1. Push back. Several of the best leads came from me questioning a conclusion.
2. Report exactly what you did, including which cable was in which port.
3. Ask "what would prove this wrong?" before acting on a theory.
4. Be suspicious when it sounds certain after one test.
