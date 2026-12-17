---
title: "Hardwar+ FAQ"
linkTitle: "FAQ"
description: What you need to run Hardwar+, how to bring over a save and which features are in the current build.
aliases: [/hardwar/faq/]
weight: 30
questions:
  - question: Which editions of Hardwar can I use?
    answer: The current build supports the Steam edition and the CD version updated to UIM.06. We haven’t yet verified the ZOOM Platform edition separately.
  - question: How does Hardwar+ run?
    answer: Our 64-bit C engine runs the simulation at 60 steps per second. A custom renderer uses SDL 3 and draws the world through Direct3D 12 or Vulkan. Hardwar+ reads the original game data from your installation and stores settings and saves separately.
  - question: Can I use my existing saves?
    answer: Close Hardwar+ and copy your original .sav file into the Hardwar+ save folder. You can keep playing from that copy and leave the original in place.
  - question: Which Moths have new models?
    answer: The Silver Y has a new close-up model and a matching 3D cockpit. Other Moths and distant views still use the original shapes.
  - question: Is multiplayer available?
    answer: The current Windows build supports single player only.
---

## Can I play it?

Hardwar+ is in development. There’s no public download yet. See the [roadmap](/projects/hardwar/roadmap/) for what’s working in the preview.

## Do I need the original game?

Yes. You can buy *Hardwar* on [Steam](https://store.steampowered.com/app/1500540/Hardwar/) or [ZOOM Platform](https://www.zoom-platform.com/product/hardwar). The launcher finds Steam installations automatically. For other installations, select the game folder yourself.

## What do I need to run it?

The current build requires 64-bit Windows 10 or 11 and a graphics card that supports Direct3D 12 or Vulkan. Allow about 1.5 GB for Hardwar+, the terrain cache and your saves. The first world load prepares the terrain for later sessions.

## Where are my saved games?

Choose **User folder** in the launcher and open `data/Savegames`. Back up existing files before importing another save. In **Load game**, choose **Make a copy** to keep a second playable version of a world.

## Can I use the original controls and displays?

The original flight keys still work. Press **F10** for the controls. **F8** changes the lighting and hangar interiors, **F9** changes the computer pages and text, and **Home** brings back the original cockpit and lighting.

## Can I turn off the fixes?

Choose **Original 1998** in the launcher to turn off the optional game fixes. Choose **Fixed** to enable them again. Your display settings are independent of this choice.

## What licence?

Hardwar+ uses the GNU General Public License, version 3 or later. The original game and its assets remain the property of their respective owners.

## Is this affiliated with the makers of Hardwar?

Hardwar+ is an independent fan project by Arkana Mechanika Studios. The original rights holders have no affiliation with the project.
