---
title: "Version 3.0, Checked"
description: "The darklands.net FAQ v3.0, section by section, against what Darklands 483.07 actually does."
weight: 8
draft: false
toc: true
width: normal
aliases:
  - /classic-faq/
---

This chapter of version 4.0 keeps the record of what was checked: every claim of version 3.0 that the game's program corrects or makes more precise, section by section. The corrected answers are in the chapters of this edition; this page shows where version 3.0 and the game part ways.

The [Darklands FAQ v3.0](http://www.darklands.net/faq/faq.shtml) by C. Michel Boucher, Fred Farzanegan, Dennis Ahr and Alexander von Lünen, edited by Myles Q. Martinez, has been the players' guide to Darklands since 1996. Its authors worked from play, the manual and the hint book. The restoration has the rules of the original program itself, so the FAQ's claims can now be checked against them.

Each entry names the FAQ section, quotes the passage of version 3.0 it checks, then gives what the game does. The full FAQ is on [darklands.net](http://www.darklands.net/faq/faq.shtml) if you want the surrounding text. About 250 claims were checked. Most of the FAQ is right; the entries here are the ones where the game differs, or where the rule turns out to be more precise than play could show.

- **Wrong**: the game does something else.
- **More precisely**: right in spirit; here is the exact rule.
- **Not in the game**: no rule of the program does this.

All figures are those of version 483.07. Where a figure comes from an original bug, the [Bugs & Oddities](/formats/original-bugs-and-oddities/) page lists it.

## 2 Technical assistance

### 2.1 Saving in battle

> **Version 3.0:** “…there must be no living enemies on the current floor or level. … The only battlefields that allow saves are the largest: the various mines, the Templar's fortress monastery, and Baphomet's Citadel of the Apocalypse.”

**More precisely.** The rule is: Save Game is offered on a battlefield the game keeps between visits, when the party is not in real combat (no enemy has noticed you yet, or the last one is down). The mines, the Templar fortress, tombs and crypts, and Baphomet's citadel qualify. Castle and keep fights never do.

### 2.1 Loading from inside the game

> **Version 3.0:** “Beware that once you commit to loading a game while playing, you MUST select a game to load. You cannot escape back to the game you were playing.”

**More precisely.** You can still answer No to *Loading is irreversable. Proceed?* After Yes, the party and the event log are already cleared before the load screen opens, so pressing Esc there carries on with an empty party. Pick a saved game instead. This is an original bug.

### 2.1 No specific ending

> **Version 3.0:** “DARKLANDS has no specific ending -- you can play forever.”

**Wrong.** There is an ending. Refusing Baphomet's seventh offer at the Gate of the Six Keys plays the ending film and gives 200 fame (133 on Basic, 300 on Expert). The party then wakes at the nearest city's inn and the game goes on.

### 2.1 Fame

> **Version 3.0:** “…we expect that moderately successful parties will achieve fame in the low hundreds, while very successful ones will reach the high hundreds.”

**More precisely.** The Party Information screen names your fame in steps of 50, from *Unknown* up to *Legendary Heroes* at 500 or more.

### 2.1 "Freiburg B"

> **Version 3.0:** “Freiburg im Breisgau is misspelled ‘Freiberg im Breisgau’ on the map. It is spelled correctly in the game, and abbreviated to ‘Freiburg B’ for greater clarity.”

**Wrong.** The game never writes "Freiburg". Both towns are "Freiberg" in the game's own data, the one in the Breisgau with the full name "Freiberg-im-Breisgau". Only the lord's title, Count of Freiburg, has the right spelling.

## 3 General game considerations

### 3.3 Potion quality

> **Version 3.0:** “Potions bought in cities have a quality of 25q, while self-made can have 35q-45q!”

**More precisely.** Bought potions are quality 25. A potion you brew is 25, 35 or 45, according to which of its three formulas you used: the second formula gives 35, the third 45. The later formulas are harder to brew.

### 3.3 Buying formulas

> **Version 3.0:** “Alchemists in town will trade and sometimes sell formulas.”

**More precisely.** Because of an original bug, city alchemists only ever offer the first 22 formulas, so formulas such as Essence o'Grace are never for sale. They can still be learned elsewhere: the alchemist's formula exchange, a City Lord's reward, the forest witch, the Templars' library.

### 3.4 St. Giles of Portugal

> **Version 3.0:** “There are a couple of saints that actually are bad influences; Giles of Portugal is one I can think of. He will permanently decrease strength and endurance.”

**Wrong.** A successful prayer costs the praying character 1 point of current Strength, which rest restores, and 1 point of Virtue. In return he gives Alchemy +40 to 59, Artifice +10 to 19, Intelligence +5 to 9 and Perception +15 to 24 for a day: a saint for alchemists.

### 3.4 The saints' texts

> **Version 3.0:** “Many saints temporarily increase strength, endurance, weapons skills, armor value, perception, etc. Reading the saint's biography will advise you of the improvements.”

**More precisely.** The saints' descriptions in the game are only a rough guide. For several dozen saints the effect differs from the text: St. Giles swaps the Streetwise and Woodwise boosts, St. George improves no equipment, St. Hedwig heals nothing, and so on.

### 3.5 Chainmail

> **Version 3.0:** “Concerning armour, your best choice early on is chainmail. It's light and has very good protection capabilities.”

**Wrong.** Chainmail is not light. It weighs 23 on the body and 26 on the limbs, against 28 and 31 for plate; Cuirbouilli, at 6 and 8, is the light armour. Your burden limit is Strength + Endurance, counting only what is worn and wielded: up to half the limit Agility is full, up to the limit it is two thirds, up to one and a half times the limit one third, and beyond that 1.

### 3.7 The night watch

> **Version 3.0:** “Should you run into the night watch, pay the fines … If you don't pay the fines, you'll have to flee or fight and in either case, you'll be unable to return to that town.”

**More precisely.** The watch's fine per party member is 1 pfennig + the city's size + one pfennig for each florin in your purse, less a little at high standing. Bank or spend your florins before walking the streets at night. Fighting the watch costs 15 to 25 standing and makes the city hostile for 5 days, or 10 if your standing has fallen to −75 or below. It is not for ever.

### 3.9 Town leaders do pay

> **Version 3.0:** “Note that town leaders and Dukes in a city's fortress won't pay for the job; success only increases your local reputation…”

**Wrong.** Jerry Hagen's correction in the FAQ is right. The council hall pays the city's size × 7 florins for a commission and size × 3 for an errand. A fortress commission pays no money.

### 3.9 St. Cecilia

> **Version 3.0:** “My favorite is Cecilia, because praying to her will increase the local reputation in every city. Her only requirement is that the person praying must own a musical instrument.”

**More precisely.** Cecilia raises your standing only in the town you are in, by 20 to 59 points (with the usual chance, in percent, of 100 minus your standing there, whatever its sign), and only if the praying character carries a harp or a flute. In the open country she does nothing.

### 3.10 Hired companions

> **Version 3.0:** “The hanse or town mayor who comes with the group on a raubritter quest will always stay one year.”

**Wrong.** Neither stays a year. The Hanseatic knight stays 360 days and the village Schulz 90 days. Neither leaves when the quest ends, but the Hanse knight is dismissed when the Hanse pays you for an errand.

### 3.13 Ganging up

> **Version 3.0:** “The trick is that a fighter can only defend against ONE opponent. The others basically get free shots.”

**More precisely.** Each extra fighter in melee with the same enemy adds 10 to everyone's chance to hit him, and each fighter on him takes 10 off his own chance to hit. Concentrate your attacks.

### 3.14 Enemy weapons

> **Version 3.0:** “Dwarf: Natural Armour - Very Good; Natural Weapon - Fair [Maul (15Q)] … Skeleton: Natural Armour - Good; Natural Weapon - Good [Battle Axe (10Q)]”

**Wrong.** In the enemy table the skeleton's battle axe is quality 20, not 10, and the dwarf's maul 25, not 15. The dwarf overlord's maul is 55.

### 3.14 Citadel, room 6

> **Version 3.0:** “Room 6 (Lancers): no data (menu selection only; loss of 25% in all attributes)”

**Wrong.** The lancers cost Strength and Endurance only, not a quarter of every attribute. Single combat costs the champion half of his Strength and Endurance maximum if he wins and a quarter if he loses; a whole-party attack costs everyone a quarter on a win and a sixth on a loss; giving blood costs everyone 5 points of maximum Strength.

### 3.15 Age

> **Version 3.0:** “However, a character above the age of 40 should be designated for retirement.”

**Not in the game.** Age only matters while the character is created. In play a character ages a year at a time, and no rule lowers attributes or skills with age: there is no reason to retire at 40.

### 3.15 Retiring

> **Version 3.0:** “…remember that the retiring member will take 1/5 of the party's wealth.”

**More precisely.** Retiring a companion at the inn costs the party one fifth of its purse and one fifth of its bank notes; the money is not kept anywhere. Hired companions leave without taking anything.

## 4 Specific quests and encounters

### 4.3 The friendly alchemist

> **Version 3.0:** “If you trade with the wandering friendly alchemist, it appears that you can trade the same object indefinitely, because it never actually leaves your inventory.”

**Wrong.** His trade takes your potion and gives you a cheaper one, and what he asks for never overlaps what he offers, so the trade cannot be repeated.

### 4.5 The knight on his way to the tournament

> **Version 3.0:** “Pray to Christoph (31) or George (23), defeat the knight, and increase your reputation.”

**Wrong.** Beating him gives no fame and no standing. A race win trains Riding; either win tops your purse up to 1 florin if you have less.

### 4.6 The Dominican

> **Version 3.0:** “Outright refusal to pay results in a curse on one or more members of your party permanently losing strength.”

**More precisely.** Refusing him does not curse you by itself. The curse falls if you walk away while he chants, if a prayer against it fails, or if you lose the fight. It hits every member: each loses (100 − Virtue) / 14 + 1 Strength and Endurance, half of that from the maximum, and Divine Favour.

### 4.6 Bishops and noblemen

> **Version 3.0:** “Never attempt to kill them! Not only will this decrease your virtue level, it will decrease your local reputation…”

**More precisely.** Fighting a bishop's guard costs every member 2 Virtue and 25 Divine Favour, whatever the outcome; fighting a nobleman's guard costs no Virtue. On a win, the nearest city's standing drops by 10 to 19 for the bishop and 20 to 29 for the nobleman.

### 4.13 The Wild Hunt

> **Version 3.0:** “…Wild Hunts have never been known to be turned back. Hell's hunter and their hounds will not be denied their game.”

**Wrong.** It can be stopped. Once a member knows the saint the Holzfrau names, a line lets you call on that saint, which ends the Hunt without a roll. It is not gone for good: a later event can raise it again, with a new saint.

### 4.14 Victory at the High Sabbat

> **Version 3.0:** “After defeating the witches, you've won. Virtue will be increased by one or two for every character of your party.”

**Wrong.** Every member gains 3 Virtue, not 1 or 2. Divine Favour is restored to the maximum, the party gains 25 fame, and the nearest city's standing rises by 25 to 49.

### 4.16 Entering Baphomet's castle

> **Version 3.0:** “You will not be able to enter unless you have closed down the Fortress Monastery and broken the second seal.”

**Wrong.** You do not need both seals. The gate checks for the first seal broken, and either the High Sabbat victory or the demon prince's scene in the Templar monastery breaks it.

## 5 Miscellaneous tidbits

### 5.1 Horses

> **Version 3.0:** “Superb horses increase the travel speed of the party.”

**Wrong.** Horses do not make you travel faster: time on the map depends on the terrain alone. The original works out whether the whole party is mounted and never uses the result, so the speed bonus the hint book describes was never connected. Horses are bought from the stablemaster at a city inn.

### 5.1 Outrunning on horseback

> **Version 3.0:** “With horses, you have the option to make an attempt to outrun boars, wolves and the Wild Hunt. … Nor did I find out if a fast or a superb horse increases your chance of success proportionally.”

**More precisely.** The "ride away" lines appear only when every member present is fit and has a mount; a mule counts. Against boars the chance shown is always 1%, and the real one about 2%. Against wolves it is the worst Riding skill in the party. The horse's quality never counts: the original reads the wrong item flags.

### 5.1 A rope in the peat bog

> **Version 3.0:** “A rope is of use for … dragging a companion out of the quicksand when travelling through a bog.”

**More precisely.** Throwing a rope to a sinking companion pulls with the party's average Agility plus three times its average Strength, less what the victim carries; pulling by hand counts Strength twice. But the line is not unlocked by a rope. Because of an original bug, it is offered when someone carries a polearm, a bow or metal armour, and a rope alone does not unlock it.

### 5.1 Rope, grappling hook and boar's tusk

> **Version 3.0:** “A rope is of use for leaving a town by the city wall, entering a cave on top of a mountain, getting yourself out of the pit in the mines … I believe a grappling hook supports most of these purposes as well.” And of the tusk: “I remember it being for good luck and only the leader needed it (one only).”

**Not in the game.** The pit in the mines has no rope option. No card ever uses the grappling hook: the city walls, cliffs and rafts all ask for the Rope. The boar's tusk is given to the leader and read by nothing.

### 5.2 Relics

> **Version 3.0:** “…each donation transfers 30 points or so to improve your local reputation. It would appear that a donation of more than one relic per day does not, however, grant more increases.”

**More precisely.** There is no limit of one donation a day. Each relic donated at a cathedral is its own roll, with a chance, in percent, of 101 minus your standing there (whatever its sign) of raising that standing by 30. Each donation also restores every member's Divine Favour to the maximum. Catherine's Pain is a usable poniard of quality 85. No relic can be sold.

### 5.5 Cathedrals and universities

> **Version 3.0:** “Note that cities not listed here have neither a Cathedral nor a University.”

**Wrong.** The lists are incomplete. 48 cities have a cathedral: Aachen, Augsburg, Bamberg, Basel, Brandenburg, Braunschweig, Breslau, Bremen, Brünn, Danzig, Dresden, Erfurt, Flensburg, Frankfurt am Main, Frankfurt an der Oder, both Freibergs, Goslar, Graz, Hamburg, Köln, Konstanz, Leipzig, Lübeck, Luxemburg, Magdeburg, Mainz, München, Münster, Osnabrück, Paderborn, Prag, Pressburg, Regensburg, Salzburg, Schleswig, Soest, Speyer, Strassburg, Stuttgart, Thorn, Trier, Ulm, Wien, Worms, Würzburg, Xanten and Zürich. 13 have a university: Basel, Erfurt, both Freibergs, Heidelberg, Köln, Leipzig, Nürnberg, Prag, Pressburg, Rostock, Wien and Würzburg. Wittenberg names a university but has none.

### 5.6 A castle lord's nature

> **Version 3.0:** “Using Roch and Reinold or other saintly combinations, the party can discern whether or not the ruler is a good man or an evil man and then sneak into the castle if he is evil.”

**Wrong.** St. Roch and St. Reinold do not reveal it. At the castle on the knoll, St. Gabriel, St. Hildegard or St. Isidore gives a vision of the lord. Whether a lord is cruel or just is fixed for the whole game.

## 6 Summary of the hint book

### Wealthy urban childhood

> **Version 3.0**, in its table of the hint book's childhoods, gives the Wealthy Urban childhood Endurance −1, Perception +1, Intelligence +1 and no Charisma.

**Wrong.** It gives Perception +2, Intelligence +1 and Charisma +1, and no change to Endurance. The experience and skill figures in the hint book's table are right.

### The Preceptor's sword

> **Version 3.0:** “The Preceptor also carries one of the most powerful weapons in the game. Unfortunately, over half of it's quality comes from satanic attributes unavailable to you (if captured it is 45q).”

**Wrong.** The Templar fights with a two-handed sword of quality 99 and leaves one of quality 55, not 45.

### St. Peter

> **Version 3.0:** “St. Peter [53v, 25-75df, 55%]…”

**Wrong.** His minimum Virtue is 58, not 53. The 25 to 75 Divine Favour and the base chance of 55 are right.
