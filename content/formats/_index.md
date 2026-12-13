---
title: File Formats
weight: 1
toc: false
width: wide
cascade:
  type: docs
  toc: false
  width: wide
---

How the files of Darklands are laid out, byte by byte: the world data, the pictures and sounds, the saves and the program itself. These pages are for modders, tool makers and anyone curious about how a 1992 game is put together.

They draw on two kinds of work. The first is the community's: above all the format notes kept on [Wendigo's Darklands repository](https://github.com/vvendigo/Darklands) ([wendigo.online-siesta.com/darklands](https://wendigo.online-siesta.com/darklands/)), first assembled by Merle, Quadko (Joel McIntyre) and others. The second is the study of the original program, `DARKLAND.EXE`, which shows exactly how the game reads each file: the research of the Darklands Restoration Project, which Walpurgis is built and checked against. Each page cites its sources. For the game itself, its rules, items, places and lore, [darklands.net](http://www.darklands.net) by Matt Wirkkala remains the community's reference.

<div class="dlfm-legend"><span class="dlfm-key"><span class="drp-status high">Documented</span> every field is known</span> <span class="dlfm-key"><span class="drp-status partial">Partial</span> a few bytes still unnamed</span> <span class="dlfm-key"><span class="drp-status ref">Reference</span> notes on a program</span></div>

<div class="dlfm-groups">
<section class="dlfm-group">
  <h3>World data</h3>
  <p>Cities, places, items, enemies, saints and formulae: the game's world as it ships on disk.</p>
  <ul>
    <li><a href="world-data/cities/">Cities</a><span class="drp-status partial">Partial</span></li>
    <li><a href="world-data/locations/">Locations</a><span class="drp-status partial">Partial</span></li>
    <li><a href="world-data/city-descriptions/">City descriptions</a><span class="drp-status partial">Partial</span></li>
    <li><a href="world-data/items/">Items</a><span class="drp-status partial">Partial</span></li>
    <li><a href="world-data/enemies/">Enemies</a><span class="drp-status partial">Partial</span></li>
    <li><a href="world-data/saints/">Saints</a><span class="drp-status high">Documented</span></li>
    <li><a href="world-data/alchemy/">Alchemy</a><span class="drp-status high">Documented</span></li>
    <li><a href="world-data/cfile-dat/">Battle loot work file</a><span class="drp-status high">Documented</span></li>
  </ul>
</section>
<section class="dlfm-group">
  <h3>Pictures and fonts</h3>
  <p>Screens, sprites, palettes, the message boxes and the game's own fonts.</p>
  <ul>
    <li><a href="graphics/pic-files/">PIC images</a><span class="drp-status partial">Partial</span></li>
    <li><a href="graphics/imc-files/">IMC sprites</a><span class="drp-status partial">Partial</span></li>
    <li><a href="graphics/commonsp-img/">Common sprites</a><span class="drp-status partial">Partial</span></li>
    <li><a href="graphics/enemy-palettes/">Enemy palettes</a><span class="drp-status high">Documented</span></li>
    <li><a href="graphics/font-sets/">Font sets</a><span class="drp-status partial">Partial</span></li>
    <li><a href="graphics/msg-files/">Message files</a><span class="drp-status partial">Partial</span></li>
  </ul>
</section>
<section class="dlfm-group">
  <h3>Animations and sound</h3>
  <p>The opening animations, the startup banner and the digitised sounds.</p>
  <ul>
    <li><a href="presentation/pan-files/">PAN animations</a><span class="drp-status high">Documented</span></li>
    <li><a href="presentation/banner-dat/">Startup banner</a><span class="drp-status high">Documented</span></li>
    <li><a href="audio/dgt-files/">Digitised sound</a><span class="drp-status partial">Partial</span></li>
  </ul>
</section>
<section class="dlfm-group">
  <h3>Saves and the party</h3>
  <p>What a save holds, the character record, and the work files the game writes as you play.</p>
  <ul>
    <li><a href="save-file/">Save file</a><span class="drp-status partial">Partial</span></li>
    <li><a href="structs/character/">Character record</a><span class="drp-status partial">Partial</span></li>
    <li><a href="temporary/cache-tmp/">Inn cache</a><span class="drp-status partial">Partial</span></li>
    <li><a href="temporary/locs-tmp/">Location cache</a><span class="drp-status partial">Partial</span></li>
    <li><a href="temporary/charactr-tmp/">Character cache</a><span class="drp-status partial">Partial</span></li>
  </ul>
</section>
<section class="dlfm-group">
  <h3>The map and the archives</h3>
  <p>The wilderness map of the Empire, and the catalogue archives most files are packed in.</p>
  <ul>
    <li><a href="wilderness-map/">Wilderness map</a><span class="drp-status partial">Partial</span></li>
    <li><a href="catalog-files/">Catalogue archives</a><span class="drp-status high">Documented</span></li>
  </ul>
</section>
<section class="dlfm-group">
  <h3>The programs</h3>
  <p>The main program and the small helper programs that came with it.</p>
  <ul>
    <li><a href="main-executable/">DARKLAND.EXE</a><span class="drp-status ref">Reference</span></li>
    <li><a href="auxiliary-executables/">Helper programs</a><span class="drp-status ref">Reference</span></li>
  </ul>
</section>
</div>

<a class="drp-bug-index-card" href="original-bugs-and-oddities/">
  <span class="drp-bug-index-kicker">The original game's behaviour</span>
  <strong>Original Bugs &amp; Oddities</strong>
  <p>Every known bug and oddity of the 1992 game: what it does, where it comes from, and how sure we are of it.</p>
  <span class="drp-bug-index-action">Open the catalogue →</span>
</a>

## All formats at a glance

<table class="drp-format-index">
<thead>
<tr>
  <th>Format</th>
  <th>Pattern</th>
  <th>Location</th>
  <th>Byte order</th>
  <th>Compression</th>
  <th>Size</th>
  <th>Status</th>
</tr>
</thead>
<tbody>

<tr class="drp-cat-sep"><td colspan="7">Archives</td></tr>
<tr>
  <td><a href="catalog-files/">Catalog Archive</a></td>
  <td><code>*.CAT</code> (incl. extensionless)</td>
  <td>Game root</td>
  <td>LE-16/32</td>
  <td>None — payloads vary</td>
  <td>Variable</td>
  <td><span class="drp-status high">Documented</span></td>
</tr>

<tr class="drp-cat-sep"><td colspan="7">Graphics</td></tr>
<tr>
  <td><a href="graphics/pic-files/">PIC Image</a></td>
  <td><code>*.PIC</code></td>
  <td><code>PICS\</code></td>
  <td>LE-16</td>
  <td>Custom RLE + encoder</td>
  <td>Variable</td>
  <td><span class="drp-status partial">Partial</span></td>
</tr>
<tr>
  <td><a href="graphics/imc-files/">IMC Sprite</a></td>
  <td><code>*.IMC</code></td>
  <td>Via CAT archives</td>
  <td>LE-16</td>
  <td>DRLE whole-file</td>
  <td>Variable</td>
  <td><span class="drp-status partial">Partial</span></td>
</tr>
<tr>
  <td><a href="graphics/font-sets/">Font Set</a></td>
  <td><code>FONTS.FNT</code>, <code>FONTS.UTL</code></td>
  <td>Game root</td>
  <td>LE-16</td>
  <td>None</td>
  <td>Variable</td>
  <td><span class="drp-status partial">Partial</span></td>
</tr>
<tr>
  <td><a href="graphics/msg-files/">Message File</a></td>
  <td><code>*.MSG</code></td>
  <td>MSGFILES CAT + loose</td>
  <td>LE-16</td>
  <td>None</td>
  <td>Variable</td>
  <td><span class="drp-status partial">Partial</span></td>
</tr>
<tr>
  <td><a href="graphics/enemy-palettes/">Enemy Palettes</a></td>
  <td><code>ENEMYPAL.DAT</code></td>
  <td>Game root</td>
  <td>LE-8</td>
  <td>None</td>
  <td>3,692 B (71 × 52)</td>
  <td><span class="drp-status high">Documented</span></td>
</tr>
<tr>
  <td><a href="graphics/commonsp-img/">Common Sprites</a></td>
  <td><code>COMMONSP.IMG</code></td>
  <td><code>DARKLAND\</code></td>
  <td>LE-16</td>
  <td>None</td>
  <td>4,078 B fixed</td>
  <td><span class="drp-status partial">Partial</span></td>
</tr>

<tr class="drp-cat-sep"><td colspan="7">Presentation</td></tr>
<tr>
  <td><a href="presentation/pan-files/">PAN Animation</a></td>
  <td><code>*.PAN</code></td>
  <td>Game root</td>
  <td>LE-16</td>
  <td>Custom LZ bitstream</td>
  <td>Variable</td>
  <td><span class="drp-status high">Documented</span></td>
</tr>
<tr>
  <td><a href="presentation/banner-dat/">Startup Banner</a></td>
  <td><code>BANNER.DAT</code></td>
  <td><code>DARKLAND\</code></td>
  <td>LE-16</td>
  <td>None</td>
  <td>1,519 B fixed</td>
  <td><span class="drp-status high">Documented</span></td>
</tr>

<tr class="drp-cat-sep"><td colspan="7">Audio</td></tr>
<tr>
  <td><a href="audio/dgt-files/">Raw PCM Audio</a></td>
  <td><code>*.DGT</code></td>
  <td>Game root</td>
  <td>—</td>
  <td>None</td>
  <td>Variable</td>
  <td><span class="drp-status partial">Partial</span></td>
</tr>

<tr class="drp-cat-sep"><td colspan="7">World Data</td></tr>
<tr>
  <td><a href="world-data/locations/">Locations</a></td>
  <td><code>DARKLAND.LOC</code></td>
  <td>Game root</td>
  <td>LE-16</td>
  <td>None</td>
  <td>24,334 B (414 × 58)</td>
  <td><span class="drp-status partial">Partial</span></td>
</tr>
<tr>
  <td><a href="world-data/cities/">Cities</a></td>
  <td><code>DARKLAND.CTY</code></td>
  <td>Game root</td>
  <td>Mixed †</td>
  <td>None</td>
  <td>57,225 B (92 × 622)</td>
  <td><span class="drp-status partial">Partial</span></td>
</tr>
<tr>
  <td><a href="world-data/city-descriptions/">City Descriptions</a></td>
  <td><code>DARKLAND.DSC</code></td>
  <td>Game root</td>
  <td>LE-16</td>
  <td>None</td>
  <td>7,361 B (92 × 80)</td>
  <td><span class="drp-status partial">Partial</span></td>
</tr>
<tr>
  <td><a href="world-data/enemies/">Enemies</a></td>
  <td><code>DARKLAND.ENM</code></td>
  <td>Game root</td>
  <td>LE-16</td>
  <td>None</td>
  <td>16,452 B (71 × 204 + 82 × 24)</td>
  <td><span class="drp-status partial">Partial</span></td>
</tr>
<tr>
  <td><a href="world-data/items/">Items</a></td>
  <td><code>DARKLAND.LST</code></td>
  <td>Game root</td>
  <td>LE-16</td>
  <td>None</td>
  <td>Variable (200 × 46 + strings)</td>
  <td><span class="drp-status partial">Partial</span></td>
</tr>
<tr>
  <td><a href="world-data/alchemy/">Alchemy</a></td>
  <td><code>DARKLAND.ALC</code></td>
  <td>Game root</td>
  <td>LE-16</td>
  <td>None</td>
  <td>6,865 B (66 × 104)</td>
  <td><span class="drp-status high">Documented</span></td>
</tr>
<tr>
  <td><a href="world-data/saints/">Saints</a></td>
  <td><code>DARKLAND.SNT</code></td>
  <td>Game root</td>
  <td>LE-16</td>
  <td>None</td>
  <td>48,961 B (136 × 360)</td>
  <td><span class="drp-status high">Documented</span></td>
</tr>
<tr>
  <td><a href="world-data/cfile-dat/">Battle Loot Work File</a></td>
  <td><code>CFILE.DAT</code></td>
  <td><code>DARKLAND\</code></td>
  <td>LE-16</td>
  <td>None</td>
  <td>Variable (n × 6)</td>
  <td><span class="drp-status high">Documented</span></td>
</tr>

<tr class="drp-cat-sep"><td colspan="7">Save &amp; Runtime</td></tr>
<tr>
  <td><a href="save-file/">Save File</a></td>
  <td><code>dksave*.sav</code></td>
  <td>Game root</td>
  <td>LE-16</td>
  <td>None</td>
  <td>Variable</td>
  <td><span class="drp-status partial">Partial</span></td>
</tr>
<tr>
  <td><a href="structs/character/">Character Record</a></td>
  <td><em>embedded in .sav</em></td>
  <td>—</td>
  <td>LE-16</td>
  <td>None</td>
  <td>554 B fixed (0x22A)</td>
  <td><span class="drp-status partial">Partial</span></td>
</tr>
<tr>
  <td><a href="temporary/cache-tmp/">Inn Cache</a></td>
  <td><code>CACHE.TMP</code></td>
  <td>Game root</td>
  <td>LE-16</td>
  <td>None</td>
  <td>Variable</td>
  <td><span class="drp-status partial">Partial</span></td>
</tr>
<tr>
  <td><a href="temporary/locs-tmp/">Location Cache</a></td>
  <td><code>LOCS.TMP</code></td>
  <td>Game root</td>
  <td>LE-16</td>
  <td>None</td>
  <td>24,336 B (mirrors LOC)</td>
  <td><span class="drp-status partial">Partial</span></td>
</tr>
<tr>
  <td><a href="temporary/charactr-tmp/">Character Cache</a></td>
  <td><code>CHARACTR.TMP</code></td>
  <td>Game root</td>
  <td>LE-16</td>
  <td>None</td>
  <td>Variable</td>
  <td><span class="drp-status partial">Partial</span></td>
</tr>

<tr class="drp-cat-sep"><td colspan="7">Map</td></tr>
<tr>
  <td><a href="wilderness-map/">Wilderness Map</a></td>
  <td><code>DARKLAND.MAP</code></td>
  <td>Game root</td>
  <td>Mixed ‡</td>
  <td>Bit-packed RLE</td>
  <td>Variable (328 × 932 tiles)</td>
  <td><span class="drp-status partial">Partial</span></td>
</tr>

<tr class="drp-cat-sep"><td colspan="7">Executables</td></tr>
<tr>
  <td><a href="main-executable/">DARKLAND.EXE</a></td>
  <td><code>DARKLAND.EXE</code></td>
  <td>Game root</td>
  <td>LE-16 (MZ)</td>
  <td>None (unpacked)</td>
  <td>~370 KB</td>
  <td><span class="drp-status ref">Reference</span></td>
</tr>
<tr>
  <td><a href="auxiliary-executables/">Auxiliary EXEs</a></td>
  <td><code>MGRAPHIC.EXE</code> etc.</td>
  <td>Game root</td>
  <td>LE-16 (MZ)</td>
  <td>None</td>
  <td>Varies</td>
  <td><span class="drp-status ref">Reference</span></td>
</tr>

</tbody>
</table>

<p style="font-size:0.8rem;color:var(--drp-muted);margin-top:0.25rem;line-height:1.65;">
† <code>DARKLAND.CTY</code>: every field is little-endian, but the <code>city_contents</code> bit table is written with its two bytes swapped.<br>
‡ <code>DARKLAND.MAP</code>: dimension words at 0x00–0x03 are big-endian; row offsets and tile data are little-endian.
</p>
