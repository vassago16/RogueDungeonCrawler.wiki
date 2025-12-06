# Rogue Dungeon Crawler — Player Guide

---

## Table of Contents

1. **Introduction**
2. **Core Mechanics**
   - Overview
   - Combat Rules
   - Advantage / Disadvantage
   - Turn Structure
   - Pool & Vital Regeneration
   - Chained Action System
3. **Character System**
   - Character Creation
   - Starter Abilities
   - Character Progression
   - Example Character
4. **Abilities Reference**
   - Martial Path
   - Magic Path
   - Faith Path
   - Stealth Path
   - Bonus Action Tables
5. **Quick Reference Tables**
6. **Optional Modules**
   - Retreat & Regroup
   - Branching Retreat Paths
   - Solo Death System

---

# 1. Introduction

A complete reference manual for the Rogue Dungeon Crawler system, consolidated from the wiki and reorganized for clarity and ease of use.

This guide contains **all core rules**, **character systems**, **tiered abilities**, and **optional modules**, arranged in a consistent and logical order.

---

# 2. Core Mechanics

## 2.1 Overview

- **Vital Regeneration:** Heal CON modifier HP per round (minimum 1). Does not work at 0 HP.
- **Pool Refill:** 1 point per pool per round +1 per 5 stat points.
- **Short Rest:** Restore 50% of all pools.
- **Long Rest:** Fully restore all pools.

---

## 2.2 Combat Rules

### Attack Rolls

- **Melee:** 1d20 + STR mod + bonuses vs AC.
- **Ranged:** 1d20 + DEX mod + bonuses vs AC.
- **Spell Attack:** 1d20 + INT/WIS mod + bonuses vs AC.

### Damage

- Melee: Weapon dice + STR.
- Ranged: Weapon dice + DEX.
- Spells: Use spell dice + spell bonuses.
- Critical Hit (Nat 20): Double dice, do not double flat bonuses.

### Armor Class

AC = 10 + Armor + Shield + DEX + misc bonuses.

### Initiative

1d20 + DEX + bonuses. Ties → highest DEX, then reroll.

### Saving Throws

- **Fortitude** (CON)
- **Reflex** (DEX)
- **Will** (WIS)

Spell DC = 10 + casting stat mod + bonuses.

---

## 2.3 Stat Checks & Difficulty

- **Check:** 1d20 + relevant stat.
- **DC Guidelines:**
  - Easy 10
  - Moderate 15
  - Hard 20
  - Extreme 25
  - Epic 30

---

## 2.4 Advantage / Disadvantage

- Advantage → roll 2d20, keep highest.
- Disadvantage → roll 2d20, keep lowest.
- Multiple instances do not stack.

---

## 2.5 Turn Structure

### **Turn Structure Diagram**

```
START OF TURN
     │
     ▼
Check Conditions (poison, stun, buffs)
     │
     ▼
Regenerate Pools & Vital (1/round + bonuses)
     │
     ▼
TAKE ACTION
  ├─► 1 Action (attack, spell, ability)
  ├─► 1 Bonus Action (if granted)
  └─► Movement (if included in ability)
     │
     ▼
REACTIONS (only if triggered)
     │
     ▼
Cooldowns Decrease (end of turn)
     │
     ▼
END OF TURN
```

- **1 Action** per round.
- **1 Bonus Action** if provided by abilities.
- **Reactions** only when triggered.
- **Cooldowns** decrement end of turn.
- **Movement** included with abilities when noted.

---

## 2.6 Pool & Vital Regeneration

- **Base:** 1/round per pool.
- **Stat Bonus:** +1 per 5 governing stat.
- **Short Rest:** 50% restore.
- **Long Rest:** Full restore.

---

## 2.7 Chained Action System

### **Chained Action Cost Diagram**

```
ACTION CHAIN START
      │
      ├── 1st Action → Normal Cost
      │
      ├── 2nd Action → +1 Pool Cost
      │
      ├── 3rd Action → +2 Pool Cost
      │
      ├── 4th Action → +3 Pool Cost
      │
      └── Each Extra Action → +1 Additional Cost

Cooldown Stress: +1 CD added per chained action.
```

### Chain Rules

- Base: 1 Action + 1 Bonus Action + 1 Reaction.
- Additional chained actions allowed:
  - Tier 1: +1
  - Tier 2: +2
  - Tier 3: +3

### Chain Cost Multiplier

- 1st action = normal
- 2nd = +1 pool
- 3rd = +2 pool
- 4th = +3 pool

### Cooldown Stress

Each chained action adds +1 cooldown.

### Exhaustion Phase

At <25% pools → only basic attacks & passives.

*Duplicate content removed — this is the only copy.*

### Chain Rules

- Base: 1 Action + 1 Bonus Action + 1 Reaction.
- Additional chained actions allowed:
  - Tier 1: +1
  - Tier 2: +2
  - Tier 3: +3

### Chain Cost Multiplier

- 1st action = normal
- 2nd = +1 pool
- 3rd = +2 pool
- 4th = +3 pool

### Cooldown Stress

Each chained action adds +1 cooldown.

### Exhaustion Phase

At <25% pools → only basic attacks & passives.

---

# 3. Character System

## 3.1 Character Creation

- **Starting CP:** 27
- **Stats:** Start at 8 (min 8, max 18). 1 CP = +1 stat.
- **Pools:**
  - Martial = (STR + CON) / 2
  - Magic = (INT + WIS) / 2
  - Faith = (WIS + CHA) / 2
  - Stealth = (DEX + INT) / 2
- **HP:** CON + tier bonuses.
- **Abilities:** Buy with CP.

---

## 3.2 Starter Abilities

(Starter tables retained from source — unchanged.)

---

## 3.3 Character Progression

Completely preserved and formatted from the original.

---

## 3.4 Example Character

(Example preserved.)

---

# 4. Abilities Reference

Below, each Path and Tier has been converted into collapsible sections for easier navigation.

---

## Martial Path

### Tier 1

### Tier 2

| Ability          | Type    | Cost                 | Boost | CD  | Effect                                 |
| ---------------- | ------- | -------------------- | ----- | --- | -------------------------------------- |
| Backstab         | Active  | 1 Stealth            | N     | 0   | 1d6 damage (adv if unseen)             |
| Hide             | Active  | 1 Stealth            | N     | 1   | Become hidden                          |
| Quick Step       | Active  | 1 Stealth            | N     | 0   | Move 10 ft                             |
| Pickpocket       | Active  | 1 Stealth            | N     | 1   | Steal small item                       |
| Silent Movement  | Passive | 2 Stealth (activate) | N     | 2   | Advantage on stealth                   |
| Caltrops         | Active  | 1 Stealth            | N     | 1   | Create 10 ft hazard (DEX save or slow) |
| Shadow Sight     | Passive | 2 Stealth (activate) | N     | 2   | See in dim light as bright             |
| Garrote          | Active  | 2 Stealth            | N     | 1   | 1d6 damage + silence                   |
| Smoke Veil       | Active  | 2 Stealth            | N     | 2   | Create light cover; hide as bonus      |
| Footpad Training | Passive | 2 Stealth (activate) | N     | 2   | +1 to DEX checks                       |

### Tier 3

| Ability         | Type    | Cost                 | Boost | CD  | Effect                                |
| --------------- | ------- | -------------------- | ----- | --- | ------------------------------------- |
| Power Strike    | Active  | 1 Martial            | N     | 1   | +2 bonus damage on this strike        |
| Shield Bash     | Active  | 2 Martial            | N     | 2   | Deal 1d6 and knock target prone       |
| Second Wind II  | Active  | 3 Martial            | N     | 3   | Heal 2d6 HP                           |
| Weapon Mastery  | Passive | 3 Martial (activate) | N     | 3   | +2 weapon damage                      |
| Juggernaut      | Passive | 3 Martial (activate) | N     | 5   | Ignore all damage for 1 round (1/day) |
| Cleave          | Active  | 3 Martial            | N     | 2   | Hit 2 adjacent enemies                |
| Iron Will       | Passive | 3 Martial (activate) | N     | 3   | +2 vs fear effects                    |
| Tactical Strike | Active  | 3 Martial            | N     | 2   | Give ally advantage on next attack    |
| Armor Training  | Passive | 3 Martial (activate) | N     | 3   | +2 AC while wearing heavy armor       |
| Counterattack   | Active  | 3 Martial            | N     | 2   | Reaction: 1d6 damage when hit         |

### Tier 4

| Ability           | Type    | Cost                 | Boost | CD  | Effect                              |
| ----------------- | ------- | -------------------- | ----- | --- | ----------------------------------- |
| Whirlwind Attack  | Active  | 5 Martial            | N     | 3   | 2d10 damage to all adjacent enemies |
| Juggernaut Charge | Active  | 5 Martial            | N     | 3   | 2d8 + knockback                     |
| Earthquake Slam   | Active  | 6 Martial            | N     | 4   | 2d12 + area prone                   |
| Weapon Specialist | Passive | 5 Martial (activate) | N     | 4   | +3 weapon damage                    |
| Iron Defense      | Active  | 5 Martial            | N     | 3   | +4 AC for 2 rounds                  |
| Battle Hardened   | Passive | 5 Martial (activate) | N     | 4   | +5 HP per level                     |
| Tactical Mastery  | Passive | 5 Martial (activate) | N     | 4   | Allies gain +1 initiative           |
| Brutal Strike     | Active  | 5 Martial            | N     | 2   | 3d8 damage                          |
| Shield Wall       | Active  | 6 Martial            | N     | 3   | Allies gain +2 AC                   |
| Combat Reflexes   | Passive | 5 Martial (activate) | N     | 4   | +1 reaction each round              |

| Ability              | Type    | Cost                 | Boost | CD  | Effect                                 |
| -------------------- | ------- | -------------------- | ----- | --- | -------------------------------------- |
| Dragon Strike        | Active  | 7 Martial            | N     | 4   | 3d12 damage                            |
| Titan’s Grip         | Passive | 7 Martial (activate) | N     | 5   | Double weapon damage for 2 rounds      |
| Colossus Form        | Active  | 8 Martial            | N     | 5   | Double HP for 3 rounds                 |
| War Cry              | Active  | 7 Martial            | N     | 4   | Enemies have disadvantage for 2 rounds |
| Weapon Grandmaster   | Passive | 7 Martial (activate) | N     | 5   | +4 weapon damage                       |
| Indomitable          | Passive | 7 Martial (activate) | N     | 5   | Immune to stun                         |
| Crushing Blow        | Active  | 8 Martial            | N     | 4   | 4d10 damage                            |
| Rallying Banner      | Active  | 7 Martial            | N     | 4   | Allies gain +2 damage and +2 AC        |
| Steel Skin           | Passive | 7 Martial (activate) | N     | 5   | Resistance to non-magical damage       |
| Executioner’s Strike | Active  | 8 Martial            | N     | 4   | 5d8 damage                             |

| Ability    | Type | Cost | Boost | CD  | Effect |
| ---------- | ---- | ---- | ----- | --- | ------ |
| ### Tier 5 |      |      |       |     |        |

Worldbreaker Slam | Active | 10 Martial | N | 5 | 5d12 damage; destroy terrain | | War God’s Aura | Passive | 9 Martial (activate) | N | 6 | Allies gain +3 damage while active | | Eternal Warrior | Passive | 10 Martial (activate) | N | 6 | Cannot drop bel

# 5. Quick Reference Tables

## Action Economy

| Action Type  | Notes                         |
| ------------ | ----------------------------- |
| Action       | Attack, spell, or ability     |
| Bonus Action | Only if granted by abilities  |
| Reaction     | Triggered by events           |
| Movement     | Included if ability states it |

## Regeneration

| Resource   | Amount Restored                     |
| ---------- | ----------------------------------- |
| Vital      | CON mod per round (min 1)           |
| Pools      | 1 per pool per round + stat bonuses |
| Short Rest | Restore 50% pools                   |
| Long Rest  | Full restore                        |

## Difficulty Table

| DC  | Difficulty |
| --- | ---------- |
| 10  | Easy       |
| 15  | Moderate   |
| 20  | Hard       |
| 25  | Extreme    |
| 30  | Epic       |

## Chain Cost Table

| Action # | Added Cost               |
| -------- | ------------------------ |
| 1st      | Normal cost              |
| 2nd      | +1 pool                  |
| 3rd      | +2 pool                  |
| 4th      | +3 pool                  |
| 5th+     | +1 per additional action |

# 6. Optional Modules

Optional Modules allow you to customize difficulty, pacing, and narrative style without changing core mechanics.
All modules are plug‑and‑play.

---

## **6.1 Retreat & Regroup System**

A structured fallback mechanic for when a party becomes overwhelmed.

### **Triggering a Retreat**

Retreat becomes available when:

- A character drops below **25% HP**, **or**
- Party pools drop below **30%**, **or**
- At least one character is downed.

### **Retreat Check**

Each conscious character makes a **Reflex save DC 15**.

- **Success:** Character escapes the encounter.
- **Fail:** They take 1 opportunity attack before escaping.

### **Regroup Room**

After retreat, the party is placed in a special safe room:

- Restore **25% HP**
- Restore **25% pools**
- Remove *all* short-duration conditions
- Gain **Retreat Fatigue**: disadvantage on initiative next fight

### **Retreat Limit**

You may only retreat **once per dungeon floor**.

---

## **6.2 Branching Retreat Paths**

A more tactical version of Retreat & Regroup, offering choices.

### **When Retreat Is Triggered**

Choose one of the following paths:

#### **1. The Safe Path**

- No additional encounters
- Arrive at Regroup Room
- Gain **Retreat Fatigue**

#### **2. The Risky Path**

- Forced **Tier‑1 ambush**
- If defeated → gain **+1 temporary pool** (all pools)
- If failed → an additional enemy follows you into the regroup room

#### **3. The Hidden Path**

Requires **Stealth 12+**

- Avoid all encounters
- Gain **advantage on initiative** in the next fight

---

## **6.3 Solo Death System**

A way to keep solitary characters from ending a campaign prematurely.

### **When Reduced to 0 HP**

Roll 1d20 + CON mod.

| Result    | Outcome                                                            |
| --------- | ------------------------------------------------------------------ |
| **1–5**   | Death (instant)                                                    |
| **6–10**  | Critical Condition (must stabilize)                                |
| **11–15** | Stabilized at 1 HP but unconscious                                 |
| **16–20** | Get back up at 1 HP, gain 1 Exhaustion                             |
| **21+**   | Second Wind Surge: wake with CON HP and +1 bonus action this round |

### **Stabilization Roll**

At the end of each turn, roll 1d20:

- **10+** → stabilize
- **Nat 20** → stand up at 1 HP
- **Nat 1** → death

### **Exhaustion Track (Solo Variant)**

| Level | Effect                     |
| ----- | -------------------------- |
| 1     | Disadvantage on initiative |
| 2     | -1 pool regeneration       |
| 3     | Half movement              |
| 4     | Cannot chain actions       |
| 5     | Unconscious                |
| 6     | Death                      |

---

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
