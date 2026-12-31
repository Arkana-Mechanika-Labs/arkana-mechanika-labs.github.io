---
title: "FAQ"
toc: true
width: normal
---

## Playing

### Is it playable?

Yes. Since version 1.0 it plays the whole game: character creation, cities, inns and shops, guilds, banks and churches, the world map and its encounters, real-time battles, camping, saints and alchemy, saving and loading. [Download it here](/download/). If you find something that plays differently from the original, please [report it](https://github.com/Arkana-Mechanika-Studios/walpurgis/issues).

### Do I need the original game?

Yes. The Walpurgis download requires a separate installation of Darklands 483.07. Walpurgis can find your GOG or Steam installation automatically.

### What do I need to run it?

Windows x64 or Linux x64. No .NET installation and no DOSBox: on Windows, unpack the zip and start `Walpurgis.exe`. It opens its settings screen first; tick **Skip this screen next time** there to go straight to the game from then on. The Linux build, also meant for the Steam Deck, is on the [download page](/download/); SDL 3 comes with it.

### Does it play like the original?

**Original** follows Darklands 483.07, with a few fixes for save problems, crashes and display glitches. **Fixed**, the default for new games, adds selected gameplay fixes. **Restored** builds on Fixed and makes four additional encounters or choices available in version 1.2. You can change the rules with **Alt+T** outside battle when the game can be saved. See the [rules guide](https://github.com/Arkana-Mechanika-Studios/walpurgis/blob/v1.2.0/docs/ORIGINAL-VS-FIXED.md) and [Bugs & Oddities](/formats/original-bugs-and-oddities/).

### Can I use my old saved games?

Yes. Saves go to the game's own `SAVES` folder, shared with the original both ways.

### What about the MT-32 music?

Put your MT-32 or CM-32L ROM files in the `MT32_ROMS` folder next to the program; the game's own Roland driver then plays through an MT-32 emulation. Without them the Sound Blaster Pro's FM music plays. AdLib and Sound Blaster are always available.

### Can I play in a bigger window, or full screen?

Yes: `walpurgis.settings.json`, created next to the program on the first run, sets the window scale, any resolution, or full screen, and also the sound card and more.

### Is the old darklands.net FAQ still right?

Mostly. [The Darklands FAQ 4.0](/community-faq/) continues it with the corrections and the exact figures, and its chapter [Version 3.0, Checked](/community-faq/checked/) goes through version 3.0 section by section against the original program's rules.

### Where do I report a bug?

On [Discord](https://discord.gg/HjzWvmHhqZ) or [GitHub](https://github.com/Arkana-Mechanika-Studios/walpurgis/issues). If you use Ctrl+F12, [check the report before sharing it](/community/#play-and-report).

## The project

### Is it a remake or an emulator?

Neither. It is a reimplementation: the original's game logic rewritten in C#, rule by rule, and run natively. The screens, music and sound are produced from your copy of the game.

### How do you know it is faithful?

We run functions from Darklands 483.07 in an emulated processor and give the C# code the same inputs. We also replay recorded battles and game sessions. [How it is made](/method/) explains the tests, known differences and open questions.

### Is the source code available?

The [source code](https://github.com/Arkana-Mechanika-Studios/walpurgis) is public. The project’s own Walpurgis code is available under [GNU GPL version 3 or later](https://github.com/Arkana-Mechanika-Studios/walpurgis#license). [Third-party components](https://github.com/Arkana-Mechanika-Studios/walpurgis/blob/master/THIRD_PARTY_NOTICES.md) have their own licences. The game logic is kept apart from graphics, sound and input, so other hosts can use the same core.

### Is this an official Darklands release?

No. Darklands is a trademark of its respective owner. This is an unofficial, non-commercial fan project, not affiliated with or endorsed by the rights holder. Darklands is available on [GOG](https://www.gog.com/en/game/darklands) and [Steam](https://store.steampowered.com/app/327930/Darklands/). The Walpurgis download requires a separate installation of Darklands 483.07. Walpurgis reads the pictures, music, sounds and text from your installation.

### Why C#?

The goal is a readable, testable rewrite of the original's behaviour that runs natively. C# lets each rule be written clearly, tested quickly and checked against the original; the original program, not the choice of language, defines the behaviour.

### How is AI used?

AI assistance helped read the original program, write the C# and build the checks. We compare the results with the DOS program and record open questions in the [test records](/method/#open-records).

### Didn't the community already document Darklands?

Community research documented the file formats, and the [format reference](/formats/) builds on it and credits its authors. The program itself also decides how menus, time, combat, events and encounters work, which the file formats alone cannot answer; recovering those decisions is the restoration's additional work.

### Where are the old devlogs?

In the [archives](/archives/), with the earlier presentations and method. They record what was known at the time; later findings may supersede them.
