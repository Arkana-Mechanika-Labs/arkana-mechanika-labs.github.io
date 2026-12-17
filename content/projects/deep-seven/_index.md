---
title: Deep Seven · Wizards & Warriors
description: Deep Seven is a native engine for Wizards & Warriors on Windows and Linux. Compare three camera views, see restored LAN multiplayer and translate the game with the Deep Seven Workshop.
layout: deep-seven
design: deep-seven
weight: 30
aliases:
  - /projects/wizards-and-warriors-enhanced/
art: /images/projects/deep-seven.jpg
repository: https://github.com/Arkana-Mechanika-Studios/wizards-and-warriors-enhanced
version: "1.1.2"
gog: https://www.gog.com/en/game/wizards_warriors

gallery:
  - image: skull-strategic.webp
    label: Strategic view
    caption: Skull chamber · Strategic · Prototype
    preview: true
  - image: world-host.jpg
    label: Multiplayer
    caption: Shamino · Host · 1.2 preview
    preview: true
  - image: town.jpg
    label: Widescreen
    caption: Widescreen town interface
  - image: spell-wheel.jpg
    label: Spellbook
    caption: The six schools of magic in the spellbook
  - image: fight.jpg
    label: Combat
    caption: Casting a spell
  - image: guide-talk.jpg
    label: Dialogue
    caption: Dialogue with Gareth
  - image: start-screen.jpg
    caption: Title screen
  - image: walk-outdoors.jpg
    caption: Extended outdoor view
  - image: character-creation.jpg
    caption: Character creation
  - image: character-sheet.jpg
    caption: Character sheet and inventory
  - image: automap.jpg
    caption: Automap

locations:
  - { id: skull, label: Skull chamber }
  - { id: tower, label: Tower path }
  - { id: chest, label: Treasure room }
cameras:
  - id: first
    label: First person
    key: F7
    text: Explore and fight through the eyes of the party, as in the original game.
  - id: third
    label: Third person
    key: F11
    text: Follow your character from behind. Switch shoulders or centre the camera with F12.
  - id: strategic
    label: Strategic
    key: F9
    text: Rotate and zoom above the party. Click to move, attack an enemy, open a chest or operate a lift.

multiplayer:
  - label: In the world
    shots:
      - { image: world-host.jpg, caption: Shamino · Host }
      - { image: world-guest.jpg, caption: Birgitte · Guest }
  - label: Game room
    shots:
      - { image: wizard-adventure.webp, caption: Hosting an adventure }
      - { image: game-room.webp, caption: The restored game room }

lettering:
  - { image: text-original.webp, label: Original, caption: Original lettering }
  - { image: text-hd-original.webp, label: HD original, caption: HD original lettering }
  - { image: text-hd.webp, label: HD Garamond, caption: EB Garamond in HD, selected: true }

launcher:
  - image: launcher-files.webp
    label: Files
    text: Locate your game, choose where to save and set the rules for new games.
  - image: launcher-display.webp
    label: Display
    text: Choose your resolution, lettering, language and anti-aliasing.
    selected: true
  - image: launcher-sound.webp
    label: Sound
    text: Balance music, voices, effects and ambient sounds.
  - image: launcher-mods.webp
    label: Mods
    text: Enable installed mods and check for conflicts.

workshop:
  - { image: editor-preview.webp, label: Live preview, caption: Workshop · Live preview in French, selected: true }
  - { image: editor-people.webp, label: By speaker, caption: Workshop · Dialogue by speaker }
  - { image: editor-check.webp, label: Check pack, caption: Workshop · Pack check }
---

Play on Windows and Linux with widescreen support, HD text and your original saves.
