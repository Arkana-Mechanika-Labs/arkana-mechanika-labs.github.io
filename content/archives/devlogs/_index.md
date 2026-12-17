---
title: Devlogs (archive)
aliases: ["/posts/"]
toc: false
width: wide
sidebar:
  hide: true
params:
  images:
    - /devlogs/079/arrow-final-frame.png
---

Session-by-session notes from the earlier development of the restoration, up to the 0.9.0 release. Each entry records what was known when it was published; later findings may supersede older posts. For the current version see the [download page](/download/) and the [news](/news/).

<div class="drp-community-callout">
  <div>
    <strong>Join the Darklands restoration community</strong>
    <p>Discuss new devlogs, share feedback, and follow the reconstruction with other Darklands fans.</p>
  </div>
  <a href="https://discord.gg/HjzWvmHhqZ" class="drp-btn drp-btn-primary" target="_blank" rel="noopener noreferrer">Join the Discord ↗</a>
</div>

## Recent Devlogs

<div class="drp-featured-grid">
  <a class="drp-featured-card" href="/archives/devlogs/079-the-arrow-that-read-the-stack/"><img src="/devlogs/079/arrow-final-frame.png" alt="A missed arrow at its end point beside the east wall" loading="lazy" /><span>Devlog #079 · October 16, 2026</span><strong>The arrow that read the stack</strong><small>Two anomalies in the original missile code, found by refusing to guess.</small></a>
  <a class="drp-featured-card" href="/archives/devlogs/078-the-revolution-in-the-back-streets/"><img src="/devlogs/078/back-streets.png" alt="The back streets card in Steyr" loading="lazy" /><span>Devlog #078 · October 15, 2026</span><strong>The revolution in the back streets</strong><small>A hidden political quest, and how much of it the game can still reach.</small></a>
  <a class="drp-featured-card" href="/archives/devlogs/077-two-areas-one-battle/"><img src="/devlogs/077/dungeon-stairs.png" alt="A party member arriving in the second area of a computed dungeon" loading="lazy" /><span>Devlog #077 · October 15, 2026</span><strong>Two areas, one battle</strong><small>Stairs mid-fight, and a battle that keeps running off-screen.</small></a>
</div>

## Full Archive

Browse every devlog by month.

<div class="drp-archive-jump"><a href="#october-2026">October</a><a href="#september-2026">September</a><a href="#august-2026">August</a><a href="#july-2026">July</a><a href="#june-2026">June</a><a href="#may-2026">May</a><a href="#april-2026">April</a><a href="#march-2026">March</a></div>

### October 2026

{{< cards >}}
{{< card link="079-the-arrow-that-read-the-stack" title="Devlog #079 - The arrow that read the stack" icon="book-open" subtitle="October 16, 2026. A clipping routine that reads coordinates it never wrote, a timer interrupt that can overwrite them, and a missed arrow that ends up inside a wall." >}}
{{< card link="078-the-revolution-in-the-back-streets" title="Devlog #078 - The revolution in the back streets" icon="book-open" subtitle="October 15, 2026. Nineteen files of a hidden political quest: the doorway the game still opens, what is provably hidden, and where the trail goes cold." >}}
{{< card link="077-two-areas-one-battle" title="Devlog #077 - Two areas, one battle" icon="book-open" subtitle="October 15, 2026. A computed three-area dungeon: stairs in the middle of a fight, and a scheduler that keeps both areas alive." >}}
{{< card link="076-a-failed-sneak-at-the-gate" title="Devlog #076 - A failed sneak at the gate" icon="book-open" subtitle="October 15, 2026. The guarded gate card, a party-wide sneak roll, the chase, what surrender takes, and the priest." >}}
{{< card link="075-the-abbess-checks-your-wounds" title="Devlog #075 - The abbess checks your wounds" icon="book-open" subtitle="October 15, 2026. A healing request at the Kloster reads the whole party's Strength and Virtue before the abbess answers." >}}
{{< /cards >}}

### September 2026

{{< cards >}}
{{< card link="073-when-the-rulebook-and-the-code-disagree" title="Devlog #073 - When the rulebook and the code disagree" icon="book-open" subtitle="September 23, 2026. Original combat arithmetic differs from several printed rules for armour, tactics, and damage." >}}
{{< card link="074-what-darklands-means-by-difficulty" title="Devlog #074 - What Darklands means by difficulty" icon="book-open" subtitle="September 23, 2026. The original code links difficulty to withheld advice, enemy assessments, skill gains, fame rewards, and save metadata." >}}
{{< card link="072-the-battlefield-starts-moving" title="Devlog #072 - The battlefield starts moving" icon="book-open" subtitle="September 16, 2026. Real gameplay footage: movement orders, arrows, melee recovery, and the first falling guard." >}}
{{< card link="071-before-the-battlefield-appears" title="Devlog #071 - Before the battlefield appears" icon="book-open" subtitle="September 11, 2026. From attacking the city guards to the preparations behind the first combat frame." >}}
{{< card link="070-one-hour-several-hidden-decisions" title="Devlog #070 - One hour, several hidden decisions" icon="book-open" subtitle="September 8, 2026. Why reproducing the clock is not enough to reproduce the game." >}}
{{< card link="069-behind-the-sanctuary-door" title="Devlog #069 - Behind the sanctuary door" icon="book-open" subtitle="September 7, 2026. Waiting for daylight, negotiating with the guards, and finding a way out." >}}
{{< card link="068-a-sword-blow-checked-against-the-original" title="Devlog #068 - A sword blow, checked against the original" icon="book-open" subtitle="September 5, 2026. Plausible combat numbers are not enough. The original instructions give us something stricter to compare." >}}
{{< /cards >}}

### August 2026

{{< cards >}}
{{< card link="067-the-price-of-recovery" title="Devlog #067 - The price of recovery" icon="book-open" subtitle="August 31, 2026. Paid care, charity, and the original rules behind both." >}}
{{< card link="066-events-darklands-hidden-scheduler" title="Devlog #066 - Events: Darklands' Hidden Scheduler" icon="book-open" subtitle="August 20, 2026. Darklands' event system is a persistent 300-record scheduler governing delayed consequences, city conditions, temporary modifiers, quests, training, alchemy, recruitment, and maintenance callbacks." >}}
{{< card link="065-the-words-can-change-the-choices-cannot" title="Devlog #065 - The Words Can Change, the Choices Cannot" icon="book-open" subtitle="August 20, 2026. Stable text identities, pre-layout message plans, and a separate display layout prepare Darklands for future translations without allowing localized wording or geometry to alter gameplay." >}}
{{< card link="064-one-game-two-ways-to-see-it" title="Devlog #064 - One Game, Two Ways to See It" icon="book-open" subtitle="August 19, 2026. Darklands now has a permanent Classic presenter, resolution-independent SDL output, and a first Enhanced Faithful path combining restored 1920×1080 art with the original interactive UI." >}}
{{< card link="063-more-pixels-the-same-painting" title="Devlog #063 - More Pixels, the Same Painting" icon="book-open" subtitle="August 17, 2026. High-resolution PIC prototypes preserve Darklands’ original watercolor compositions while exploring spring/summer, autumn, and winter variants." >}}
{{< card link="062-the-street-only-thirty-two-cities-have" title="Devlog #062 - The Street Only Thirty-Two Cities Have" icon="book-open" subtitle="August 17, 2026. Street of the Blacksmiths appears in only 32 of 92 city records, then selects a direct merchant or one of two larger street controllers." >}}
{{< card link="061-the-road-darklands-refuses-to-show" title="Devlog #061 - The Road Darklands Refuses to Show" icon="book-open" subtitle="August 16, 2026. Soldier's Road is hidden by the ordinary owner, but a forced publication proves its cards, Arms Outfitter, two-hour cost, and return loop." >}}
{{< card link="060-four-night-gates-with-no-caller" title="Devlog #060 - Four Night Gates With No Caller" icon="book-open" subtitle="August 15, 2026. The wall route now reaches the original gate controller, while four authentic nighttime gate cards remain callerless in version 4.83.07." >}}
{{< card link="059-a-quest-falls-out-of-a-shopping-trip" title="Devlog #059 - A Quest Falls Out of a Shopping Trip" icon="book-open" subtitle="August 13, 2026. Leaving a Goods Merchant can seed a persistent event, generate a person and places, and enter the ten-owner MCGUF12 job controller." >}}
{{< card link="058-when-faithfulness-includes-bugs" title="Devlog #058 - When Faithfulness Includes Bugs" icon="book-open" subtitle="August 13, 2026. Two byte-confirmed merchant defects led to a versioned bug catalogue and explicit compatibility policies above the faithful COAB layer." >}}
{{< card link="057-the-shop-is-a-controller" title="Devlog #057 - The Shop Is a Controller" icon="book-open" subtitle="August 13, 2026. The Goods Merchant now has generated stock, exact prices, scrolling lists, selection, purchase, sale, barter targeting, and keyboard commands." >}}
{{< card link="056-from-the-city-guard-to-a-cell" title="Devlog #056 - From the City Guard to a Cell" icon="book-open" subtitle="August 13, 2026. CHALL00, surrender, DUNGE00, and the priest visit now form an evidence-backed gameplay corridor with explicit combat and magistrate boundaries." >}}
{{< card link="055-the-river-is-a-road" title="Devlog #055 - The River Is a Road" icon="book-open" subtitle="August 13, 2026. Boat travel now uses original fares, two ordered time advances, city-data replacement, arrival choices, and generic onward voyages." >}}
{{< card link="054-twelve-more-pieces-one-smaller-mystery" title="Devlog #054 - Twelve More Pieces, One Smaller Mystery" icon="book-open" subtitle="August 12, 2026. Combat now has twenty-seven certified raw owners, and three new dependency closures have narrowed the next blocked parent without inventing gameplay semantics." >}}
{{< card link="053-how-darklands-finds-a-place-to-stand" title="Devlog #053 - How Darklands Finds a Place to Stand" icon="book-open" subtitle="August 12, 2026. The complete placement corridor now preserves its sixteen-word mask, geometry chain, inherited stack state, exact RNG retries, and final battlefield writes." >}}
{{< card link="052-fifteen-pieces-of-combat" title="Devlog #052 - Fifteen Pieces of Combat" icon="book-open" subtitle="August 11, 2026. Fifteen original combat procedures now execute as byte-certified raw C# owners, while the missing orchestration remains an explicit boundary." >}}
{{< card link="051-combat-is-a-pipeline" title="Devlog #051 - Combat Is a Pipeline" icon="book-open" subtitle="August 11, 2026. The generic entry, three generation families, prepared 40×40 battlefield, placement search, and raw result protocol are now mapped from the original bytes." >}}
{{< card link="050-hidden-cards-in-the-city-machine" title="Devlog #050 - Hidden Cards in the City Machine" icon="book-open" subtitle="August 9, 2026. Main Street and the side streets now execute their original optional entry cards, event guards, retained pictures, disabled rows, and redispatch paths." >}}
{{< card link="049-seven-ways-out-of-an-ambush" title="Devlog #049 - Seven Ways Out of an Ambush" icon="book-open" subtitle="August 9, 2026. The CITYT00 ambush now exercises real prayer, potions, arms, grovelling, fleeing, inventory loss, time, RNG, and explicit combat boundaries." >}}
{{< card link="048-the-popup-is-part-of-the-game" title="Devlog #048 - The Popup Is Part of the Game" icon="book-open" subtitle="August 9, 2026. Hover-driven saint and potion popups, party-derived candidates, shared prayer, and character-sheet integration are reconstructed from the original owners." >}}
{{< card link="047-a-city-beyond-menus" title="Devlog #047 - A City Beyond Menus" icon="book-open" subtitle="August 6, 2026. Character sheets, saints, church services, marketplaces, and the council hall now emerge from certified original owners and real resources." >}}
{{< card link="046-main-street-opens-up" title="Devlog #046 - Main Street Opens Up" icon="book-open" subtitle="August 4, 2026. Main Street now branches into day and night streets, groves, markets, docks, churches, and returning city loops through the original state graph." >}}
{{< card link="045-the-msg-machine-revealed" title="Devlog #045 - The MSG Machine Revealed" icon="book-open" subtitle="August 3, 2026. The shared owner-publication, layout, input, callback, action, and redispatch mechanism is now understood well enough to drive clean C# gameplay." >}}
{{< card link="044-when-evidence-became-reusable" title="Devlog #044 - When Evidence Became Reusable" icon="book-open" subtitle="August 3, 2026. Darklays can now index current MSG evidence, match exact helper contracts, and promote ordinary selected paths without reopening known cones." >}}
{{< card link="043-a-state-atlas-for-darklands" title="Devlog #043 - A State Atlas for Darklands" icon="book-open" subtitle="August 2, 2026. The complete 366-entry raw-state vector is now a research atlas linking states, wrappers, overlay records, owners, and certified transitions." >}}
{{< /cards >}}

### July 2026

{{< cards >}}
{{< card link="042-the-first-real-city-loop" title="Devlog #042 - The First Real City Loop" icon="book-open" subtitle="July 28, 2026. Quickstart now continues into a real city-navigation corridor that works across all 90 starting cities and reaches Main Street through the original game states." >}}
{{< card link="041-reconstructing-quickstart" title="Devlog #041 - Reconstructing Quickstart" icon="book-open" subtitle="July 28, 2026. Pressing Q now loads the original default party, chooses a starting city and time, presents the PARTY02 sequence, and reaches the first real decision." >}}
{{< card link="040-from-power-on-to-the-main-menu" title="Devlog #040 - From Power-On to the Main Menu" icon="book-open" subtitle="July 28, 2026. The reconstructed engine now follows Darklands from its opening banner, through the complete synchronized introduction, to the real start screen." >}}
{{< card link="039-one-hour-through-the-city" title="Devlog #039 - One Hour Through the City" icon="book-open" subtitle="July 19, 2026. One click in the city square now follows the original clock, row handler, state dispatcher, overlay resolver, city-north owner, and office notice before returning to the city." >}}
{{< card link="038-from-msgfiles-to-a-clickable-screen" title="Devlog #038 - From MSGFILES to a Clickable Screen" icon="book-open" subtitle="July 19, 2026. A Darklands city screen now travels through the original loading, text, token, layout, presentation, acknowledgement, and input machinery." >}}
{{< card link="037-building-darklays" title="Devlog #037 - Building Darklays" icon="book-open" subtitle="July 19, 2026. Darklays reconnects the executable on disk, the code running in DOSBox, analysis in Ghidra and Reko, and the C# reconstruction." >}}
{{< /cards >}}

### June 2026

{{< cards >}}
{{< card link="036-the-city-is-a-menu-machine" title="Devlog #036 - The City Is a Menu Machine" icon="book-open" subtitle="June 17, 2026. City navigation is not a route table after all: it is one client of Darklands' shared MSG menu machine, with owner routines, status rules, side effects, random gates, services, and clean C# execution boundaries." >}}
{{< card link="035-city-navigation-is-becoming-a-contract" title="Devlog #035 - City Navigation Is Becoming a Contract" icon="book-open" subtitle="June 4, 2026. The city is no longer a menu-shaped mystery: it is a state machine of owner routines, row-status producers, selected-row handlers, service boundaries, day/night routing, and explicit stop signs." >}}
{{< /cards >}}

### May 2026

{{< cards >}}
{{< card link="034-one-engine-any-frontend" title="Devlog #034 - One Engine, Any Frontend" icon="book-open" subtitle="May 8, 2026. The restoration project now has a formal host interface: six contracts a frontend must implement, and a Core that does not care which one it is talking to. This is what makes research and implementation run in parallel." >}}
{{< card link="033-the-long-game-of-faithful-reimplementation" title="Devlog #033 - The Long Game of Faithful Reimplementation" icon="book-open" subtitle="May 6, 2026. There is a faster way to build this. The project has chosen the slower one on purpose — and this devlog explains the disassemble-first discipline that keeps the ledger honest." >}}
{{< card link="032-the-game-is-its-data" title="Devlog #032 - The Game Is Its Data" icon="book-open" subtitle="May 4, 2026. Every file format the original game touches is an implicit specification. Five of them decoded this month: the startup tile container, the event queue, location records, the save format, and the music cue system." >}}
{{< /cards >}}

### April 2026

{{< cards >}}
{{< card link="031-building-from-the-inside-out" title="Devlog #031 - Building from the Inside Out" icon="book-open" subtitle="April 28, 2026. Darklands.Engine exists now. Not a remake, not an emulator: a host-neutral reconstruction of what the original game actually did, with every gap labeled and every confirmed fact backed by observation." >}}
{{< card link="030-the-start-screen-complete" title="Devlog #030 - The Start Screen, Complete" icon="book-open" subtitle="April 27, 2026. The 2649 controller fully mapped: BIOS keyboard polling, confirmed Q/C/T dispatch, a fourth button that never fires in v483.07, eight bytes of sound config, and the voice that says 'Welcome to Darklands'." >}}
{{< card link="029-digging-up-overlays" title="Devlog #029 - Digging Up Overlays" icon="book-open" subtitle="April 26, 2026. 137 overlay resolver records decoded from DARKLAND.EXE. A trace-bridge tool materializes live overlays in Ghidra. First major find: the party creation screen, command table confirmed against a real screenshot." >}}
{{< card link="028-the-pan-format-decoded" title="Devlog #028 - The PAN format, decoded." icon="book-open" subtitle="April 24, 2026. OPENING8.PAN decoded byte-for-byte against live DOSBox playback. The model holds across all 15 PAN files and 2,068 frame records in the corpus." >}}
{{< card link="027-how-darklands-builds-its-text" title="Devlog #027 - How Darklands Builds Its Text" icon="book-open" subtitle="April 23, 2026. The $-token pipeline traced end to end: the recursive scanner, the pronoun grammar bundle, the template engine, and the Create New World screen owner at 0xD444." >}}
{{< card link="026-comparing-the-german-and-english-versions" title="Devlog #026 - What comparing the English and German editions actually bought us" icon="sparkles" subtitle="April 21, 2026. What the German Edition Revealed About Darklands’ Data, Tokens, and Runtime Structures." >}}
{{< card link="025-dark-the-data-workbench" title="Devlog #025 - DARK: A Workbench for Darklands Data" icon="sparkles" subtitle="April 20, 2026. All the format RE knowledge in one tool: DARK (Darklands Authoring & Resource Kit) lets you browse, inspect, and edit save games, enemies, cities, items, dialog trees, images, fonts, and archives." >}}
{{< card link="024-the-intros-hidden-layer" title="Devlog #024 - The Intro's Hidden Layer" icon="book-open" subtitle="April 19, 2026. The animated birds and gargoyle in OPENING2 use a second pipeline: RTLink resolver dispatch mid-playback, reverse-walk 6-byte descriptors, and a live overlay dump of the intro scheduler's state." >}}
{{< card link="023-mapping-the-battleground" title="Devlog #023 - Mapping the Battleground" icon="book-open" subtitle="April 18, 2026. The BC archive decoded: 65 entries, seven combat tile families, the 33×33 IMAPS encounter grid, and a hidden string bank at EXE offset 0x17F670 that names every battle environment." >}}
{{< card link="022-inside-the-pan-format" title="Devlog #022 - Inside the PAN Format" icon="book-open" subtitle="April 17, 2026. Darklands' intro presentation format reverse engineered: DRLE compression, a confirmed blit bytecode grammar, a palette/fade pipeline, and the exact overlay family that plays it all." >}}
{{< card link="021-boot-sequence-decoded" title="Devlog #021 - The Boot Sequence Decoded" icon="book-open" subtitle="April 16, 2026. From blank screen to game: BANNER.DAT, CONFIG.DRK, sound driver selection, the memory check stage, mgraphic.exe, and COMMONSP.IMG — the full Darklands startup chain mapped." >}}
{{< card link="020-the-sound-of-1992" title="Devlog #020 - The Sound of 1992" icon="book-open" subtitle="April 15, 2026. The .DGT audio format decoded: headerless unsigned 8-bit PCM, mono, 8000 Hz. One ffmpeg command away from a playable WAV. The opening sequence has audio again." >}}
{{< card link="019-the-loader-unmasked" title="Devlog #019 - The Loader Unmasked" icon="book-open" subtitle="April 14, 2026. The Darklands runtime loader is fully characterised: not INT 3Fh, not appended MZ overlays, not standard RTLink — a custom segmented loader with resolver records, source descriptors, and chained dispatch." >}}
{{< card link="018-create-new-world-full-coverage" title="Devlog #018 - Create New World: Full Coverage" icon="book-open" subtitle="April 13, 2026. The third and widest runtime dump closes the tail that used to escape the window. A full seven-anchor structure map now covers the function from entry guard to slot activation." >}}
{{< card link="017-tracing-the-story-continues" title="Devlog #017 - Tracing The Story Continues" icon="book-open" subtitle="April 11, 2026. Four overlay families identified on the load/save screen. The full Down Arrow navigation path decoded — none of it explained by the Create New World loader machinery." >}}
{{< card link="016-the-world-slot-machine" title="Devlog #016 - The World Slot Machine" icon="book-open" subtitle="April 12, 2026. A wide runtime dump of the 1C85 overlay materialized the Create New World slot-commit function. Four-slot scan, a 24-byte template, and the same table bases as Add to Party." >}}
{{< card link="015-the-party-writer-has-roommates" title="Devlog #015 - The Party Writer Has Roommates" icon="book-open" subtitle="April 12, 2026. The add-to-party writer is one case in a large selector-dispatch worker with five confirmed cases. RTLink revalidates its stub window on every dispatch." >}}
{{< card link="014-the-debugger-gets-a-real-debugger" title="Devlog #014 - The Debugger Gets a Real Debugger" icon="book-open" subtitle="April 12, 2026. One flag breaks all trusted breakpoints. Staged launch isolation, native stepping and disassembly, transport recovery, and a rebuilt DOSBox-X binary." >}}
{{< card link="013-anatomy-of-the-loader" title="Devlog #013 - Anatomy of the Custom Code Loader" icon="book-open" subtitle="April 10, 2026. Instruction-level tracing reveals a custom record-driven loader: two modes, a decoded 18-byte record format, and a fully verified relocation pass." >}}
{{< card link="012-catching-the-party-writer" title="Devlog #012 - Catching the Party Writer in the Act" icon="book-open" subtitle="April 10, 2026. A wrong hypothesis, five empty breakpoint sessions, a new emulator backend, and the exact instruction that adds a character to the party, caught live in memory." >}}
{{< card link="011-the-reverse-engineering-lab-gets-a-cockpit" title="Devlog #011 - The Reverse-Engineering Lab Gets a Cockpit" icon="sparkles" subtitle="April 6, 2026, Claude/Codex switching, artifact-driven handoffs, a guided DOSBox-X runtime cockpit, and a Codex coach that turns hybrid debugging into a repeatable workflow." >}}
{{< card link="010-the-dispatch-table-skeleton" title="Devlog #010 - Reading the State Machine's Skeleton" icon="book-open" subtitle="April 4, 2026, The full 99-entry state dispatch table captured at runtime. 98 RTLink trampolines, one anomalous resident handler for the world map, and the protocol that made it possible." >}}
{{< card link="009-bss-menu-and-the-travel-flag" title="Devlog #009 - BSS, Menus, and the Flag That Wasn't What We Thought" icon="book-open" subtitle="April 4, 2026, A misread global turns out to be the best static lead yet for the travelling-map state. Plus: BSS boundary confirmed and the menu system fully mapped." >}}
{{< card link="008-world-map-first-contact" title="Devlog #008 - The Runtime Side Starts to Click" icon="book-open" subtitle="April 3, 2026, The custom DOSBox-X workflow matures into a real collaboration layer: agent, emulator, and human pilot each doing what they do best." >}}
{{< card link="007-character-data-area-and-deeper-globals" title="Devlog #007 - A Pointer to the Character Data" icon="book-open" subtitle="April 2, 2026, Memory pool fully mapped, all status icon values decoded, and a far pointer found that may lead directly to the full character struct." >}}
{{< card link="006-corrections-and-character-layout" title="Devlog #006 - When the AI Catches Its Own Mistakes" icon="book-open" subtitle="April 2, 2026, A major misidentification corrected: crt_fdopen != party_add_member. Character hot-slot array mapped at 0x9C00." >}}
{{< card link="005-inside-the-game-loop" title="Devlog #005 - Inside the Game Loop" icon="book-open" subtitle="April 1, 2026, Dispatch table confirmed at the instruction level. Entity memory layout, RNG, LZW sprite pipeline, dynamic INT builder." >}}
{{< /cards >}}

### March 2026

{{< cards >}}
{{< card link="004-phase2-game-logic" title="Devlog #004 - Into the Game Logic" icon="book-open" subtitle="March 25, 2026, Phase 2 begins. State machine deep dive, character struct in memory, the 19 skills, save/load search strategy." >}}
{{< card link="003-the-knowledge-base" title="Devlog #003 - The Knowledge Base" icon="book-open" subtitle="March 20, 2026, Community researchers documented Darklands file formats in the mid-2000s. We found it, verified it, built on it." >}}
{{< card link="002-phase1-naming-the-map" title="Devlog #002 - Naming the Map" icon="book-open" subtitle="March 15, 2026, 382 of 388 functions named. RTLink overlays, Borland CRT, graphics pipeline, resource system, all mapped." >}}
{{< card link="001-why-this-project" title="Devlog #001 - Why Are We Doing This?" icon="book-open" subtitle="March 10, 2026 · Why I returned to Darklands in 2026 and what I hoped a native engine could make possible." >}}
{{< /cards >}}
