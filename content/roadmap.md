---
title: "Roadmap"
description: "What comes next for Walpurgis: the battle fixes, more of the Fixed game and mods, with editors in the Walpurgis Workshop."
toc: false
type: dlpage
---

<div class="dlp-intro">
<div class="dl-kicker">Where the project stands, and where it goes</div>
<p class="dlp-lead">Version 1.0 brought Darklands to Windows as a native program. Since then the project has added translations, a choice of rules and the Walpurgis Workshop.</p>
<p>Darklands 483.07 remains our reference. Each release ships when it is ready.</p>
</div>

<h2 id="what-every-release-keeps">In every release</h2>

<div class="drm-keeps">
  <div class="drm-keep"><span class="drm-keep-n">I</span><strong>The original program is the reference</strong><span>We compare the C# with the DOS program and investigate differences that players report.</span></div>
  <div class="drm-keep"><span class="drm-keep-n">II</span><strong>Choose your rules</strong><span>Some fixes apply in every mode. You can compare the others in the <a href="https://github.com/Arkana-Mechanika-Studios/walpurgis/blob/v1.2.0/docs/ORIGINAL-VS-FIXED.md">rules guide</a>.</span></div>
  <div class="drm-keep"><span class="drm-keep-n">III</span><strong>Your saved games stay compatible</strong><span>With the original, wherever the rules allow, and each save records the rules it was played with.</span></div>
</div>

<h2 id="the-rules-you-can-choose">The rules you can choose</h2>

<div class="drs-sets">
  <div class="drs-set"><strong>Original</strong><span>Follows Darklands 483.07, with a few fixes for save problems, crashes and display glitches.</span></div>
  <div class="drs-set drs-set-on"><strong>Fixed</strong><span>Adds selected gameplay fixes. The default for new games.</span></div>
  <div class="drs-set"><strong>Restored</strong><span>Builds on Fixed and adds <a href="/restored/">five things</a> the 1992 game holds or promises.</span></div>
</div>

<h2 id="the-road">Releases</h2>

<ol class="drm-road">

<li class="drm-stop drm-done">
<div class="drm-mark"><span class="drm-v">1.0</span><span class="drm-state">Out</span></div>
<div class="drm-body">
<h3 id="10-the-faithful-game">The faithful game</h3>

Walpurgis runs natively and reads the pictures, music and sound from your copy of Darklands. We [compare its rules](/method/) with the DOS program.

</div>
<figure class="drm-art"><img src="/images/1.0.0-rc2/battle-sharp.jpg" alt="A battle in a city street" loading="lazy"></figure>
</li>

<li class="drm-stop drm-done">
<div class="drm-mark"><span class="drm-v">1.1</span><span class="drm-state">Out</span></div>
<div class="drm-body">
<h3 id="11-translatable-out">Translatable</h3>

[Version 1.1](/news/1.1.0-released/) made the game translatable:

- **language packs** for every text of the game (card texts, screens, the names of items, places and saints, battle messages), in Latin, Greek and Cyrillic letters and in Chinese, Japanese and Korean;
- **font packs**: pixel fonts in the game's style, and sharp HD fonts;
- the **Interface** switch: Comfort, the default, changes how orders are given and never what the game decides; Classic is the 1992 interface;
- the [Walpurgis Workshop](/workshop/), the translators' editor, as a beta.

</div>
<figure class="drm-art"><img src="/images/languages/church-el.jpg" alt="The city church card in Greek" loading="lazy"></figure>
</li>

<li class="drm-stop drm-done">
<div class="drm-mark"><span class="drm-v">1.2</span><span class="drm-state">Out</span></div>
<div class="drm-body">
<h3 id="12-choose-your-rules-out-now">Choose your rules</h3>

[Version 1.2](/news/1.2.0-released/) lets you choose the rules:

- a choice of **Original, Fixed and Restored** rules, recorded in each saved game, which the original game can still load,
- the **first fixed rules** and the **first restorations**; neither is complete yet, and both grow in later versions;
- an **in-game settings screen** (Alt+T), more Comfort conveniences, and problem reports with a recording of what you did;
- more of the game's texts for translators, and pixel fonts on a grid for Chinese, Japanese and Korean;
- a new **Workshop** beta with the **Cards page**: the game's cards and their links as a graph, played from any card.

</div>
<figure class="drm-art"><img src="/images/1.2.0/restored-guard-training-7-agreed.png" alt="Weapons training with the city guard, one of the first restorations" loading="lazy"></figure>
</li>

<li class="drm-stop drm-now">
<div class="drm-mark"><span class="drm-v">1.3</span><span class="drm-state">Release candidate</span></div>
<div class="drm-body">
<h3 id="13-the-battle-fixes-and-mods-in-the-works">The battle fixes and mods</h3>

[1.3.0-rc3](/news/1.3.0-rc3-released/) is out, the third release candidate of the first version under the name Walpurgis, with a quest screen, mods with full storylines and a second map to sail to, travel maps in picture packs and 28 more bug fixes. What 1.3 is about:

- the battle engine restructured, checked against the original after every change, and then the battle fixes;
- the remaining sets of fixes of the original's bugs, set by set, and fixes for the problems players report;
- restorations that only need wiring, one by one: so far, the refund for a prayer on the saint's own day;
- the **quest screen** (Alt+J), the party's journal, and volumes for the music and the sound effects;
- the **mod system and its tools**, built so that the mod format is fixed only once:
  - the mod specification, after a review of the draft on the Discord;
  - one mod format and its loader: today's picture, sound, language and font packs become mods, with a checker that explains every problem, and a **Mods** tab in the launcher;
  - mods that change the game's records (items, cities, saints, formulae, enemies) and add new ones; and **whole storylines**, with cards, quests, events on the map or on a date, cities that change for a time, companions, new places, and castles and mines to explore;
  - **a second map** in a mod: a land of its own to sail to or to begin in, with its own tiles if the mod wants them, painted in the Workshop from an empty sea or a ready-made land;
  - the **Workshop** as the modders' tool too, with an editor for each kind of mod, six example mods and a guide ([more on the Workshop page](/workshop/#mods-preview));
  - a **developer mode** in the game.
- **Custom** rules: single rule switches set by hand, in developer mode, for mod makers; the game is then shown as Custom.

</div>
<figure class="drm-art"><img src="/images/workshop-preview/mod-card-shrine.jpg" alt="A new card from a sample mod, with its own high-resolution picture: a wayside shrine before a city gate" loading="lazy"></figure>
</li>

<li class="drm-stop drm-later">
<div class="drm-mark"><span class="drm-v">Later</span></div>
<div class="drm-body">
<h3 id="later">Later</h3>

What modders find missing; more of Restored as each item is researched (see [what is on the workbench](/restored/#held-back-from-12)); right-to-left languages; more platforms as they become ready (the Steam Deck still needs testers).

</div>
</li>

</ol>

<h2 id="how-you-can-help-now">How to help</h2>

<div class="drm-help">
  <div><strong>Play and report</strong><span><b>Ctrl+F12</b> creates a report. <a href="/community/#play-and-report">Review the ZIP before sharing it.</a></span></div>
  <div><strong>Choose your rules</strong><span>And tell us about the fixes and restorations.</span></div>
  <div><strong>Translate</strong><span>The <a href="/workshop/">Workshop</a> is ready for you; tell us on the <a href="https://discord.gg/HjzWvmHhqZ">Discord</a> which language you are working on.</span></div>
  <div><strong>Research</strong><span>What the designers meant, what the manual or the hint book describes that the game does not do, the history behind places, saints and alchemy.</span></div>
  <div><strong>Make mods and packs</strong><span>Mods, and picture, sound and font packs, already work today; the <a href="/workshop/#mods-preview">Workshop</a> makes mods.</span></div>
  <a class="drm-help-go" href="/community/"><strong>Get involved →</strong><span>How it all works.</span></a>
</div>
