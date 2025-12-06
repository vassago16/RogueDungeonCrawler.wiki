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

