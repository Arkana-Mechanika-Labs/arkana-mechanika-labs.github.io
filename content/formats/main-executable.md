---
title: Main Executable (DARKLAND.EXE)
linkTitle: "DARKLAND.EXE"
weight: 11
---

Historical reference note for the main Darklands executable. Unlike the data-file pages in this section, this is not a stable binary format so much as a catalog of known offsets, string tables, and pointer arrays preserved from the legacy community corpus.

{{< format-meta
  ext="<code>DARKLAND.EXE</code>"
  location="Game root"
  endian="Little-endian (MZ segmented executable)"
  size="~370 KB — overlay-managed; code segments paged via EMS at runtime"
  compression="None (unpacked)"
  magic="<code>4D 5A</code> (MZ) at 0x00"
  status="ref"
  source="Wendigo — darkland.exe.xml (historical); current findings in the restoration's notes and code"
>}}

*Canonical source: `darkland.exe.xml` ([Wendigo's Darklands repo](https://github.com/vvendigo/Darklands))*

## Scope

`DARKLAND.EXE` is the main game executable. This page is a **historical cross-reference**, not the main source for current reverse-engineering conclusions.

It contains:

- segmented pointer arrays
- string tables and UI text
- lookup data for skills, attributes, names, and menu-adjacent text
- other partially decoded executable-owned tables

## Important Caveat

Because this is compiled executable code rather than a pure data file, most of the content is only meaningful alongside disassembly and runtime tracing. Current executable RE notes should take precedence over this legacy XML-derived reference when they disagree.

## Why This Page Is Kept

It is mainly a historical cross-reference, but it is still useful because it preserves:

- several large segmented-pointer tables near `0x17d0b0`
- string tables for months, occupations, reputations, skills, names, and card variables
- older offset correlations that still help map legacy community findings onto modern tracing work
- evidence for executable-owned token vocabularies used by `MSGFILES`
- a bridge between XML-derived format notes and newer executable RE notes

## Notable Preserved Tables

The XML-derived reference still records a few especially useful executable-owned data groups:

- segmented pointer arrays around `0x17d0b0`, `0x17eb18`, and `0x18a60f`
- string tables near `0x1872d0` through `0x189a43` for months, copy-protection words, occupations, reputations, names, skills, jobs, and card variables
- historical lookup text for city/location labels, menu text, and character-generation content

## Variable Tokens And Localization Notes

One of the most useful surviving tables is the executable variable-name list used by message cards.

The shipped `MSGFILES` make live use of many city/runtime variables from this table, including:

- `ChosenOneName`
- `PlaceName`
- `citySquare`
- `councilHall`
- `cityBarracks`
- `marketplace`
- `fortress`
- `pawnshop`
- `hospital`
- `poorhouse`
- `slum`
- `monastery`
- `cathedral`
- `cityChurch`

Some variables are listed in the executable but are not referenced by shipped English or German `MSGFILES` payloads:

- `imperialMint`
- `CityLocation`
- `whorehouse`
- `warehouse`
- `docks`

That matters for interpreting some `DARKLAND.CTY` landmark slots: the program's text-variable code reads `imperialMint` from the rare mint-name slot (`+0x18E`) of the city record (and `cityBarracks` from the gate/tower slot), even though shipped message cards do not exercise the `imperialMint` token.

The German executable also appends additional grammar-sensitive variable tokens not present in the English one:

- `his1..his6`
- `His1..His6`
- `him1`
- `him2`
- `Him1`
- `CON`

These are actively used by shipped German `MSGFILES` and support localized grammatical substitution in card text.

## Merged-Note Status

The imported file-format note is treated as historical data-format documentation only. For current reverse-engineering conclusions, the restoration's own notes on the executable and its reimplementation take precedence.

## Confidence

Medium-high. This page is a pointer to the preserved community reference, not a complete executable RE substitute.
