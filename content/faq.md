---
title: "FAQ"
toc: true
width: normal
---

## Playing

### Is it playable?

Yes. Since version 1.0 it plays the whole game: character creation, cities, inns and shops, guilds, banks and churches, the world map and its encounters, real-time battles, camping, saints and alchemy, saving and loading. [Download it here](/download/). If you find something that plays differently from the original, please [report it](https://github.com/Arkana-Mechanika-Studios/darklands-restoration/issues).

### Do I need the original game?

Yes, your own copy of Darklands 483.07, for example the GOG or Steam release. Nothing from the game is included: the program reads your installation, and finds a GOG or Steam copy by itself.

### What do I need to run it?

Windows x64 or Linux x64. No .NET installation and no DOSBox: on Windows, unpack the zip and start `DarklandsRP Launcher.exe` (or `DarklandsRP.exe` to go straight to the game). The Linux build, also meant for the Steam Deck, is on the [download page](/download/); SDL 3 comes with it.

### Does it play like the original?

That is the point. The game runs as a native program with every rule checked against the original program, and the screens, music and sound are the original's. You choose the rules: **Original** keeps even the original's bugs, because they are part of Darklands; **Fixed**, the default for new games, mends them, each fix a switch; **Restored** adds what the original holds but never lets you reach. You can switch a game you are already playing (Alt+T). What knowingly differs is listed openly, and the oddities are collected in [Bugs & Oddities](/formats/original-bugs-and-oddities/).

### Can I use my old saved games?

Yes. Saves go to the game's own `SAVES` folder, shared with the original both ways.

### What about the MT-32 music?

Put your MT-32 or CM-32L ROM files in the `MT32_ROMS` folder next to the program; the game's own Roland driver then plays through an MT-32 emulation. Without them the Sound Blaster Pro's FM music plays. AdLib and Sound Blaster are always available.

### Can I play in a bigger window, or full screen?

Yes: `darklands.settings.json`, created next to the program on the first run, sets the window scale, any resolution, or full screen, and also the sound card and more.

### Is the old darklands.net FAQ still right?

Mostly. [The Darklands FAQ 4.0](/community-faq/) continues it with the corrections and the exact figures, and its chapter [Version 3.0, Checked](/community-faq/checked/) goes through version 3.0 section by section against the original program's rules.

### Where do I report a bug?

On the [Discord](https://discord.gg/HjzWvmHhqZ), or as an issue on [GitHub](https://github.com/Arkana-Mechanika-Studios/darklands-restoration).

## The project

### Is it a remake or an emulator?

Neither. It is a reimplementation: the original's game logic rewritten in C#, rule by rule, and run natively. The screens, music and sound are produced from your copy of the game.

### How do you know it is faithful?

The original program's own functions run in an emulated processor, from your copy of the game, next to the C# on the same inputs — tens of thousands of cases — and every card of the game runs against its original. Every deliberate difference, every original bug kept, and every open question is listed with its reason. [How it is made](/method/) explains more.

### Is the source code available?

Yes, on GitHub: [Arkana-Mechanika-Studios/darklands-restoration](https://github.com/Arkana-Mechanika-Studios/darklands-restoration). The game logic is kept apart from graphics, sound and input, so other hosts can be built on the same core; each piece of code cites the place in the original program it reproduces.

### Is this an official Darklands release?

No. Darklands is a trademark of its respective owner. This is an unofficial, non-commercial fan project, not affiliated with or endorsed by the rights holder. Darklands is available on [GOG](https://www.gog.com/en/game/darklands) and [Steam](https://store.steampowered.com/app/327930/Darklands/), and you need your own copy to play: the restoration's own code is free software, while the game's pictures, music, sound and text remain the rights holder's and are read from your copy.

### Why C#?

The goal is a readable, testable rewrite of the original's behaviour that runs natively. C# lets each rule be written clearly, tested quickly and checked against the original; the original program, not the choice of language, defines the behaviour.

### How is AI used?

AI assistance helped read the original program, write the C#, and build the checks. Nothing is taken on trust: what the C# does is compared with what the original program does, and the open questions are listed rather than guessed.

### Didn't the community already document Darklands?

Community research documented the file formats, and the [format reference](/formats/) builds on it and credits its authors. The program itself also decides how menus, time, combat, events and encounters work, which the file formats alone cannot answer; recovering those decisions is the restoration's additional work.

### Where are the old devlogs?

In the [archives](/archives/), with the earlier presentations and method. They record what was known at the time; later findings may supersede them.
