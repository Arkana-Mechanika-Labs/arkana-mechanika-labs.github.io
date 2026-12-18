---
title: Deep7 · Wizards & Warriors
description: Play Wizards & Warriors on Windows and Linux with Deep7. Compare three camera views, explore shared LAN campaigns and see the Deep7 translation Workshop.
url: /projects/deep7/
layout: deep-seven
design: deep-seven
weight: 30
aliases:
  - /projects/deep-seven/
  - /projects/wizards-and-warriors-enhanced/
art: /images/projects/deep-seven.jpg
repository: https://github.com/Arkana-Mechanika-Studios/deep7
version: "1.2.0"
gog: https://www.gog.com/en/game/wizards_warriors

gallery:
  - image: walk-outdoors.jpg
    label: First person
    caption: First person · Looking across the lake with extended draw distance
  - image: third-person.png
    label: Third person
    caption: Third person · A spellcaster enters the skull chamber
  - image: strategic.png
    label: Strategic
    caption: Strategic view · The party approaches two creatures by the lake
  - image: world-host.jpg
    label: Multiplayer
    caption: Multiplayer · Shamino sees Birgitte in the clearing
  - image: town.jpg
    label: Widescreen
    caption: Widescreen town interface
  - image: fight.jpg
    label: Combat
    caption: Casting a spell
  - image: spell-wheel.jpg
    caption: The six schools of magic in the spellbook
  - image: guide-talk.jpg
    caption: Dialogue with Gareth
  - image: start-screen.jpg
    caption: Title screen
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
    text: Explore and fight through the eyes of the party. This is the default view.
  - id: third
    label: Third person
    key: F11
    text: Follow your character from behind. Press F12 to switch shoulders or centre the camera.
  - id: strategic
    label: Strategic
    key: F9
    text: Look down on the party. Drag with the middle mouse button to rotate the view.

multiplayer:
  - label: In the world
    shots:
      - { image: world-host.jpg, caption: Shamino’s view · Host }
      - { image: world-guest.jpg, caption: Birgitte’s view · Guest }
  - label: Game room
    shots:
      - { image: wizard-adventure.webp, caption: Starting a shared campaign }
      - { image: game-room.webp, caption: The restored game room }

campaign:
  - { image: save-campaign.png, label: Save campaign, caption: The host can save when all active players are in town, selected: true }
  - { image: stay-at-inn.png, label: Stay at inn, caption: A guest can stay at the inn and rejoin the campaign later }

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
  - { image: import-summary.png, label: Import, caption: Workshop · Reviewing imported translations }
  - { image: pictures.png, label: Pictures, caption: Workshop · Pictures with words from the original interface }
  - { image: subtitles-template.png, label: Subtitles, caption: Workshop · Timed cues for the opening movie }
---

Play on Windows and Linux. Continue your original saves or start a LAN campaign with up to five friends.
