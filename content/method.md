---
title: How It Is Made
description: How Walpurgis rebuilds the original game in C# and checks it against the original program.
toc: true
---

We study Darklands 483.07 through play, disassembly and decompilation. We implement its rules in C# and compare the results with the DOS program using the same inputs. Our test records describe what matched, where Walpurgis differs and what remains open.

## The reconstruction process

<ol class="drp-pipeline">
  <li><span>01</span><div><strong>Start with the original</strong><p>We play Darklands 483.07 and record what happens in the DOS game. Its <code>DARKLAND.EXE</code> and data files provide the reference.</p></div></li>
  <li><span>02</span><div><strong>Understand each function</strong><p>We compare the decompiled code with the disassembly and trace how the program makes decisions, including branches we have yet to see in play.</p></div></li>
  <li><span>03</span><div><strong>Rewrite it in C#</strong><p>We keep the rules separate from graphics, sound and input. References to addresses in the executable let readers trace a rule back to the DOS program.</p></div></li>
  <li><span>04</span><div><strong>Check it against the original</strong><p>We run functions from a copy of the DOS game in an emulated processor and compare them with the C# on the same inputs. We also replay battles and whole game sessions.</p></div></li>
  <li><span>05</span><div><strong>Say what differs</strong><p>We record differences, bugs we keep for compatibility and questions that still need investigation.</p></div></li>
</ol>

<p class="drp-toolchain"><strong>Toolchain:</strong> original Darklands 483.07 &nbsp;·&nbsp; C# / .NET 10 &nbsp;·&nbsp; an emulated 8086 for the oracles and the sound drivers &nbsp;·&nbsp; SDL 3 &nbsp;·&nbsp; DOSBox-X for visual and timing references</p>

## One core, any host

The game logic — characters, money, the calendar, events, cards, battles, the generators — has no idea how it is shown. The screens draw into the original's 320×200 picture; sound comes from the game's own drivers running in a small emulated PC (AdLib, Sound Blaster, and an MT-32 through mt32emu). A host supplies the window, the input and the sound device. The releases ship an SDL 3 host for Windows and one for Linux, also meant for the Steam Deck; others can be built on the same core.

## The faithful game is the reference

**Original** follows Darklands 483.07, with a few fixes for save problems, crashes and display glitches. **Fixed**, the default for new games, adds selected gameplay fixes. **Restored** builds on Fixed and makes four additional encounters or choices available in version 1.2. The [rules guide](https://github.com/Arkana-Mechanika-Studios/walpurgis/blob/v1.2.0/docs/ORIGINAL-VS-FIXED.md) explains what changes when you switch modes.

## Open records

The [source code](https://github.com/Arkana-Mechanika-Studios/walpurgis) and the records behind the comparisons are public. The [1.2.0 release notes](https://github.com/Arkana-Mechanika-Studios/walpurgis/blob/v1.2.0/releases/1.2.0/release-notes.md#faithfulness) report matching results for all 1,057 recorded battles and whole-game sessions replayed in the testers’ exact mode. This result covers those recordings. The three rules players can choose include the fixes described above.

- [Traceability](https://github.com/Arkana-Mechanika-Studios/walpurgis/blob/v1.2.0/docs/TRACEABILITY.md) explains how the C# references the DOS program.
- [Test records](https://github.com/Arkana-Mechanika-Studios/walpurgis/blob/v1.2.0/docs/faithfulness/SUMMARY.md) describe coverage, differences and open questions.
- [Architecture](https://github.com/Arkana-Mechanika-Studios/walpurgis/blob/v1.2.0/ARCHITECTURE.md) describes the layers of the engine.

The [Bugs & Oddities](/formats/original-bugs-and-oddities/) page presents the original's defects and surprising rules for players. The toolchain of the earlier development is described in [the archives](/archives/earlier-method/).
