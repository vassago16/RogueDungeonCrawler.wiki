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

### **Macro 4 — Python Tool**

A full Python script for hazard generation is included in the Dungeon Guide (canvas).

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
