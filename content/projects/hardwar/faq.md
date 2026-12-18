---
title: KRATER VI · FAQ
linkTitle: FAQ
description: Hardwar editions, Windows requirements, installation, save recovery and controls for KRATER VI.
url: /projects/krater-vi/faq/
aliases: [/projects/hardwar/faq/, /hardwar/faq/]
weight: 30
questions:
  - question: Which editions of Hardwar have you tested?
    answer: We primarily test with the Steam edition. Testing is still underway for the CD edition patched to UIM.06. We haven’t verified the ZOOM Platform edition separately.
  - question: Can I download KRATER VI?
    answer: The Windows build is in development. There’s no public download yet.
  - question: What happened to Hardwar+?
    answer: Hardwar+ is now KRATER VI. If you have an earlier preview, back up your profile before upgrading. Import saves copies saved games only. See the included upgrade guide to keep your entire profile.
  - question: Which Moths have a new cockpit?
    answer: The Silver Y has a new close-up model and a matching 3D cockpit. Other Moths and distant views still use the original models.
  - question: Does it support multiplayer?
    answer: This Windows preview is single player only.
  - question: What runs under the hood?
    answer: A native 64-bit C simulation runs the pilots, trade and missions. Our renderer uses SDL 3 with Direct3D 12 or Vulkan. KRATER VI reads the original game data from your installation and keeps its settings and saves separate.
---

## Do I need the original game?

Yes. You can buy *Hardwar* on [Steam](https://store.steampowered.com/app/1500540/Hardwar/) or [ZOOM Platform](https://www.zoom-platform.com/product/hardwar). The launcher checks your Steam libraries automatically. For other installations, select the game folder with **Browse**.

## What do I need to run it?

Use 64-bit Windows 10 or 11 and a graphics card that supports Direct3D 12 or Vulkan. Allow about 1.5 GB of free space for KRATER VI, its terrain cache and your saves. The first world load prepares the terrain for later sessions.

## How do I set it up?

Extract the entire Windows build into its own writable folder, separate from *Hardwar* and earlier previews. Open **KraterVI Launcher.exe**, check the game folder and active save path, then choose **Play**. **Auto** selects a graphics preset for your hardware. After setup, **KraterVI.exe** takes you straight to the game.

## Can I use my existing saves?

Keep a backup. Choose **Import saves** in the launcher and select your previous installation or its Savegames folder. Review both paths before choosing **Copy saves**. The importer copies readable `.sav` files and leaves your originals in place. Check your pilot and progress in **Load game**.

## How do I move my whole profile?

To keep settings, bindings, save details and backups from an earlier preview, close both versions and back up your entire **User folder** and any external data. For a separate portable installation, copy the contents of the old profile into the empty `user` folder beside **KraterVI.exe** before first launch. Never merge two populated profiles. Check the paths in the launcher, especially if you use a custom data folder.

## Can I recover an earlier save?

When you overwrite a slot from the Solo pause menu, KRATER VI keeps one previous version. In **Load game**, select that slot and choose **Recover backup** to restore the previous version to a new slot. **Make a copy** creates a second playable copy of the current save.

## Can I use the original controls and displays?

The original flight keys still work. Press **F10** for controls. **F8** switches lighting and hangar interiors, **F9** changes the computer pages and text, and **Home** brings back the original cockpit and lighting. Gamepad support is experimental. Use a keyboard to enter names.

## Can I turn off the fixes?

Choose **Original 1998** in the launcher to switch off optional gameplay fixes, or **Fixed** to enable them again. Your graphics settings are independent of this choice.

## What licence does the engine use?

KRATER VI uses the GNU General Public License, version 3 or later. *Hardwar* and its assets remain the property of their respective owners.

## Is this affiliated with the makers of Hardwar?

KRATER VI is an independent fan project by Arkana Mechanika Studios. The original rights holders have no affiliation with the project.
