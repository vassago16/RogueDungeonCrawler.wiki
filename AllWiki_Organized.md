***
# Rogue Dungeon Crawler — Organized Reference
***

## Table of Contents

1. **Core Mechanics** – Overview, Basic Combat, Chained Action System, Pool Regeneration
2. **Character System** – Character Creation, Progression, Starter Abilities, Example Character
3. **Ability Reference** – Full tier conversions for all paths (Martial, Magic, Faith, Stealth)
4. **Quick Reference** – Bonus actions, common ability tables
5. **Optional Modules** – Retreat mechanics, branching paths, solo death system

---

# Core Mechanics

## Overview

This single-file reference collects core mechanics, pools, and common rules used across the wiki.

- **Vital Regeneration:** Heal CON modifier HP per round (minimum 1). Stacks with consumables and Second Wind. Does not trigger at 0 HP. Cannot exceed max HP.
- **Pool Refill:** Base refill is 1 point per round; stat bonus: +1 per round for every 5 points in governing stats. Short Rest: restore 50% of each pool. Long Rest: restore all pools.

### Combat Timing (quick tracker)

| Round | Actions Taken | Martial Pool | Magic Pool | Faith Pool | Stealth Pool | Cooldowns Active |
|-------|---------------|--------------|------------|-----------:|--------------:|------------------|
| 1     | [Action(s)]   | [Start → End]| [Start → End]| [Start → End]| [Start → End]| [Ability (X rounds left)] |

## Basic Combat

This section summarizes core combat mechanics: attack rolls, damage, armor, saves, checks, advantage, and turn/timing rules.

### Attack rolls and damage

- **Melee attack roll:** Roll 1d20 + STR modifier + attack roll bonuses (e.g., Weapon Focus, Arcane Domination). Hit if total ≥ target AC.

- **Modifier formula:** stat mod = floor((STAT - 10) / 2).

- **Ranged attack roll:** Roll 1d20 + DEX modifier + attack roll bonuses. Hit if total ≥ AC.

- **Finesse melee:** If an item/ability grants finesse, you may use DEX instead of STR for attack and damage.

- **Spell attack:** Roll 1d20 + casting stat modifier (INT for Arcane; WIS for Faith) + spell attack bonuses. Hit if total ≥ AC.

- **Damage (melee):** Weapon damage dice + STR modifier + listed ability bonuses (e.g., Power Strike adds dice, Weapon Mastery adds flat damage). If an ability specifies different dice or doubles damage, follow the ability text and then add STR unless the ability states otherwise.

- **Damage (ranged):** Weapon damage dice + DEX modifier.

- **Damage (spells):** Use the spell’s listed dice; add spell damage bonuses when specified (e.g., Arcane Precision, Spell Mastery).

- **Critical hits:** Natural 20 = critical. Double the attack's damage dice (do not double flat modifiers), then apply on-hit riders. Natural 1 = automatic miss.

- **Armor interaction:** "Ignores armor" bypasses armor and shield bonuses to AC but not base 10 or other non-armor AC bonuses. Apply resistances or damage reductions after rolling damage.

### Armor class and initiative

- **Armor Class (AC):** AC = 10 + Armor bonus + Shield bonus + DEX mod + misc AC bonuses.

- **+AC effects:** Abilities like Guard Stance, Mage Armor, Iron Defense add to misc AC bonuses.

- **Initiative:** Initiative = 1d20 + DEX mod + initiative bonuses. Advantage/disadvantage on initiative follows the standard advantage rules.

- **Turn order:** Determine at combat start; ties resolved by higher DEX mod, then re-roll if still tied.

### Saving throws and spell DCs

- **Saves:** Fortitude (CON), Reflex (DEX), Will (WIS). Use these for poisons, area hazards, and mind effects respectively.

- **Making a save:** Roll 1d20 + save modifier (stat mod) + bonuses from abilities or equipment.

- **Spell / effect DC:** Spell DC = 10 + casting stat mod + DC bonuses (if any). Use INT for Arcane spells and WIS for Faith spells.

- **On success:** The target takes listed reduced effect (e.g., half damage) or negates the effect if the ability spells that out.

### Stat checks and difficulty classes

- **Ability check:** Roll 1d20 + relevant stat modifier + situational/tool bonuses. Meet or beat the DC to succeed.

- **Contested checks:** Both parties roll 1d20 + modifiers; higher total wins (ties favor defender).

- **Suggested DC tiers:**

	- Easy: 10
	- Moderate: 15
	- Hard: 20
	- Extreme: 25
	- Epic: 30

- **Passive scores:** Use 10 + WIS mod + bonuses for passive sensing checks.

### Advantage and disadvantage

- **Advantage:** Roll 2d20, take the higher. Granted by specific effects (e.g., Battle Awareness).

- **Disadvantage:** Roll 2d20, take the lower. Applied by effects such as War Cry.

- **Stacking:** Multiple instances do not stack; one advantage and one disadvantage cancel to a normal roll.

### Turn structure and timing integration

- **Round structure:** Each round you may take 1 action. Bonus actions require a listed ability that grants one. Reactions trigger only when allowed (e.g., Counterattack).

- **Cooldowns:** When you use an ability, set its cooldown in rounds; decrement at the end of your turns. Abilities cannot be used while on cooldown.

- **Pools and upkeep:** Spend pool points to activate abilities. Passives that are activated may require a per-round maintain cost as listed.

- **Regeneration and rests:** Follow Vital Regeneration and Pool Refill rules elsewhere in this file. Regeneration does not trigger at 0 HP.

- **Movement:** Abilities that grant movement (e.g., Juggernaut Charge, Blink Step) resolve positioning as part of the same action unless stated otherwise.

---

## 🔗 Chained Action System

### 📜 Core Concept

* Each round, a player may attempt **multiple actions** (Attack, Bonus Action, Reaction, Utility).
* Chaining actions **increases pool spend** and **stresses cooldowns**, pushing players toward exhaustion.
* The system rewards **variety** (different abilities chained together) and punishes **spamming one move**.

### ⚔️ Action Chain Rules

* **Base Actions per Round:** 1 Action + 1 Bonus Action + 1 Reaction (if triggered).

* **Chain Slots:** Players may add **extra actions** by spending pool points aggressively.

	* **Tier 1:** Max 2 chained actions per round.
	* **Tier 2:** Max 3 chained actions per round.
	* **Tier 3:** Max 4 chained actions per round.

* **Chain Cost Multiplier:**

	* 1st action = normal cost.
	* 2nd chained action = +1 pool cost.
	* 3rd chained action = +2 pool cost.
	* 4th chained action = +3 pool cost.

* **Cooldown Stress:**

	* Each chained action adds **+1 round to cooldown** of that ability.
	* Example: Heavy Swing (CD 1) used as 2nd chained action → CD becomes 2.

### 🛡️ Survival & Recharge

* **Exhaustion Phase:** When pools drop below 25%, player can only use **basic attacks** and **passives**.
* **Recharge Opportunities:**
	* Short Rest (Shrine, Safe Room) → restore 50% pools.
	* Long Rest (Tier break) → full restore.
	* Consumables (potions, scrolls) → restore specific pools.

### 🎯 Example — Tier 2 Combat Round

You vs Skeleton Champion (HP 40).

* **Action 1:** Improved Power Strike (4 Martial). Damage 2d10+STR = 17. Champion HP = 23.
* **Action 2 (Chain):** Heavy Swing (2 Martial +1 chain cost = 3). Damage 1d8+STR = 12. Champion HP = 11.
* **Bonus Action:** Quick Strike (0 cost). Damage 1d6+STR = 9. Champion slain.
* **Total Spend:** 7 Martial in one round.
* **Cooldown Stress:** Heavy Swing CD 1 → CD 2.

👉 You burned nearly half your Martial pool in one round. If you keep chaining, you'll hit exhaustion quickly, forcing you to **survive until recharge**.

### 🧩 Why This Works

* **Encourages variety:** Players need multiple abilities to chain effectively.
* **Pushes pool spend:** Big burst turns drain resources, creating tension.
* **Cooldown stress:** Prevents spamming one ability.
* **Survival loop:** Players must endure downtime until recharge, making dungeon pacing more dramatic.

---

## 🔋 Pool Regeneration Rules

* **Base refill:** 1 point per round (for every pool).
* **Stat bonus:** +1 per round for every 5 points in the governing stats.
* **Short Rest:** Restores 50% of each pool.
* **Long Rest:** Restores all pools.

---

# Character System

## Character Creation

This module extends the Rogue Dungeon Crawler ruleset with a **tactical withdrawal mechanic**.  
It is **not part of the core system** but can be adopted as a house rule to add survival tension.

---

---

### 📜 Retreat Action
- **Declaration:** At the start of your turn, declare a retreat attempt.
- **Check:** Roll a contested check (Player DEX vs Enemy Reflex).
  - Success → Retreat succeeds.
  - Failure → Enemies gain **free attacks of opportunity**.

---

### 🛡️ Regroup Phase
- On success, the player withdraws to the **last Rest Chamber or Checkpoint**.
- **Resource Reset:**
  - HP restored to **50% of max**.
  - Pools restored to **50% of max**.
  - All cooldowns cleared.
- **Dungeon State:** Enemies remain alive and dungeon layout persists.

---

### ⚠️ Costs & Consequences
- **XP Penalty:** Lose **25% of XP earned in the current run**.
- **Shade Risk:** If retreat occurs with <25% pools remaining, roll a **Will save DC 15**.
  - Success → Retreat holds.
  - Failure → Retreat collapses into a **Shade Room duel**.

---

### 🎯 Design Notes (Retreat)

- **Purpose:** Provides a panic button for solo players besides consumables.
- **Balance:** Retreat is possible but costly, preserving rogue‑lite tension.
- **Integration:** Works alongside existing Short Rest, Long Rest, and Consumable recovery rules.
- **Flavor:** Adds narrative drama — fleeing through corridors, regrouping at shrines, or collapsing at checkpoints.

---

## 🏰 Optional Module: Branching Retreat Paths

This module expands dungeon flow by allowing **alternate paths** to appear when a player retreats.  
It adds risk/reward tension: bypassing a room but facing harder encounters.

---

### 📜 Path Discovery
- **Trigger:** When a player retreats from a room, roll to check if an alternate path is found.
- **Discovery Chance:** Roll 1d100.
  - 01–40 → No alternate path (forced to regroup at checkpoint).
  - 41–80 → Alternate path discovered.
  - 81–100 → Secret path discovered (rare, harder but with bonus loot).

---

### 🛡️ Alternate Path Rules
- **Bypass:** The player skips the room they retreated from.
- **Harder Encounters:** All rooms on the new path are upgraded:
  - Traps deal +1 die of damage (e.g., 2d6 → 3d6).
  - Monsters gain +25% HP and +1 to attack rolls.
  - Ambush frequency increases (20% → 40%).
- **XP Scaling:** Encounters on alternate paths award +25% XP to reflect higher danger.

---

### ⚠️ Secret Path Variant
- **Discovery (81–100):** Secret path unlocked.
- **Rules:**
  - Encounters are **elite versions** (monsters +50% HP, bosses +100% HP).
  - Traps impose disadvantage on saves.
  - Guaranteed **rare loot cache** at the end.
- **XP Scaling:** +50% XP per encounter.

---

### 🎲 Integration with Dungeon Guide
- **Room Table Addition:**  
  - Alternate Path (special) may replace a Rest Chamber when retreat succeeds.  
  - Frequency: 1 per dungeon run maximum.  
- **Narrative Flavor:** Corridors split, hidden doors open, or collapsing walls reveal new tunnels.

---

### 🎯 Design Notes (Branching Paths)

- **Purpose:** Adds branching tension and replayability.  
- **Balance:** Alternate paths are harder but reward more XP/loot.  
- **Player Agency:** Retreat becomes a gamble — regroup safely or risk a harder alternate route.  
- **Rogue‑lite Loop:** Keeps dungeon unpredictable while preserving pacing rules.

---

## 💀 Optional Module: Solo Player Death

### Mechanics

- **Dead Player:** The actual character who just fell in the dungeon. Pulled into the Shade Room upon death. Fights at half HP/pools (weakened state).

- **Mortis (Player-Shade):** The shadow entity born from the Dead Player's stats, pools, and abilities. Always starts at full HP/pools. Represents the inevitability of death — the player must overcome it to rise again.

### Duel Outcomes

- **Dead Player defeats Mortis → "Rise from the dead."**
  - Respawn exactly where they fell.
  - HP/pools reset to half.
  - Unspent CP/XP reclaimed.
  - Dungeon state continues (boss/enemies keep current HP).

- **Mortis defeats Dead Player → "Dragged into death."**
  - Respawn at the last checkpoint (first room of previous tier).
  - All CP/XP from that run lost permanently.
  - Dungeon resets fully.

---
# 🔗 Chained Action System

#### 📜 Core Concept

* Each round, a player may attempt **multiple actions** (Attack, Bonus Action, Reaction, Utility).
* Chaining actions **increases pool spend** and **stresses cooldowns**, pushing players toward exhaustion.
* The system rewards **variety** (different abilities chained together) and punishes **spamming one move**.

#### ⚔️ Action Chain Rules

* **Base Actions per Round:** 1 Action + 1 Bonus Action + 1 Reaction (if triggered).

* **Chain Slots:** Players may add **extra actions** by spending pool points aggressively.

	* **Tier 1:** Max 2 chained actions per round.
	* **Tier 2:** Max 3 chained actions per round.
	* **Tier 3:** Max 4 chained actions per round.

* **Chain Cost Multiplier:**

	* 1st action = normal cost.
	* 2nd chained action = +1 pool cost.
	* 3rd chained action = +2 pool cost.
	* 4th chained action = +3 pool cost.

* **Cooldown Stress:**

	* Each chained action adds **+1 round to cooldown** of that ability.
	* Example: Heavy Swing (CD 1) used as 2nd chained action → CD becomes 2.

#### 🛡️ Survival & Recharge

* **Exhaustion Phase:** When pools drop below 25%, player can only use **basic attacks** and **passives**.
* **Recharge Opportunities:**
	* Short Rest (Shrine, Safe Room) → restore 50% pools.
	* Long Rest (Tier break) → full restore.
	* Consumables (potions, scrolls) → restore specific pools.

#### 🎯 Example — Tier 2 Combat Round

You vs Skeleton Champion (HP 40).

* **Action 1:** Improved Power Strike (4 Martial). Damage 2d10+STR = 17. Champion HP = 23.
* **Action 2 (Chain):** Heavy Swing (2 Martial +1 chain cost = 3). Damage 1d8+STR = 12. Champion HP = 11.
* **Bonus Action:** Quick Strike (0 cost). Damage 1d6+STR = 9. Champion slain.
* **Total Spend:** 7 Martial in one round.
* **Cooldown Stress:** Heavy Swing CD 1 → CD 2.

👉 You burned nearly half your Martial pool in one round. If you keep chaining, you’ll hit exhaustion quickly, forcing you to **survive until recharge**.

#### 🧩 Why This Works

* **Encourages variety:** Players need multiple abilities to chain effectively.
* **Pushes pool spend:** Big burst turns drain resources, creating tension.
* **Cooldown stress:** Prevents spamming one ability.
* **Survival loop:** Players must endure downtime until recharge, making dungeon pacing more dramatic.
Essentials for creating a character and a compact, tabular view of starter abilities.

# Rules

- Starting CP: 27 Character Points (CP).
- Stats: Begin at 8; minimum 8; maximum 18; cost: 1 CP = +1 stat point.
- Pools (derived, not purchased): Martial = STR ÷ 2; Magic = INT ÷ 2; Faith = WIS ÷ 2; Stealth = DEX ÷ 2 (round down, minimum pool = 1).
- HP: HP = CON + tier bonuses (+2 at Lv 5, +2 at Lv 10, +2 at Lv 15).
- Abilities: Purchase cost = activation cost (1–5 CP). No free abilities at creation.
- Banking CP: You may bank CP; unspent CP are lost if you die and fail in the Shade Room.

# Character Creation Steps (concise)

1. Distribute points across six core stats (STR, DEX, CON, INT, WIS, CHA). Min 8 / max 18.
2. Calculate derived pools:

| Pool | Formula |
|------|---------|
| Martial | (STR + CON) ÷ 2 |
| Magic   | (INT + WIS) ÷ 2 |
| Faith   | (WIS + CHA) ÷ 2 |
| Stealth | (DEX + INT) ÷ 2 |

3. Choose starting equipment (weapon, light armor, basic items).

## Starter Abilities (CP costs converted to tables)

## Character Progression

The table below summarizes XP thresholds, unlocks, and Character Points (CP) awarded by tier and level.

| Tier | Level (overall) | XP Threshold | Unlock / Notes | CP Earned |
|---:|---:|---:|---|---:|
| Tier 1 — Novice | L1 (1) | 0 XP | Character creation, starter abilities, basic gear | 0 |
| Tier 1 — Novice | L2 (2) | 100 XP | Unlock 1 new active ability | 1 |
| Tier 1 — Novice | L3 (3) | 250 XP | Unlock 1 reaction ability, minor loot upgrade | 1 |
| Tier 1 — Novice | L4 (4) | 500 XP | Unlock 1 bonus action, pool increase (+2) | 1 |
| Tier 1 — Novice | L5 (5) | 1,000 XP | Tier 1 capstone ability, access to Tier 2 loot | 2 |
| **Tier 1 Total** | — | — | — | **5** |
| Tier 2 — Adept | L1 (6) | 1,500 XP | Unlock advanced active ability | 2 |
| Tier 2 — Adept | L2 (7) | 2,250 XP | Unlock advanced reaction, pool increase (+3) | 1 |
| Tier 2 — Adept | L3 (8) | 3,250 XP | Unlock advanced bonus action, mid‑tier loot | 1 |
| Tier 2 — Adept | L4 (9) | 4,500 XP | Passive ability unlock, pool increase (+4) | 1 |
| Tier 2 — Adept | L5 (10) | 6,000 XP | Tier 2 capstone ability, access to Tier 3 loot | 2 |
| **Tier 2 Total** | — | — | — | **7** |
| Tier 3 — Master | L1 (11) | 8,000 XP | Unlock ultimate active ability | 2 |
| Tier 3 — Master | L2 (12) | 10,500 XP | Unlock ultimate reaction, pool increase (+5) | 1 |
| Tier 3 — Master | L3 (13) | 13,500 XP | Unlock ultimate bonus action, legendary loot | 1 |
| Tier 3 — Master | L4 (14) | 17,000 XP | Passive mastery unlock, pool increase (+6) | 1 |
| Tier 3 — Master | L5 (15) | 21,000 XP | Tier 3 capstone ability, end‑game raid access | 3 |
| **Tier 3 Total** | — | — | — | **8** |

| **Grand Total (Level 15)** | — | — | — | **20 CP** |

Notes: +5 base HP per Tier level‑up (add CON modifier to the gain). Use CP to raise stats or unlock path‑specific perks.

#### Martial Path (starter options)

| Ability | Cost (CP) | Boost | Cooldown | Effect |
|---|---:|:--:|---:|---|
| Power Strike | 1 CP | N | 1 round | +2 damage once/turn |
| Shield Bash | 2 CP | N | 2 rounds | Knock prone on hit |
| Whirlwind | 3 CP | N | 3 rounds | Attack all adjacent enemies |
| Battle Cry | 3 CP | N | 3 rounds | Allies gain +2 damage for 1 round |
| Juggernaut | 5 CP | N | 5 rounds | Once/day ignore all damage for 1 round |

#### Magic Path (starter options)

| Ability | Cost (CP) | Boost | Cooldown | Effect | Resolution |
|---|---:|:--:|---:|---:|---|
| Magic Missile | 1 CP | N | 1 round | Auto-hit 1d4 damage (1 missile per 2 levels) | Auto-hit (no roll) |
| Fireball | 2 CP | Y | 2 rounds | AoE 2d6 damage + X times boost | Save-based (targets Reflex vs Spell DC) |
| Arcane Shield | 2 CP | N | 2 rounds | Reduce damage by half for 1 round | Utility (defense, no roll) |
| Teleport | 3 CP | N | 3 rounds | Move anywhere in room | Utility (movement, no roll) |
| Meteor Storm | 5 CP | N | 5 rounds | Once/day 6d6 AoE | Save-based (targets Reflex vs Spell DC) |

#### Faith Path (starter options)

| Ability | Cost (CP) | Boost | Cooldown | Effect | Resolution |
|---|---:|:--:|---:|---:|---|
| Heal | 1 CP | N | 1 round | Restore 1d6 HP | Auto-hit (ally, no roll) |
| Bless | 2 CP | N | 2 rounds | Ally gains +2 to rolls for 1 round | Utility (buff, no roll) |
| Revive | 3 CP | N | 3 rounds | Bring ally back at 1 HP | Utility (special effect, no roll) |
| Divine Smite | 3 CP | N | 3 rounds | +2d6 radiant damage | Attack-roll (1d20 + WIS vs AC) |
| Miracle | 5 CP | N | 5 rounds | Once/day negate death (self or ally) | Passive/Utility (triggered effect, no roll) |

#### Stealth Path (starter options)

| Ability | Cost (CP) | Boost | Cooldown | Effect |
|---|---:|:--:|---:|---|
| Sneak Attack | 1 CP | N | 1 round | +1d6 damage when hidden |
| Quick Step | 2 CP | N | 2 rounds | Bonus move, avoid opportunity attacks |
| Trap Trigger | 2 CP | N | 2 rounds | Reaction: trigger trap early |
| Phantom Cloak | 3 CP | N | 3 rounds | Invisibility once/day |
| Assassin’s Mark | 5 CP | N | 5 rounds | Once/day auto-crit Sneak Attack |

## Character Example

### STACK0V3RFL0W (Level 8 Adept, Tier 2/3 Hybrid)

#### Attributes

- STR: 17 (+3)
- DEX: 12 (+1)
- CON: 14 (+2)
- INT: 8 (-1)
- WIS: 8 (-1)
- CHA: 8 (-1)

#### Derived

- HP: 26/26 (base) → 40/40 with Endurance active
- AC: 19 (Dragonhide Bulwark equipped)
- Initiative: +1
- Vital Regeneration: 3 HP/round

#### Resource Pools

- Martial: 16/16
- Magic: 4/4
- Faith: 4/4
- Stealth: 6/6

#### Abilities (summary)

- Quick Strike (1 Martial | 1d6 dmg)
- Parry (2 Martial | negate 1d6 dmg)
- Counterattack (3 Martial | Reaction | 1d6 + weapon strike | CD 2)
- Power Strike (3 Martial | 2d8, ignores armor | CD 2)
- Second Wind II (3 Martial | heal 2d6 | CD 3)

#### Equipment (summary)

- Emberfang Greatblade (T2): 2d8 + STR | crit: +1d8 fire
- Dragonhide Bulwark (T3): +3 AC | -3 fire dmg per hit | ignore 1 crit/long rest
- Shadowfang Dagger: 1d6 + DEX | crit siphon 1 HP

---

# Ability Reference

The original wiki contains pre-made ability tables — these are retained below as quick-reference. They are already tabular and kept as-is.

## Quick Reference Tables

### Martial Abilities (Strength + Constitution)

| Ability | Cost (Martial Points) | Boost | Cooldown | Effect |
|---|---:|:--:|---:|---|
| Power Strike | 1 CP | N | 1 round | +2 damage once/turn |
| Whirlwind Attack | 3 | N | 2 rounds | Strike all adjacent enemies |
| Shield Bash | 2 CP | N | 2 rounds | Knock prone on hit |
| Second Wind | 3 | N | 2 rounds | Heal 1d8 HP |
| Juggernaut Charge | 4 | N | 3 rounds | Move + attack in one action, deal +1d8 damage |

### Magic Abilities (Intelligence + Wisdom)

| Ability | Cost (Magic Points) | Boost | Cooldown | Effect |
|---|---:|:--:|---:|---|
| Magic Missile | 1 CP | N | 1 round | Auto-hit 1d4 damage (1 missile per 2 levels) |
| Elemental Bolt | 3 | N | 2 rounds | 1d8 damage + status (burn, slow, shock) |
| Arcane Shield | 2 CP | N | 2 rounds | Reduce damage by half for 1 round |
| Blink Step | 4 | N | 3 rounds | Teleport 10 ft |
| Mana Surge | 5 | N | 4 rounds | Restore 1d4 spent points in Magic pool |

## Bonus Actions (sample)

The wiki contains tiered bonus-action lists. Below is a compact table for Tier 1 Martial bonus actions (others can be converted on request).

| Tier | Ability | Cost | Boost | Cooldown | Effect |
|---:|---|---:|:--:|---:|---|
| 1 | Quick Guard | 1 Martial | N | 1 | +1 AC until next turn |
| 1 | Weapon Shift | 1 Martial | N | 0 | Swap weapon without penalty |
| 1 | Battle Shout | 2 Martial | N | 2 | Allies +1 damage this round |
| 1 | Brace | 1 Martial | N | 1 | Resist knockback |
| 1 | Quick Strike | 1 Martial | N | 0 | 1d4 damage |

## Full Tier Conversions (All Paths)

Below are the tiered abilities converted from numbered lists into tables for every path and bonus-action set.

---

# Optional Modules

These systems are **not part of the core system** but can be adopted as house rules to enhance specific play experiences.

---

## ⚔️ Optional Module: Retreat & Regroup Rules

Below are the tiered abilities converted from numbered lists into tables for every path and bonus-action set.

### ⚔️ Martial Path — Tiers 1–5

#### Tier 1 (Basic)

| Ability | Type | Cost | Boost | Cooldown | Effect |
|---|---|---:|:--:|---:|---|
| Quick Strike | Active | 1 Martial | N | 0 | 1d4 damage |
| Guard Stance | Passive | Activate 2 Martial | N | Maintain 1/round, CD 2 | +2 AC |
| Power Grip | Passive | Activate 2 Martial | N | Maintain 1/round, CD 2 | +1 weapon damage |
| Trip Attack | Active | 2 Martial | N | CD 1 | Knock target prone |
| Rally Cry | Active | 2 Martial | N | CD 2 | Allies +1 damage for 1 round |
| Shield Tap | Active | 1 Martial | N | CD 1 | 1d4 damage, disadvantage next roll |
| Endurance | Passive | Activate 2 Martial | N | Maintain 1/round, CD 3 | +2 HP per level |
| Weapon Focus | Passive | Activate 2 Martial | N | Maintain 1/round, CD 2 | +1 attack rolls |
| Heavy Swing | Active | 2 Martial | N | CD 1 | 1d8 damage |
| Battle Awareness | Passive | Activate 2 Martial | N | Maintain 1/round, CD 2 | Advantage on initiative |

#### Tier 2 (Advanced)

| Ability | Type | Cost | Boost | Cooldown | Effect |
|---|---|---:|:--:|---:|---|
| Power Strike | Active | 1 CP | N | 1 round | +2 damage once/turn |
| Shield Bash | Active | 2 CP | N | 2 rounds | Knock prone on hit |
| Second Wind II | Active | 3 Martial | N | CD 3 | Heal 2d6 HP |
| Weapon Mastery | Passive | Activate 3 Martial | N | Maintain 2/round, CD 3 | +2 damage with chosen weapon |
| Juggernaut | Passive | Activate 3 Martial | N | 5 rounds | Once/day ignore all damage for 1 round |
| Cleave | Active | 3 Martial | N | CD 2 | Hit 2 adjacent enemies |
| Iron Will | Passive | Activate 3 Martial | N | Maintain 2/round, CD 3 | +2 saves vs fear |
| Tactical Strike | Active | 3 Martial | N | CD 2 | Ally gains advantage |
| Armor Training | Passive | Activate 3 Martial | N | Maintain 2/round, CD 3 | +2 AC in heavy armor |
| Counterattack | Active | 3 Martial | N | CD 2 | Reaction: 1d6 damage |

#### Tier 3 (Elite)

| Ability | Type | Cost | Boost | Cooldown | Effect |
|---|---|---:|:--:|---:|---|
| Whirlwind Attack | Active | 5 Martial | N | CD 3 | 2d10 AoE |
| Juggernaut Charge | Active | 5 Martial | N | CD 3 | 2d8 + knockback |
| Earthquake Slam | Active | 6 Martial | N | CD 4 | 2d12 + prone |
| Weapon Specialist | Passive | Activate 5 Martial | N | Maintain 3/round, CD 4 | +3 damage |
| Iron Defense | Active | 5 Martial | N | CD 3 | +4 AC for 2 rounds |
| Battle Hardened | Passive | Activate 5 Martial | N | Maintain 3/round, CD 4 | +5 HP per level |
| Tactical Mastery | Passive | Activate 5 Martial | N | Maintain 3/round, CD 4 | Allies +1 initiative |
| Brutal Strike | Active | 5 Martial | N | CD 2 | 3d8 damage |
| Shield Wall | Active | 6 Martial | N | CD 3 | Allies +2 AC |
| Combat Reflexes | Passive | Activate 5 Martial | N | Maintain 3/round, CD 4 | +1 reaction per round |

#### Tier 4 (Legendary)

| Ability | Type | Cost | Boost | Cooldown | Effect |
|---|---|---:|:--:|---:|---|
| Dragon Strike | Active | 7 Martial | N | CD 4 | 3d12 damage |
| Titan’s Grip | Passive | Activate 7 Martial | N | Maintain 4/round, CD 5 | Double weapon damage for 2 rounds |
| Colossus Form | Active | 8 Martial | N | CD 5 | Double HP for 3 rounds |
| War Cry | Active | 7 Martial | N | CD 4 | Enemies disadvantage for 2 rounds |
| Weapon Grandmaster | Passive | Activate 7 Martial | N | Maintain 4/round, CD 5 | +4 damage |
| Indomitable | Passive | Activate 7 Martial | N | Maintain 4/round, CD 5 | Immune to stun |
| Crushing Blow | Active | 8 Martial | N | CD 4 | 4d10 damage |
| Rallying Banner | Active | 7 Martial | N | CD 4 | Allies +2 damage, +2 AC |
| Steel Skin | Passive | Activate 7 Martial | N | Maintain 4/round, CD 5 | Resistance to non-magical damage |
| Executioner’s Strike | Active | 8 Martial | N | CD 4 | 5d8 damage |

#### Tier 5 (Ultimate)

| Ability | Type | Cost | Boost | Cooldown | Effect |
|---|---|---:|:--:|---:|---|
| Worldbreaker Slam | Active | 10 Martial | N | CD 5 | 5d12 damage, terrain destruction |
| War God’s Aura | Passive | Activate 9 Martial | N | Maintain 5/round, CD 6 | Allies +3 damage |
| Eternal Warrior | Passive | Activate 10 Martial | N | Maintain 5/round, CD 6 | Cannot drop below 1 HP once/day |
| Colossus Smash | Active | 9 Martial | N | CD 5 | 6d10 damage |
| Battle Lord | Passive | Activate 9 Martial | N | Maintain 5/round, CD 6 | Allies +2 initiative |
| Weapon Legend | Passive | Activate 9 Martial | N | Maintain 5/round, CD 6 | +5 damage |
| Final Stand | Active | 10 Martial | N | CD 5 | Double damage until end of combat |
| Iron Titan | Passive | Activate 10 Martial | N | Maintain 5/round, CD 6 | +10 AC for 3 rounds once/day |
| Blood Frenzy | Active | 9 Martial | N | CD 4 | Gain +2 damage per hit |
| Keeper’s Judgment | Active | 10 Martial | N | CD 5 | 6d12 damage |

### 🔮 Magic Path — Tiers 1–5

#### Tier 1 (Basic)

| Ability | Type | Cost | Boost | Cooldown | Effect | Resolution |
|---|---|---:|:--:|---:|---:|---|
| Arcane Bolt | Active | 1 Magic | N | CD 0 | 1d6 damage |  |
| Minor Illusion | Active | 2 Magic | N | CD 1 | Enemy disadvantage next roll |  |
| Mana Focus | Passive | Activate 2 Magic | N | Maintain 1/round, CD 2 | +1 pool regen |  |
| Frost Spark | Active | 2 Magic | N | CD 1 | 1d4 cold + Slow |  |
| Arcane Insight | Passive | Activate 2 Magic | N | Maintain 1/round, CD 2 | +1 spell attack |  |
| Flame Touch | Active | 2 Magic | N | CD 1 | 1d6 fire damage |  |
| Spell Shield | Passive | Activate 2 Magic | N | Maintain 1/round, CD 2 | +1 AC vs spells |  |
| Shock Jolt | Active | 2 Magic | N | CD 1 | 1d6 lightning damage |  |
| Mage Armor | Active | 2 Magic | N | CD 2 | +2 AC for 1 round |  |
| Arcane Awareness | Passive | Activate 2 Magic | N | Maintain 1/round, CD 2 | Advantage on perception |  |

#### Tier 2 (Advanced)

| Ability | Type | Cost | Boost | Cooldown | Effect | Resolution |
|---|---|---:|:--:|---:|---:|---|
| Flame Wave | Active | 3 Magic | N | CD 2 | 2d6 fire AoE |  |
| Arcane Shield | Active | 2 CP | N | 2 rounds | Reduce damage by half for 1 round | Utility (defense, no roll) |
| Frost Shard | Active | 3 Magic | N | CD 2 | 1d8 cold + Slow |  |
| Lightning Arc | Active | 3 Magic | N | CD 2 | 2d6 lightning damage |  |
| Mana Efficiency | Passive | Activate 3 Magic | N | Maintain 2/round, CD 3 | -1 cost to spells |  |
| Arcane Precision | Passive | Activate 3 Magic | N | Maintain 2/round, CD 3 | +2 spell damage |  |
| Fireball | Active | 2 CP | Y | 2 rounds | AoE 2d6 damage + X times boost | Save-based (targets Reflex vs Spell DC) |
| Counterspell | Active | 3 Magic | N | CD 2 | Cancel enemy spell |  |
| Arcane Recovery | Passive | Activate 3 Magic | N | Maintain 2/round, CD 3 | +1 pool regen per round |  |
| Magic Missile | Active | 1 CP | N | 1 round | Auto-hit 1d4 damage (1 missile per 2 levels) | Auto-hit (no roll) |

#### Tier 3 (Elite)

| Ability | Type | Cost | Boost | Cooldown | Effect | Resolution |
|---|---|---:|:--:|---:|---:|---|
| Meteor Strike | Active | 6 Magic | N | CD 3 | 3d10 fire AoE | Save-based (targets Reflex vs Spell DC) |
| Chain Lightning | Active | 5 Magic | N | CD 3 | 2d10 damage, jumps 3 targets |  |
| Arcane Surge | Active | 5 Magic | N | CD 3 | Restore 1d6 pool points |  |
| Spell Mastery | Passive | Activate 5 Magic | N | Maintain 3/round, CD 4 | +3 spell damage |  |
| Arcane Barrier | Active | 5 Magic | N | CD 3 | Allies +2 AC |  |
| Frost Nova | Active | 5 Magic | N | CD 3 | AoE 2d6 cold + Slow |  |
| Arcane Vision | Passive | Activate 5 Magic | N | Maintain 3/round, CD 4 | Detect hidden enemies |  |
| Lightning Spear | Active | 6 Magic | N | CD 3 | 2d10 damage, pierces 2 targets |  |
| Mana Overload | Passive | Activate 5 Magic | N | Maintain 3/round, CD 4 | +2 pool regen |  |
| Arcane Blast | Active | 5 Magic | N | CD 2 | 3d8 damage |  |

#### Tier 4 (Legendary)

| Ability | Type | Cost | Boost | Cooldown | Effect | Resolution |
|---|---|---:|:--:|---:|---:|---|
| Inferno Blast | Active | 7 Magic | N | CD 4 | 4d10 fire AoE |  |
| Time Stop | Active | 8 Magic | N | CD 5 | Take 2 turns in a row |  |
| Arcane Nova | Active | 7 Magic | N | CD 4 | 4d10 damage, restore 2 pool points |  |
| Spell Grandmaster | Passive | Activate 7 Magic | N | Maintain 4/round, CD 5 | +4 spell damage |  |
| Arcane Ward | Active | 7 Magic | N | CD 4 | Allies immune to magic damage for 1 round |  |
| Blizzard | Active | 8 Magic | N | CD 4 | 3d10 cold AoE |  |
| Arcane Echo | Passive | Activate 7 Magic | N | Maintain 4/round, CD 5 | Repeat spell damage once/round |  |
| Lightning Storm | Active | 8 Magic | N | CD 4 | 4d8 lightning AoE |  |
| Mana Infusion | Passive | Activate 7 Magic | N | Maintain 4/round, CD 5 | +3 pool regen |  |
| Arcane Domination | Passive | Activate 8 Magic | N | Maintain 4/round, CD 5 | +2 spell attack rolls |  |

#### Tier 5 (Ultimate)

| Ability | Type | Cost | Boost | Cooldown | Effect | Resolution |
|---|---|---:|:--:|---:|---:|---|
| Cataclysm | Active | 10 Magic | N | CD 5 | 5d12 AoE |  |
| Arcane Ascension | Passive | Activate 9 Magic | N | Maintain 5/round, CD 6 | +5 spell damage |  |
| Eternal Flame | Active | 9 Magic | N | CD 5 | 4d12 fire + Burn |  |
| Arcane Overlord | Passive | Activate 9 Magic | N | Maintain 5/round, CD 6 | +4 spell attack rolls |  |
| Void Rift | Active | 10 Magic | N | CD 5 | Teleport + 5d10 damage |  |
| Arcane Mastery | Passive | Activate 9 Magic | N | Maintain 5/round, CD 6 | -2 cost to spells |  |
| Reality Break | Active | 10 Magic | N | CD 5 | Enemy loses next turn |  |
| Arcane Titan | Passive | Activate 10 Magic | N | Maintain 5/round, CD 6 | Double pool regen |  |
| Keeper’s Wrath | Active | 10 Magic | N | CD 5 | 6d12 damage |  |
| Spell Immortality | Passive | Activate 10 Magic | N | Maintain 5/round, CD 6 | Immune to spell damage |  |


🔋 Pool Regeneration Rules
• 	Base refill: 1 point per round (for every pool).
• 	Stat bonus: +1 per round for every 5 points in the governing stats.
• 	Short Rest: restores 50% of each pool.
• 	Long Rest: restores all pools.