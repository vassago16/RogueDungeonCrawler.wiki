# 🏰 **Dungeon Master’s Guide **

A complete guide for generating dynamic, scalable dungeons using XP pacing, procedural tables, cinematic boss rooms, and encounter-scaling rules.

---

# 📘 **Table of Contents**

1. Introduction  
2. Core Principles  
3. XP Targets & Dungeon Flow  
4. Room Generation System  
5. Boss Rooms  
6. Encounter Scaling System  
7. Sample Tier 1 Dungeon Run  
8. Achievement System  
9. Environmental Hazards  
10. Random Hazard Macros  
11. Appendix  

---

# 🧭 **Introduction**

This guide provides a full toolkit for generating rogue-lite, XP-paced dungeons. By using XP as the primary pacing metric, dungeons naturally scale to player level while keeping resource pressure high and difficulty cinematic.

Optimized for:

- Procedural generation  
- Short or long play sessions  
- Boss-centric dungeon runs  
- Tactical chain-based combat  
- Narrative dungeon themes

---

# 🎲 **Core Principles**

- **Tier Alignment:** Players fight enemies of the same tier as the dungeon.
- **XP-Driven Design:** Dungeons grow until XP hits the target range.
- **Resource Pressure:** Ambushes, traps, and sustained combat deplete pools.
- **Cinematic Boss Rooms:** Boss fights are multi-phase set-pieces.

---

# 📈 **XP Targets & Dungeon Flow**

## XP Target Ranges (Pre-Boss)

| Tier | XP Before Boss | Boss XP | Total       |
| ---- | -------------- | ------- | ----------- |
| 1    | 600–700        | 750     | 1,350–1,450 |
| 2    | 1,200–1,400    | 1,500   | 2,700–2,900 |
| 3    | 2,400–2,600    | 3,000   | 5,400–5,600 |

## Pacing Rule

Players should enter the boss room **one level below** the next tier.

---

# 🧩 **Room Generation System**

Generate rooms sequentially until the XP subtotal hits the target.

## Dungeon Algorithm

1. Initialize Tier & XP Target  
2. Roll room type  
3. Add XP  
4. Insert rest rooms as needed  
5. Stop at XP target  
6. Place Boss Room

---

## Room Type Table (1d20)

| d20   | Room Type           |
| ----- | ------------------- |
| 1–10  | Combat Room         |
| 11–14 | Trap Room           |
| 15–17 | Rest Chamber        |
| 18–20 | Trap Monster Ambush |

---

## Tier 1 Combat Table (1d20)

| d20   | Encounter           | AC  | HP    | Damage    | XP  |
| ----- | ------------------- | --- | ----- | --------- | --- |
| 1–5   | Skeleton Warrior ×2 | 13  | 12 ea | 1d6+2     | 100 |
| 6–10  | Goblin Raider ×3    | 12  | 8 ea  | 1d6+2     | 150 |
| 11–15 | Cultist Acolyte ×2  | 12  | 10 ea | 1d8 spell | 100 |
| 16–20 | Dire Rat Pack ×3    | 12  | 6 ea  | 1d4+1     | 150 |

---

## Trap Table (1d6)

| d6  | Trap           | Save      | Damage         | XP  |
| --- | -------------- | --------- | -------------- | --- |
| 1–2 | Dart Corridor  | Reflex 15 | 2d6            | 50  |
| 3–4 | Pitfall        | Reflex 13 | 2d6 + prone    | 50  |
| 5   | Poison Gas     | Fort 14   | 1d6 + poisoned | 50  |
| 6   | Falling Stones | Reflex 15 | 3d6            | 50  |

---

## Rest Chambers (1d4)

| d4  | Effect                          |
| --- | ------------------------------- |
| 1   | Short rest (HP full, 50% pools) |
| 2   | Loot cache                      |
| 3   | Shrine (Faith full)             |
| 4   | Checkpoint (respawn here)       |

---

# 👑 **Boss Rooms**

Boss rooms are cinematic set-pieces intended to last 4–6 rounds.

## Design Principles

- Large, distinct architecture  
- Foreshadowing in previous rooms  
- Cinematic entry (minions, chanting, rituals)  
- Fog door sealing arena

## Boss Stats by Tier

| Tier | AC  | HP   | Specials | XP    |
| ---- | --- | ---- | -------- | ----- |
| 1    | 16  | 60   | 1–2      | 750   |
| 2    | 18  | 90   | 2–3      | 1,500 |
| 3    | 20  | 120+ | 3–4      | 3,000 |

---

# ⚔️ **Encounter Scaling System**

- Boss HP +50% baseline  
- Elites +25–50%  
- Add special attacks at higher tiers

---

# 🧪 **Sample Tier 1 Dungeon Run**

1. Combat (150 XP) → Goblins  
2. Trap (50 XP) → Pitfall  
3. Combat (100 XP) → Skeletons  
4. Rest Room → Shrine  
5. Ambush (200 XP)  
6. Low XP Combat (50 XP)  
   **Boss Room: Shadow Priest (750 XP)**

---

# 🏆 **Achievement System**

## **10. Achievement System**

The Achievement System provides progression rewards, meta-goals, and optional challenges that enhance replayability. Achievements grant XP, items, narrative titles, or unlock special room types.

### **10.1 Achievement Categories**

- **Combat Achievements** – Victory through tactical or stylistic means.
- **Exploration Achievements** – Discovering rare rooms, secrets, or shortcuts.
- **Survival Achievements** – Enduring traps, hazards, or near-death states.
- **Mastery Achievements** – Perfect clears, chain mastery, or flawless play.

### **10.2 Tier 1 Achievements**

| Achievement   | Requirement                  | Reward          |
| ------------- | ---------------------------- | --------------- |
| First Blood   | Win your first encounter     | +50 XP          |
| No Damage Run | Clear a room with no HP lost | +1 potion       |
| Keen Explorer | Discover 10 rooms            | +1 random loot  |
| Trap Dancer   | Avoid 3 traps in one dungeon | +1 Stealth pool |

### **10.3 Tier 2 Achievements**

| Achievement  | Requirement                  | Reward        |
| ------------ | ---------------------------- | ------------- |
| Iron Resolve | Survive with <10% HP         | +2 max HP     |
| Purifier     | Defeat 3 magical hazards     | +1 Faith pool |
| Guardian     | Rescue an NPC                | Unique boon   |
| Slayer       | Defeat 20 enemies in one run | +150 XP       |

### **10.4 Tier 3–4 Achievements**

| Achievement      | Requirement                    | Reward                  |
| ---------------- | ------------------------------ | ----------------------- |
| Master of Chains | Perform a 5-action chain       | Unlock chain passive    |
| Boss Hunter      | Defeat 5 bosses                | +1 primary stat         |
| Eternal Walker   | Finish dungeon with 0 retreats | Title: *The Unyielding* |
| Shadow Sovereign | Clear dungeon unseen           | Stealth-based artifact  |

### **10.5 Achievement Generator (GM Tool)**

1. Roll **1d4** theme → Combat / Exploration / Survival / Mastery.  
2. Roll **1d6** difficulty → Easy / Medium / Hard / Heroic.  
3. Roll **1d12** target → kills / rooms / traps / etc.  
4. Assign reward based on difficulty.  
5. Name the achievement and add it to your world’s permanent list.

---

# 🌪️ **Environmental Hazards**

### **Terrain Hazards**

| Hazard          | Effect                                |
| --------------- | ------------------------------------- |
| Crumbling Floor | Dex save or fall prone / drop 1 level |
| Razor Rocks     | 1d6 slashing per 10 ft moved          |
| Sticky Sludge   | Movement halved, chain cost +1        |
| Deep Water      | Str checks; spells miscast 1–2 on d6  |

### **Weather Hazards**

| Hazard          | Effect                            |
| --------------- | --------------------------------- |
| Acid Rain       | 1d4 acid per round; items corrode |
| Lightning Storm | Random 2d8 lightning strike       |
| Torrential Rain | Disadvantage on ranged attacks    |
| Freezing Cold   | CON save or gain Exhaustion       |

### **Magical Hazards**

| Hazard           | Effect                        |
| ---------------- | ----------------------------- |
| Mana Surge       | Spell damage +1 tier          |
| Mana Burn        | Casters take 1d6 on spellcast |
| Arcane Silence   | No spells T1 or lower         |
| Wild Magic Pulse | Roll Wild Magic Surge table   |

### **Dungeon Hazards**

| Hazard         | Effect                      |
| -------------- | --------------------------- |
| Curse Glyph    | Will save or cursed         |
| Animate Chains | Grapple attack + restrained |
| Shifting Walls | Layout shifts each round    |
| Sludge Pit     | Slow + ongoing poison       |

### **Overworld Hazards**

| Hazard            | Effect                     |
| ----------------- | -------------------------- |
| Quicksand         | Str save or sink 1 level   |
| Spore Bloom       | Poisoned on failure        |
| Raging River      | Dex save or swept 60 ft    |
| Ancient Wardstone | Magic suppressed in radius |

---

# ⚙️ **Random Hazard Macros**

### **Macro 1 — Quick GM 2-Roll**

1. Roll **1d5** category.  
2. Roll table die.  
3. Roll **severity d4**.

### **Macro 2 — Weighted Biome Roll (d100)**

Use expandable ranges to emphasize terrain.

### **Macro 3 — Pseudocode for VTT**

```
cat = random(1,5)
roll_table(cat)
severity = random(1,4)
```

## **6.4 Optional Difficulty Modifiers**

These modules increase or decrease challenge level.

### **Hard Mode**

- Monsters +25% HP
- +1 monster added to every encounter
- Bosses gain an additional special attack
- Pool regen capped at 1 per round

### **Story Mode**

- HP +25%
- Pools regenerate 2 per round
- Once-per-floor free revive at 1 HP

### **Ironman Mode**

- No retreats
- No long rests
- If drop to 0 HP → roll on Solo Death Table with disadvantage

---

## **6.5 Fog‑of‑War Exploration Module**

A system for incremental room discovery.

### **Rules**

- Players may only see the current room + previous room.
- Every exit must be chosen blind.
- Traps trigger more often: +2 on trap tables.
- Hidden treasures: 1-in-6 chance per room.

### **Exploration Pressure**

After **5 rooms without resting**:

- All enemies gain +1 damage
- All traps deal +1d6

---

## **6.6 Hybrid Class Module**

Allows players to mix Paths.

### **Rules**

- Spend 3 CP to unlock a second Path.
- You may take abilities from both Paths.
- Pool calculations do not change.
- Cross‑Path chains cost +1 pool.

---

## **6.7 Permadeath + Legacy System**

If a character dies, a new character is created with inherited bonuses.

### **Legacy Rewards**

Roll 1d6:
| d6 | Legacy Benefit |
|----|----------------|
| 1 | +1 permanent stat |
| 2 | +1 HP/level |
| 3 | +1 pool |
| 4 | 1 free Tier‑1 ability |
| 5 | Start with an extra item |
| 6 | +2 initiative |

A maximum of **3 legacy bonuses** can stack.

---

## **6.8 Encounter Intensity Modifier**

A granular way to tune enemy aggression.

| Level | Effect                                                    |
| ----- | --------------------------------------------------------- |
| 0     | Passive — enemies stay defensive                          |
| 1     | Standard — normal behavior                                |
| 2     | Aggressive — enemies prioritize weakest targets           |
| 3     | Frenzy — enemies gain +1 attack and disadvantage on saves |

---

## **6.9 Environmental Hazard Tables**

Environmental hazards add dynamic threats to dungeons, overworlds, and special regions. Each table is designed for quick use during room generation or to add situational pressure.

---

# **6.9.1 Terrain Hazards (1d12)**

| d12 | Hazard           | Effect                                       |
| --- | ---------------- | -------------------------------------------- |
| 1   | Crumbling Floor  | DEX save 12 or fall prone (1d6 damage)       |
| 2   | Razor Rocks      | Moving through deals 1d4 slashing            |
| 3   | Sticky Sludge    | Movement halved; STR save 12 to escape       |
| 4   | Deep Water       | Must swim; DEX checks at disadvantage        |
| 5   | Burning Ground   | 1d6 fire/turn; DEX save 12 for half          |
| 6   | Poison Spores    | CON save 13 or poisoned 1 minute             |
| 7   | Ice Sheet        | DC 12 Acrobatics or fall prone               |
| 8   | Heavy Fog        | Visibility 5 ft; ranged attacks disadvantage |
| 9   | Arcane Wild Zone | Spells misfire on 1–5 (reroll target)        |
| 10  | Abyssal Cracks   | Failed jump → fall (2d6 damage)              |
| 11  | Haunted Winds    | WIS save 13 or frightened for 1 round        |
| 12  | Gravity Flux     | Movement random (roll d4 for direction)      |

---

# **6.9.2 Weather Hazards (Outdoor or Ruined Zones) (1d10)**

| d10 | Weather             | Effect                                                                 |
| --- | ------------------- | ---------------------------------------------------------------------- |
| 1   | Acid Rain           | 1d4 acid/turn; equipment suffers                                       |
| 2   | Ash Storm           | Visibility 10 ft; ranged attacks −2                                    |
| 3   | Lightning Storm     | Random strike each round (1 creature, 2d6 lightning, DEX save 13 half) |
| 4   | Torrential Downpour | Movement halved; DEX saves −1                                          |
| 5   | Freezing Cold       | CON save 12 or take 1 cold + exhaustion 1                              |
| 6   | Scorching Heat      | CON save 12 or take 1 fire + exhaustion 1                              |
| 7   | Gale Winds          | Flying impossible; ranged −4                                           |
| 8   | Mudslide            | DEX save 15 or be moved 20 ft                                          |
| 9   | Thick Mist          | Stealth +2, Perception −2                                              |
| 10  | Meteor Shards       | Each round 5% chance of 3d6 bludgeoning                                |

---

# **6.9.3 Magical Hazards (1d20)**

| d20 | Hazard            | Effect                                      |
| --- | ----------------- | ------------------------------------------- |
| 1   | Mana Surge        | Spell costs −1 pool (min 0)                 |
| 2   | Mana Burn         | Spell costs +1 pool                         |
| 3   | Arcane Echoes     | Spells cast last round repeat at half power |
| 4   | Magic Silence     | Spellcasting impossible in this room        |
| 5   | Time Warp         | Initiative reversed                         |
| 6   | Slow Field        | Movement halved for all                     |
| 7   | Haste Zone        | First action each round is free             |
| 8   | Ethereal Leak     | Ghosts may appear (10% chance per round)    |
| 9   | Wild Magic Pulse  | Roll on Wild Surge table                    |
| 10  | Anti-Magic Well   | Magical abilities deal half damage          |
| 11  | Astral Distortion | Teleportation misfires (wrong target)       |
| 12  | Gravity Well      | STR save 14 or immobilized 1 round          |
| 13  | Arcane Fire       | 2d6 fire to first spellcaster each round    |
| 14  | Frost Aura        | 1 cold damage per round; DEX saves −1       |
| 15  | Necrotic Mist     | 1d4 necrotic/round; healing halved          |
| 16  | Radiant Pulse     | 1 radiant/round; undead take 1d6            |
| 17  | Shadowfall        | Darkness; Stealth +3                        |
| 18  | Mirror Zone       | Damage reflected 10% back to attacker       |
| 19  | Polymorph Field   | Fail CON 15 → random beast for 1 round      |
| 20  | Arcane Rift       | 5% chance/round of summoning a creature     |

---

# **6.9.4 Dungeon-Specific Hazards (1d12)**

| d12 | Hazard             | Effect                                     |
| --- | ------------------ | ------------------------------------------ |
| 1   | Trapped Statues    | Shoot darts (1d6, DEX 13 half)             |
| 2   | Rolling Boulder    | DEX save 15 or 2d10 bludgeoning            |
| 3   | Collapsing Ceiling | 2d6; DEX save 13 half                      |
| 4   | Mimic Door         | Door attacks (1d8 + grapple)               |
| 5   | Animate Chains     | STR save 14 or restrained                  |
| 6   | Phantom Bell       | Alerts all enemies nearby                  |
| 7   | Curse Glyph        | WIS save 13 or −1 to all actions for 1 min |
| 8   | Mana Drain Crystal | Pools regenerate at half rate              |
| 9   | Soul Lanterns      | WIS save 14 or frightened                  |
| 10  | Shifting Walls     | DC 12 to avoid being trapped               |
| 11  | Sludge Pit         | Lose 1 action to escape                    |
| 12  | Deathfog Vent      | CON save 15 or 2d6 poison                  |

---

# **6.9.5 Overworld Hazards (1d12)**

| d12 | Hazard            | Effect                                  |
| --- | ----------------- | --------------------------------------- |
| 1   | Quicksand         | STR save 13 or restrained               |
| 2   | Venomous Flora    | 1d4 poison, CON save 12 half            |
| 3   | Predator Tracks   | Next encounter is an ambush             |
| 4   | Cliff Drop        | DEX save 12 or take 2d6                 |
| 5   | Dense Thicket     | Movement halved                         |
| 6   | Spore Bloom       | Poisoned 1 minute                       |
| 7   | Raging River      | STR save 14 or be swept 30 ft           |
| 8   | Rolling Fog       | Stealth +2, Perception −2               |
| 9   | Thorn Maze        | Movement costs double; 1 piercing/10 ft |
| 10  | Ancient Wardstone | Area grants +1 AC                       |
| 11  | Beast Howls       | Next encounter: beasts gain +1 attack   |
| 12  | Sunken Ruin       | Hidden treasure 1-in-6 chance           |

---

If you’d like, I can also add:

- **Hazard Severity Scaling (by Tier)**
- **Hazard Templates for Biomes (Swamp, Arctic, Desert, Void)**
- **Hazard Chain Events (multi-stage hazards)**
- **ASCII hazard diagrams**

## 6.10 Random Hazard Generator Macros

Below are easy-to-use macros and small scripts you can drop into a GM tool (or run by hand) to generate random hazards from the tables above. Each macro follows the same pattern: **pick a category** → **roll the table** → **apply severity / scaling**.

---

### Macro 1 — Quick 2‑Roll Generator (GM-friendly)

1. Roll **1d5** to choose category:
   - **1:** Terrain (roll d12)
   - **2:** Weather (roll d10)
   - **3:** Magical (roll d20)
   - **4:** Dungeon‑Specific (roll d12)
   - **5:** Overworld (roll d12)
2. Roll the indicated die and read the table entry.
3. (Optional) Roll **severity**: 1d4 — 1=Minor, 2=Moderate, 3=Severe, 4=Cataclysmic. Apply effects by scaling damage / DCs up 1 step per severity.

**Example (by hand):**

- Roll 1d5 → 3 (Magical)
- Roll d20 → 13 → Arcane Fire: 2d6 fire to first spellcaster each round
- Roll severity d4 → 2 (Moderate) → increase damage to 3d6

---

### Macro 2 — Weighted Category (fine control)

Use this when some biomes should favor certain hazard categories. Roll **1d100** and map ranges (example):

- 01–40 Terrain
- 41–60 Weather
- 61–80 Magical
- 81–90 Dungeon
- 91–100 Overworld

Then roll the appropriate subtable die.

---

### Macro 4 — Small Python Generator (copy & run locally)

```python
import random

# paste or load the table lists from the guide
terrain = [
 "Crumbling Floor",
 "Razor Rocks",
 "Sticky Sludge",
 "Deep Water",
 "Burning Ground",
 "Poison Spores",
 "Ice Sheet",
 "Heavy Fog",
 "Arcane Wild Zone",
 "Abyssal Cracks",
 "Haunted Winds",
 "Gravity Flux",
]
weather = [
 "Acid Rain","Ash Storm","Lightning Storm","Torrential Downpour",
 "Freezing Cold","Scorching Heat","Gale Winds","Mudslide",
 "Thick Mist","Meteor Shards",
]
magical = [
 "Mana Surge","Mana Burn","Arcane Echoes","Magic Silence","Time Warp",
 "Slow Field","Haste Zone","Ethereal Leak","Wild Magic Pulse","Anti-Magic Well",
 "Astral Distortion","Gravity Well","Arcane Fire","Frost Aura","Necrotic Mist",
 "Radiant Pulse","Shadowfall","Mirror Zone","Polymorph Field","Arcane Rift",
]
dungeon = [
 "Trapped Statues","Rolling Boulder","Collapsing Ceiling","Mimic Door","Animate Chains",
 "Phantom Bell","Curse Glyph","Mana Drain Crystal","Soul Lanterns","Shifting Walls",
 "Sludge Pit","Deathfog Vent",
]
overworld = [
 "Quicksand","Venomous Flora","Predator Tracks","Cliff Drop","Dense Thicket",
 "Spore Bloom","Raging River","Rolling Fog","Thorn Maze","Ancient Wardstone",
 "Beast Howls","Sunken Ruin",
]

cat_roll = random.randint(1,5)
if cat_roll == 1:
  table = terrain
elif cat_roll == 2:
  table = weather
elif cat_roll == 3:
  table = magical
elif cat_roll == 4:
  table = dungeon
else:
  table = overworld

entry = random.choice(table)
severity = random.randint(1,4)
print(f"Category: {['Terrain','Weather','Magical','Dungeon','Overworld'][cat_roll-1]}")
print(f"Hazard: {entry}")
print(f"Severity (1-4): {severity}")
```

---

### Macro 5 — Severity Effects (recommended scaling)

- **Minor (1):** Apply listed effect.
- **Moderate (2):** +25% damage / +1 DC.
- **Severe (3):** +50% damage / +2 DC, add secondary effect (e.g., ongoing damage).
- **Cataclysmic (4):** Double damage, +3 DC, environment may change (collapse, persistent hazard).

---

### Integration Tips

- **Tooltips:** When using a VTT, add a short tooltip explaining the hazard and suggested player actions.
- **Flavor text:** Roll 1d6 for a short descriptor (e.g., "The wind smells of ozone", "The floor is slick with oil").
- **Scaling:** For Tier-based scaling, reduce severity thresholds for higher tiers (e.g., roll 1d6 severity at Tier 3+).

---


### **Macro 5 — Severity Scaling**

- Minor: base effect  
- Moderate: +25%  
- Severe: +50%, add ongoing damage  
- Cataclysmic: ×2 effect, terrain changes

---

# 📚 **Appendix**

## **A. Abbreviations**

HP, AC, DC, XP, AoE, CD

## **B. Monster Templates**

### Tier 1 Template

- AC 12–14, HP 10–20, dmg 1d4–1d6

### Tier 2 Template

- AC 14–16, HP 20–35, dmg 1d6–1d8

### Tier 3 Template

- AC 16–18, HP 35–55, dmg 2d6

## **C. Boss Template**

- AC +3 over tier baseline  
- HP 60–150+  
- 2–4 special mechanics

## **D. Room Icons**

⚔️ Combat • ☠️ Trap • 💤 Rest • 🌀 Ambush • 👑 Boss • 🌟 Secret

## **E. Map Key**

S = Start • R = Rest • T = Trap • C = Combat • B = Boss
