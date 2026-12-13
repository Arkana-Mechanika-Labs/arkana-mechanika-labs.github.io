---
title: Cities (DARKLAND.CTY)
linkTitle: "Cities"
weight: 6
---

City-specific data: names for every location within each city, coordinates, dock connections, building inventory, and shop quality ratings. Non-city locations are in `DARKLAND.LOC`.

{{< format-meta
  ext="<code>DARKLAND.CTY</code>"
  location="Game root"
  endian="Little-endian throughout (the <code>city_contents</code> bit table is written with its two bytes swapped; see the byte-order note)"
  size="57,225 B — 1-byte count (92) + 92 × 622-byte city records"
  compression="None"
  magic="None — num_cities byte = 0x5C at 0x00"
  status="partial"
  source="Wendigo — darkland.cty.xml; partially correlated with in-game city content"
>}}

{{< format-caution >}}
**Partial.** The two once-unresolved name slots are now placed: the game's card text variables `$imperialMint` and `$cityBarracks` read +0x18E and +0x1CE. Still unnamed: the name slot at +0xAE, a few bytes of `city_data`, and two bits of `city_contents`. The `city_contents` word is stored little-endian like every other field; its bit table below is written with the two bytes swapped (see the byte-order note there).
{{< /format-caution >}}

*Canonical source: `darkland.cty.xml` ([Wendigo's Darklands repo](https://github.com/vvendigo/Darklands))*

## File Layout

```
Offset 0x00:  byte      num_cities = 0x5C (92)
Offset 0x01:  city[92]  cities
```

City order here is the definitive ordering; the full name is the best unique identifier.

## city struct (622 bytes = 0x26E)

| Offset | Size | Field | Description |
|--------|------|-------|-------------|
| `+0x00` | 32 | `short_name` | Short city name |
| `+0x20` | 32 | `full_name` | Full city name |
| `+0x40` | 46 | `city_data` | Coordinates, dock info, flags, shop qualities (see below) |
| `+0x6E` | 32 | `leader_name` | Name of the city leader |
| `+0x8E` | 32 | `ruler_name` | Name of the ruler |
| `+0xAE` | 32 | *(unknown)* | Possibly unused |
| `+0xCE` | 32 | `polit_name` | Name of the political centre / town square |
| `+0xEE` | 32 | `town_hall_name` | Name of the town hall |
| `+0x10E` | 32 | `fortress_name` | Name of the city fortress or castle |
| `+0x12E` | 32 | `cathedral_name` | Name of the cathedral |
| `+0x14E` | 32 | `church_name` | Name of the church |
| `+0x16E` | 32 | `market_name` | Name of the marketplace |
| `+0x18E` | 32 | `imperial_mint_name` | Name of the imperial mint (text variable `$imperialMint`); in the stock file non-empty in exactly 6 cities, every populated value `Munzenplatz` |
| `+0x1AE` | 32 | `slum_name` | Name of the slums (text variables `$slum` and `$hospital` both read it) |
| `+0x1CE` | 32 | `barracks_name` | Name of the city barracks (text variable `$cityBarracks`); many populated values are `Zeughaus`, gate names ending in `-tor`, or tower names ending in `-turm` |
| `+0x1EE` | 32 | `pawnshop_name` | Name of the Leihhaus (pawnshop); either `Leifhaus` or empty |
| `+0x20E` | 32 | `kloster_name` | Name of the Kloster (church law/administration) |
| `+0x22E` | 32 | `inn_name` | Name of the inn |
| `+0x24E` | 32 | `university_name` | Name of the university |

## city_data substruct (46 bytes = 0x2E)

| Offset | Size | Field | Description |
|--------|------|-------|-------------|
| `+0x00` | 2 | `city_size` | City size: 3 (small) to 8 (Koln) |
| `+0x02` | 4 | `entry_coords` | Map coordinates when entering the city |
| `+0x06` | 4 | `exit_coords` | Map coordinates when leaving the city (chosen to avoid untenable positions) |
| `+0x0A` | 8 | `dock_destinations[4]` | Indices of cities reachable via this city's docks; `0xFFFF` = no connection |
| `+0x12` | 2 | *(unknown)* | Coastal side: `0xFFFF` = inland, `0` = north of river, `1` = south; flood risk indicator |
| `+0x14` | 2 | *(constant)* | Always `4` |
| `+0x16` | 2 | `ordinal` | Runs `0-0x5B` with gaps; added to the party's seed, it seeds the city's own random choices |
| `+0x18` | 2 | `city_type` | Ruler type (see enum below) |
| `+0x1A` | 2 | `other_city_type` | Values `0`, `1`, `2`, or `3`; swapped with `city_type` after an uprising |
| `+0x1C` | 2 | *(constant)* | Always `0` |
| `+0x1E` | 2 | `city_contents` | Building-presence bitmask (see below) |
| `+0x20` | 2 | *(constant)* | Always `0` |
| `+0x22` | 1 | `qual_black` | Quality of the blacksmith (`0` = not present) |
| `+0x23` | 1 | `qual_merch` | Quality of the merchant |
| `+0x24` | 1 | `qual_sword` | Quality of the swordsmith |
| `+0x25` | 1 | `qual_armor` | Quality of the armorer |
| `+0x26` | 1 | `qual_gun` | Quality of the gunsmith |
| `+0x27` | 1 | `qual_bow` | Quality of the bowyer |
| `+0x28` | 1 | `qual_tink` | Quality of the tinker |
| `+0x29` | 1 | `qual_jewel` | Quality of the jeweler |
| `+0x2A` | 1 | `qual_cloth` | Quality of the clothing merchant |
| `+0x2B` | 1 | *(constant)* | Always `0` |
| `+0x2C` | 2 | `festival_day` | Day of the year of the city's festival (a word; cards test whether it is within 14 days) |

> **Quality note:** A zero value means the city does not have that shop. Non-zero values are relative - a higher number does not equal an item quality number directly, but a city with a higher value than another offers equal or greater quality items. Example: Nuernberg has `0x31` for the armory but offers quality 37 (`0x25`) armor.

### city_contents bitmask

> **Byte-order note:** `city_contents` is a 16-bit word stored little-endian in the file, like every other field: the first byte holds the low eight bits as the program reads the word. The *Mask* column below is written as if the two bytes were read high byte first (the first byte of the field is the high byte of the mask, so `0x8000` is bit 7 of the first byte). The *Program mask* column gives the same bit as the value of the little-endian word the program reads (the two bytes swapped). Both columns name the same bits of the same two bytes; only the reading order differs, so use one column consistently.

| Mask | Program mask | Flag | Meaning |
|------|------|------|---------|
| `0x8000` | `0x0080` | `is_kloster` | Has a Kloster |
| `0x4000` | `0x0040` | `is_slums` | Has a slums district |
| `0x2000` | `0x0020` | `is_barracks` | Has city barracks (correlates with the name slot at `+0x1CE`) |
| `0x1000` | `0x0010` | `is_cathedral` | Has a cathedral |
| `0x0800` | `0x0008` | *(constant)* | Set in all stock cities |
| `0x0400` | `0x0004` | `is_fortress` | Has a city fortress |
| `0x0200` | `0x0002` | `is_town_hall` | Has a town hall |
| `0x0100` | `0x0001` | `is_polit` | Has a political centre |
| `0x0080` | `0x8000` | *(constant)* | Zero in all stock cities |
| `0x0040` | `0x4000` | *(constant)* | Zero in all stock cities |
| `0x0020` | `0x2000` | *(constant)* | Zero in all stock cities |
| `0x0010` | `0x1000` | *(constant)* | Zero in all stock cities |
| `0x0008` | `0x0800` | `docks` | Has docks |
| `0x0004` | `0x0400` | `is_mint` | Has an imperial mint (matches the name slot at `+0x18E` exactly in the stock file) |
| `0x0002` | `0x0200` | `is_pawnshop` | Has a Leihhaus (pawnshop) |
| `0x0001` | `0x0100` | `is_university` | Has a university |

Validation notes:

- `is_fortress` behaves like a positive fortress flag, not a reversed boolean
- `is_kloster`, `is_cathedral`, and `is_town_hall` match their corresponding name fields across all 92 stock cities
- `is_polit`, `docks`, `is_pawnshop`, and `is_university` each have a single known stock-city mismatch
- `is_polit` and the constant bit `0x0800` (Mask column) are not named in the restoration's code; `is_polit` follows the older format notes
- the `+0x18E` slot is populated in Koln, Freiberg, Mainz, Frankfurt am Main, Trier, and Prag; the German edition keeps the same six cities
- the game's text-variable code reads `$imperialMint` from the `+0x18E` slot and `$cityBarracks` from the `+0x1CE` slot; no shipped English or German `MSGFILES` card seems to use `$imperialMint`, so the mint name is rarely if ever shown
- the `0x2000` flag correlates strongly with the `+0x1CE` slot (`31/34` exact matches); the flagged-but-empty exceptions are Groningen, Koblenz, and Basel
- all cities with populated `+0x1CE` strings also have both a political center and a fortress name

### ruler enum (city_type)

| Value | Name | Note |
|-------|------|------|
| 0 | Free City | Approach message 7 |
| 1 | Ruled City | Approach message 1 |
| 2 | Capital | Approach message 6 |

Message indices refer to `$CITYE00.msg`.

## Confidence

Medium-high. Confirmed by `darkland.cty.xml`; partially correlated with city content in play.
