---
title: Save File (dksave*.sav)
linkTitle: "Save file"
weight: 6
---

Each saved game consists of two files:
- `dksave*.sav` — world and character data (this document)
- `dksave*.bsv` — battle/dungeon data for the last unfinished dungeon

{{< format-meta
  ext="<code>dksave*.sav</code>"
  location="Game root"
  endian="Little-endian (16-bit)"
  size="Variable — 0xEF world header + 0x99 roster + (num_chars × 554) + events + 414 locations + cache block"
  compression="None"
  magic="None"
  status="partial"
  source="Wendigo — dksaveXX.sav.xml"
>}}

{{< format-caution >}}
**Partial.** Every field of the world state header and of the 48-byte event record is now placed by the restoration's code, which reads and writes the original's saved games byte for byte; what an event's words mean still depends on the event's kind, and not every kind is fully described here. Character records keep a few unnamed bytes (see [Character Struct](../structs/character)).
{{< /format-caution >}}

*Canonical source: `dksaveXX.sav.xml` ([Wendigo's Darklands repo](https://github.com/vvendigo/Darklands))*

## Top-Level Layout

### World State (0x00–0xee)

| Offset | Size | Field | Description |
|--------|------|-------|-------------|
| 0x00 | 21 | `curr_location_name` | Current party location name (zero-terminated; a fixed word when the party is in the wilderness) |
| 0x15 | 79 | `save_game_label` | Saved game label (the comment typed in the save dialog), zero-terminated; the loader reads only the text up to the zero, and the bytes after it carry nothing it uses |
| 0x64 | 2 | `city_contents_seed` | Seed for pseudo-RNG (saints/formulae/items per location) |
| 0x66 | 2 | *(constant)* | Always `07 00`; a version word the loader skips |
| 0x68 | 8 | `curr_date` | Current date (`date_reversed` struct) |
| 0x70 | 6 | party money | Cash on hand (`money` struct) |
| 0x76 | 4 | *(constant)* | Zero-filled block |
| 0x7a | 2 | `reputation` | Global reputation |
| 0x7c | 2 | `curr_location` | Current location index (0xffff = wilderness) |
| 0x7e | 4 | `curr_coords` | Current map coordinates (`coordinates` struct) |
| 0x82 | 2 | `curr_menu` | Current menu/screen |
| 0x84 | 2 | `card_text_state` | Text state of the current card; usually `0`, `1`, or `2` |
| 0x86 | 2 | `remembered_card` | A card remembered by the card scripts to return to later |
| 0x88 | 2 | `remembered_card_2` | A second remembered card |
| 0x8a | 2 | `prev_menu` | Previous menu/screen |
| 0x8c | 6 | `bank_notes` | Bank notes held (`money` struct: florins, groschen, pfennigs) |
| 0x92 | 2 | `philosopher_stone` | Quality of philosopher's stone |
| 0x94 | 2 | `hirelings` | Number of hirelings counted when one last joined the party |
| 0x96 | 1 | `difficulty` | Difficulty setting; bit 7 (`0x80`) set when the game was saved during a battle |
| 0x97 | 2 | `battle_location` | Location of the last battlefield (the one kept in the `.bsv` file) |
| 0x99 | 2 | `cleared_levels` | Levels of that battlefield already cleared |
| 0x9b | 6 | `party_order_indices` | Party walking order (6 bytes, 0-based indices) |
| 0xa1 | 1 | `party_leader_index` | Party leader index (0-based) |
| 0xa2 | 1 | `music` | Music option (1 = on) |
| 0xa3 | 1 | `sound` | Sound effects option (1 = on) |
| 0xa4 | 2 | `map_leave_mode` | How the party last left the world map: 1 after waiting, 3 after travelling, 0 after any other card |
| 0xa6 | 73 | *(constant)* | Zero-filled tail block before the party roster; the original writes zeros and its loader reads and discards these bytes |

Saves written by the restoration may keep a little data of their own in the last 72 bytes of that block (each part marked by a two-letter tag); the original game ignores them, and when it saves again it writes zeros there.

### Party Roster (0xef–0x188)

| Offset | Size | Field | Description |
|--------|------|-------|-------------|
| 0xef | 2 | `num_curr_characters` | Characters currently in party (including NPCs) |
| 0xf1 | 2 | `num_characters` | Total characters defined |
| 0xf3 | 10 | `party_char_indices[5]` | Word index per party slot (0xffff = empty) |
| 0xfd | 20 | `party_images[5]` | 4-byte image group string per slot; empty slots use the byte pattern `00 30 00 30` |
| 0x111 | 120 | `party_colors[5]` | `person_colors` struct (0x18 bytes) per slot |

### Character Data and World State (0x189+)

| Offset | Field | Description |
|--------|-------|-------------|
| 0x189 | `characters[num_characters]` | Character records, each **554 bytes** (0x22a) |
| after characters | `num_events` (word) | Number of active quest/effect events; file offset depends on character count |
| after num_events | `events[num_events]` | Event records, 0x30 bytes each; include quests and timed effects |
| after events | `num_locations` (= 0x19e) | Number of map locations |
| after num_locations | `locations[0x19e]` | Map location data copied from `DARKLAND.LOC` and updated in play |
| after locations | `max_cache_slot` (byte = 0x63) | Cache warning/limit marker used by the inn-storage block |
| after locations | `num_caches` (byte) | Number of active item caches |
| after num_caches | `cache_offsets[0x62]` | Word offsets into the cache payload |
| after cache_offsets | `caches[num_caches]` | Inn item caches *(known to corrupt on overflow)* |

## Common Structs

### date (8 bytes)

| Offset | Size | Field |
|--------|------|-------|
| 0x00 | 2 | `hour` |
| 0x02 | 2 | `day` |
| 0x04 | 2 | `month` |
| 0x06 | 2 | `year` (e.g. 1402) |

`date_reversed` uses the same fields in reversed order: year, month, day, hour.

### money (6 bytes)

| Offset | Size | Field |
|--------|------|-------|
| 0x00 | 2 | `florins` |
| 0x02 | 2 | `groschen` |
| 0x04 | 2 | `pfenniges` |

### coordinates (4 bytes)

| Offset | Size | Field | Range |
|--------|------|-------|-------|
| 0x00 | 2 | `x_coord` | 0–0x0147 |
| 0x02 | 2 | `y_coord` | 0–0x03a3 |

### person_colors (24 bytes)

Eight RGB triplets (3 bytes each, values 0x00–0x3f) defining the battle sprite colormap: `first_hi`, `first_lo`, `second_hi`, `second_med`, `second_lo`, `third_hi`, `third_med`, `third_lo`.

## Character Record

Each character is **554 bytes (0x22a)**. See [Character Struct](../structs/character) for the full field layout.

Key landmarks:
- Names at +0x25 (full) and +0x3e (short)
- Attributes at +0x5d (current) and +0x64 (max)
- Skills at +0x6b
- Saints bitmask at +0x80 (20 bytes / 160 bits)
- Formulae bitmask at +0x94 (22 bytes)
- Items array at +0xaa (up to 64 × 6 bytes)

## Cache Block

The trailing cache block mirrors `CACHE.TMP`:

- `max_cache_slot` is the constant byte `0x63`
- `num_caches` is the number of active inn caches
- `cache_offsets[0x62]` are word offsets into the cache payload
- `caches[num_caches]` contains the actual cache records

Notes:
- the offsets are relative to the cache payload area, not absolute file offsets
- only a subset of the 0x62 offset slots are actually used
- the restoration's notes record an overflow/corruption hazard if inn storage is reused in unlucky ways

## Event Record

Events are the game's memory of things that hold for a while: a quest under way, a city closed to the party, a temporary saintly boost, a fact about a city's politics, a brew in progress. Every field is a 16-bit word. What `type`, `value`, `extra` and the three data words mean depends on the event's `kind`.

| Offset | Size | Field | Description |
|--------|------|-------|-------------|
| +0x00 | 2 | `type` | Sub-type within the kind: a skill, a member, a fact number ... |
| +0x02 | 8 | `create_date` | Creation date (`date`) |
| +0x0a | 8 | `start_date` | From when the event holds (`date`); usually identical to `create_date`. The game's queries only see events that have started |
| +0x12 | 8 | `expire_date` | Expiration / trigger date (`date`): the daily pass removes the event at or after it |
| +0x1a | 2 | `owner` | Who the event belongs to: a member index, or −2 for the whole party |
| +0x1c | 2 | `location` | The location it concerns (−1 = none); for Raubritter quests, target location then return location |
| +0x1e | 2 | `value` | Its value: a boost size, a chance, a set of bits ... |
| +0x20 | 2 | `extra` | A further number given on creation (potions brewed, a site kind ...) |
| +0x22 | 2 | `kind` | What the event is about (quest, boost, city fact ...) |
| +0x24 | 2 | `flags` | Bit 0: run the expiry handler when the event ends |
| +0x26 | 2 | `expiry_handler` | Which routine runs when the event ends (an alchemy result, a city's daily politics, quests resolved, a hireling's term ending, a boost wearing off ...) |
| +0x28 | 2 | `tag` | A group tag shared by related events (a quest number, a group of location facts) |
| +0x2a | 2 | `data1` | First data word (a reputation change, a location ...) |
| +0x2c | 2 | `data2` | Second data word (a reward size, a location ...) |
| +0x2e | 2 | `data3` | Third data word (an item, a quest detail ...); usually the quest item code when an item is required |

An event's dates are stored hour, day, month, year, unlike the header's own date, which is year first.

## Cache Structs

### cache

| Offset | Size | Field | Description |
|--------|------|-------|-------------|
| +0x00 | 1 | `num_items` | Number of items in this inn cache |
| +0x01 | varies | `items[]` | Variable-length array of `cache_item` entries |

### cache_item

| Offset | Size | Field | Description |
|--------|------|-------|-------------|
| +0x00 | 2 | `item_code` | Item code from `darkland.lst` |
| +0x02 | 1 | `quality` | Item quality |
| +0x03 | 1 | `quantity` | Number of items |
