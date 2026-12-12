---
title: The Darklands Workshop
description: "The Darklands Workshop (beta): a free editor for translating the whole of Darklands into your language, with fonts for your alphabet and a Cards page that shows how the game's cards fit together. Beta 1.2.0-beta.3, with the game's 1.2.0."
toc: true
width: normal
---

**Play Darklands in your language.** The **Darklands Workshop** is a free editor for translating the whole game: the
card texts, the screens, the names of items, places and saints, and the battle messages. It shows every text as the game
draws it, checks your translation with the game's own check, and starts the game at the text you are working on. It is a
beta, made for translators who are not programmers.

<div class="drp-hero-buttons">
  <a href="https://github.com/Arkana-Mechanika-Studios/darklands-restoration/releases/download/v1.2.0/DarklandsWorkshop-1.2.0-beta.3-win-x64.zip" class="drp-btn drp-btn-primary">Download Workshop 1.2.0-beta.3 for Windows (93 MB)</a>
  <a href="https://github.com/Arkana-Mechanika-Studios/darklands-restoration/releases/download/v1.2.0/DarklandsWorkshop-1.2.0-beta.3-linux-x64.tar.gz" class="drp-btn drp-btn-outline">Linux, experimental (91 MB)</a>
</div>

**This Workshop is a beta, for the game 1.2.0**, and needs that game or a later one. It is in the
[1.2.0 release](https://github.com/Arkana-Mechanika-Studios/darklands-restoration/releases/tag/v1.2.0), beside the game.

## Which languages

Languages written in Latin, Greek or Cyrillic letters, and Chinese, Japanese and Korean. For an alphabet, the Workshop
builds a pixel font in the game's own style; Chinese, Japanese and Korean use fonts on the game's grid, and sharp
TrueType fonts work for every language. Right-to-left languages, such as Hebrew and Arabic, come later.

Short samples of the game's opening in French, Spanish, Polish, Russian, Greek, Japanese and Korean come with the
Workshop, and the packs players make are listed on the [Download page](/download/#language-packs).

## Download and install

1. You need **Darklands Restoration 1.2.0**: get it from the
   [same release](https://github.com/Arkana-Mechanika-Studios/darklands-restoration/releases/tag/v1.2.0) or the [Download page](/download/) and unzip it
   over your game (your saved games and settings stay). The
   Workshop plays your translation with the game beside it, and an older game cannot start the way the Workshop asks it
   to. With an older game, the Workshop says so and tells you which release to get; the editor still works until then.
2. Download the Workshop above and **unzip it into the game's folder** (the one with `DarklandsRP.exe`). It makes a
   `Workshop` folder there. On Linux, unpack it with `tar`.
3. Start `Workshop\DarklandsWorkshop`. The first time, it looks for your Darklands as the launcher does; if it cannot
   find it, choose the folder that holds `DARKLAND.EXE`.

You also need your own copy of Darklands, the English version (GOG or Steam). Your translation is built on it: nothing of
the game comes with the Workshop.

![The Workshop's start page with its samples](/images/1.1.0/workshop-samples.jpg)

## What it does

- shows every text of the game, grouped by screen and by card, and draws your translation as the game will, in your
  pack's fonts, with a bar that says whether it fits its box;
- checks the pack with the game's own check, and opens the game at the text you are translating (**Play in game**);
- builds a pixel font for your alphabet in the game's style, from your copy of the game, and handles Chinese, Japanese
  and Korean fonts on the game's grid;
- keeps a glossary and pack variables (pronouns), exports and imports texts (JSON, CSV, XLIFF 2.0), and works with an AI
  translator (**Copy for AI**, **Paste result**);
- marks texts you left word for word as the English, and gives every card a readable title in the list;
- has a **Cards** page that shows how the game's cards fit together (below);
- comes with short sample packs, the translator's guide, and the example sound pack and mod.

A card text opens in rows, the English above your translation, and the preview on the right draws it as the game will:

![A card text in the editor, with the game's preview](/images/1.2.0/workshop-editor-card-text.png)

A screen text gets a bar that says whether it fits, and a **Layout** row that gives it a wider box, more lines or
another font when your language needs the room:

![A screen text, its width bar and layout](/images/1.2.0/workshop-editor-screen-layout.png)

And your pack plays in the game, here a sample in Korean:

![The city church card in Korean, from a sample pack](/images/1.1.0/korean-church.jpg)

## The Cards page

New in the Workshop of 1.2 (1.2.0-beta.3). Open it from the Workshop's **…** menu (**Cards…**). It shows the game's cards, the exits between them and
the world's state they read and change, as a graph, card by card, or item by item. It helps you see where a text
appears, and under what conditions, before you translate it.

![The Cards page's graph of all the game's cards](/images/1.2.0/workshop-cards-graph.png)

**Card** shows a card as the game draws it, from your own game files, with every text block it can show and the
conditions that show it, and the cards that lead to it and from it:

![A card in the Cards page, drawn as the game draws it](/images/1.2.0/workshop-cards-card-view.png)

**World state** lists what the cards read and write (a city's flags, the hour, events, quests), who sets each item and
who reads it:

![The world state's view of a city's flags, bit by bit](/images/1.2.0/workshop-cards-world-state.png)

**Play this card** starts the game at a chosen card, on a Quick Start party, with the world set as the card needs. Before
it starts, it shows what it will set. It is a preview: the way there is skipped. Its saves stay in the Workshop's own
folder, apart from your games.

![Play this card: what the scenario sets before the game starts](/images/1.2.0/workshop-cards-play-this-card.png)

The first time you open the page, the Workshop builds its card database from your own game folder. That takes about a
minute, and is done again only when the Workshop or the game's files change. The database holds your game's texts, so it
stays on your computer and is never sent anywhere.

## Samples, tutorial and guides

- **Sample packs.** The start page lists short excerpts of the game's opening in French, Spanish, Polish, Russian,
  Greek, Japanese and Korean. Play one in the game, or start your own pack from it.
- **The video tutorial:** [Translating Darklands with the Workshop](https://youtu.be/tPzPl-0qWg4) (4½ minutes).
- **The translator's guide**, step by step, comes with the Workshop (its `docs` folder, and the start page's link) and is
  on [GitHub](https://github.com/Arkana-Mechanika-Studios/darklands-restoration/blob/master/docs/TRANSLATING.md).
- **The reference** for language packs, their files and fonts:
  [LOCALISATION.md](https://github.com/Arkana-Mechanika-Studios/darklands-restoration/blob/master/docs/LOCALISATION.md).
  The Cards page's technical detail is in
  [CARD-MAP.md](https://github.com/Arkana-Mechanika-Studios/darklands-restoration/blob/master/docs/CARD-MAP.md).

To play a finished pack, put it in the game's `packs/languages` folder and choose it on the launcher's Advanced tab.

## Talk to us

If you would like to translate Darklands into your language, say hello on the
[Discord](https://discord.gg/HjzWvmHhqZ): tell us which language, and we will help you get started. Problems with the
Workshop go in a report: its **…** menu, **Report a problem…**, makes a zip to attach to the GitHub form (nothing is sent
by itself).
