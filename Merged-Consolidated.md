# Rogue Dungeon Crawler � Consolidated Guide

_Last consolidated: based on file timestamps 2025-12-06. Newest sources preferred when duplicates existed._

## Index
- [Introduction](#introduction)
- [Core Mechanics](#core-mechanics)
  - [Combat Rules](#combat-rules)
  - [Stat Checks](#stat-checks)
  - [Advantage / Disadvantage](#advantage--disadvantage)
  - [Turn Structure](#turn-structure)
  - [Pool and Vital Regeneration](#pool-and-vital-regeneration)
  - [Chained Action System](#chained-action-system)
  - [Quick Reference Tables](#quick-reference-tables)
- [Chained Combat (Advanced)](#chained-combat-advanced)
  - [Action Types and Costs](#action-types-and-costs)
  - [Chaining Examples](#chaining-examples)
  - [Weapon Technique Rules](#weapon-technique-rules)
  - [Ability Cost Structure](#ability-cost-structure)
  - [Chain Break and Parry](#chain-break-and-parry)
  - [Reaction and Timing Windows](#reaction-and-timing-windows)
  - [Enemy Parry / Counter AI](#enemy-parry--counter-ai)
  - [Enemy Defense Systems](#enemy-defense-systems)
  - [Resolve Pool](#resolve-pool)
  - [Technique Cards](#technique-cards)
- [Weapons Reference](#weapons-reference)
  - [Light Weapons](#light-weapons)
  - [Medium Weapons](#medium-weapons)
  - [Heavy Weapons](#heavy-weapons)
  - [Ranged Weapons](#ranged-weapons)
- [Optional Modules](#optional-modules)
  - [Retreat and Regroup](#retreat-and-regroup)
  - [Branching Retreat Paths](#branching-retreat-paths)
  - [Solo Death System](#solo-death-system)

---

## Introduction

A complete reference manual for the Rogue Dungeon Crawler system, consolidated from the wiki with duplicate sections removed by choosing the newest file versions (timestamps 2025-12-06).

---

## Core Mechanics

### Combat Rules
- **Attack Rolls**
  - Melee: 1d20 + STR mod + bonuses vs AC.
  - Ranged: 1d20 + DEX mod + bonuses vs AC.
  - Spell: 1d20 + INT/WIS mod + bonuses vs AC.
- **Damage**
  - Melee: weapon dice + STR.
  - Ranged: weapon dice + DEX.
  - Spells: spell dice + spell bonuses.
  - Critical (Nat 20): double damage dice; do not double flat bonuses.
- **Armor Class**: 10 + Armor + Shield + DEX + misc bonuses.
- **Initiative**: 1d20 + DEX + bonuses. Ties -> highest DEX, then reroll.
- **Saving Throws**: Fortitude (CON), Reflex (DEX), Will (WIS). Spell DC = 10 + casting stat mod + bonuses.

### Stat Checks
- Roll 1d20 + relevant stat vs DC.
- DC guidelines: Easy 10, Moderate 15, Hard 20, Extreme 25, Epic 30.

### Advantage / Disadvantage
- Advantage: roll 2d20, keep highest.
- Disadvantage: roll 2d20, keep lowest.
- Multiple instances do not stack.

### Turn Structure
- 1 Action per round.
- 1 Bonus Action if granted by abilities.
- Reactions only when triggered.
- Cooldowns decrement at end of turn.
- Movement is included when abilities note it.

### Pool and Vital Regeneration
- Base: 1 point/round per pool.
- Stat bonus: +1 per 5 in governing stat.
- Vital regeneration: CON modifier HP per round (minimum 1); does not work at 0 HP.
- Short Rest: restore 50% pools.
- Long Rest: full restore.

### Chained Action System
- Base allowance: 1 Action + 1 Bonus Action + 1 Reaction.
- Additional chained actions allowed: Tier 1 +1, Tier 2 +2, Tier 3 +3.
- Chain cost multiplier: 1st normal; 2nd +1 pool; 3rd +2 pool; 4th +3 pool; 5th+ +1 each.
- Cooldown Stress: each chained action adds +1 cooldown.
- Exhaustion Phase: at <25% pools, only basic attacks and passives.

### Quick Reference Tables

**Action Economy**

| Action Type  | Notes                        |
| ------------ | ---------------------------- |
| Action       | Attack, spell, or ability    |
| Bonus Action | Only if granted by abilities |
| Reaction     | Triggered by events          |
| Movement     | Included if ability states   |

**Regeneration**

| Resource   | Restored Amount                      |
| ---------- | ------------------------------------ |
| Vital      | CON mod per round (min 1)            |
| Pools      | 1 per pool per round + stat bonuses  |
| Short Rest | Restore 50% pools                    |
| Long Rest  | Full restore                         |

**Difficulty Table**

| DC  | Difficulty |
| --- | ---------- |
| 10  | Easy       |
| 15  | Moderate   |
| 20  | Hard       |
| 25  | Extreme    |
| 30  | Epic       |

**Chain Cost Table**

| Action # | Added Cost               |
| -------- | ------------------------ |
| 1st      | Normal cost              |
| 2nd      | +1 pool                  |
| 3rd      | +2 pool                  |
| 4th      | +3 pool                  |
| 5th+     | +1 per additional action |

---

## Chained Combat (Advanced)

### Action Types and Costs

| Action Type                           | Cost                         | Notes                                      |
| ------------------------------------- | ---------------------------- | ------------------------------------------ |
| Basic Attack                          | Free                         | Safe, reliable attack. No Pool cost.       |
| Weapon Technique (Flurry / Heavy)     | 1 Pool                       | Efficient damage. Higher tempo than basic. |
| Ability                                | 2+ Pool                      | Strong effects, burst power, CC, mobility. |
| Chain Action                          | +1 Pool per extra action     | Each follow-up action costs more.          |

### Chain Cost Formula
```
First action = base cost
Second action = base +1
Third action = base +2
Fourth = base +3...
```

### Chaining Examples
- **Light Weapon User (Pool 6)**
  - Basic Attack (free) -> Flurry (1) -> Shadow Step (2 +1 = 3) -> Bleed Slash (2 +2 = 4); total 1+3+4=8 (overspend; chain stops).
- **Efficient Turn**
  - Basic -> Flurry (1) -> Weapon Buff (2 = total 3) -> hold for next round.

### Weapon Technique Rules
- **Basic Attack (Free):** single strike, lowest risk; cannot be parried into chain break.
- **Light Flurry (1 Pool):** multiple small hits; high status chance; chain-friendly.
- **Heavy Strike (1 Pool):** one big hit; strong crit scaling; good finisher.

### Ability Cost Structure (2+ Pool)

| Tier | Ability Cost Target | Expected Value                     |
| ---- | ------------------- | ---------------------------------- |
| T1   | 2 Pool              | Burst or minor CC                  |
| T2   | 2-3 Pool            | Large hit or meaningful utility    |
| T3   | 3 Pool              | AoE, control, movement tools       |
| T4   | 3-4 Pool            | Multi-target or class defining     |
| T5   | 4-6 Pool            | Encounter shaping power            |

### Chain Break and Parry
- If an enemy Parries/Dodges/Blocks a chained action: chain ends, escalation cost is lost, player becomes Off-Balance (-1 Defense until next turn).
- Optional hardcore: chain break also loses all Pool.

### Reaction and Timing Windows
- Basic Attack -> open state
- Weapon Technique -> chainable
- Ability -> chain continues
- Reaction -> Parry/Block/Counter
- Bonus Action -> mobility, stance, reload

### Enemy Parry / Counter AI
- Enemy may Parry once per round; only chain actions (not free openers).
- Light attacks easier to Parry; heavy harder but riskier if countered.

**Parry Difficulty**

| Player Action | Enemy Parry Target | Chain Break on Hit? |
| ------------- | ------------------ | ------------------- |
| Basic Attack  | No                 | No                  |
| Flurry        | Yes                | Yes                 |
| Heavy         | Yes (hard)         | Yes                 |
| Ability       | Yes (rare)         | Yes + Counter       |

**Counter Responses**
- Break chain; inflict Off-Balance; optional counter hit (1d4-1d8).

**Boss-Level Counterplay**

| Boss Awareness | Behavior                                      |
| -------------- | --------------------------------------------- |
| Low            | Rare parry; focuses HP damage                 |
| Medium         | Parries flurries; punishes over-extend        |
| High           | Learns patterns; punishes predictable combos  |
| Apex           | Reactive difficulty; reads player timing      |

**Enemy Reaction Examples**
- Shield Knight: parry heavy swings, bash.
- Assassin: evade flurry, counter-stab.
- Golem: ignores flurry, breaks chain on heavy.
- Wraith: vanish and reappear behind.

### Enemy Defense Systems
(Optional modules for encounter variety; only some enemies use them.)
- **Guard Bar:** flurries chip; heavy hits break. Guard Break -> stagger + next hit crit; no parry/counter.
- **Ward Bar (Magic Shield):** physical reduced until broken; magic reduces Ward. Ward Break -> spells hit harder or auto-apply effects.
- **Armor Plates:** half damage until broken; heavy/shatter abilities excel. Armor Break -> remove reduction.
- **Regeneration Threshold:** heals each round unless Bleed/Burn/Poison active.
- **Rage Meter:** multiple hits increase Rage; max -> Enrage retaliation.
- **Weakpoint Exposure:** vulnerable windows after triggers (heavy recovery, mid-ability, after player parry); precision timing rewarded.
- **Momentum (Evasion Scaling):** avoids first attack each round unless slowed/stunned.
- **Corruption / Aura Zones:** standing near inflicts status or drains Pool.
- **Linked Enemies:** shared buffs/HP/mechanics; kill order matters.

**Defense Quick Reference**

| Defense Type | Favored Weapon Style | Ability Hooks       |
| ------------ | -------------------- | ------------------- |
| Guard        | Light/Flurry         | Finisher chains     |
| Ward         | Spellcasters         | Elemental damage    |
| Armor        | Heavy/Overcharge     | Shatter skills      |
| Regen        | DOT/Fire             | Bleeds + burns      |
| Rage         | Defensive            | Stuns + control     |
| Weakpoint    | Heavy precision      | Timing buffs        |
| Momentum     | Ranged/Control       | Slows + snares      |
| Corruption   | Ranged builds        | Cleanse/support     |
| Link         | Tactical teams       | Multi-target skills |

### Resolve Pool
Resolve (RP) is a universal combat resource that fuels weapon techniques and universal combat techniques (not Path pools).

**Function**
- Fuels Techniques, Weapon Arts, Movement skills, Finishers.
- Decouples combat style from Path choice; rewards aggressive, precise play.

**Generation Rules (default)**
- +1 RP when you hit an enemy (max 1 per turn)
- +1 RP on crit
- +1 RP on Parry or Perfect Dodge
- +1 RP when you kill an enemy
- +1 RP when you break Guard/Armor/Ward
- -1 RP when you take a hit or chain is broken

**Capacity by Tier**

| Tier | Resolve Max |
| ---- | ----------- |
| T1   | 6 RP        |
| T2   | 8 RP        |
| T3   | 10 RP       |
| T4   | 12 RP       |
| T5   | 14 RP       |

**Spending RP**

| Technique Type     | Cost                     |
| ------------------ | ------------------------ |
| Basic Technique    | 2-3 RP                   |
| Advanced Technique | 4-6 RP                   |
| Finisher           | 6-10 RP + (1-3 Path Pool)|

**Technique Tree**
```
[Tier 1 � Basics] RP 2-3
   |
[Tier 2 � Advanced] RP 4-6
   |
[Tier 3 � Specializations]
   |
[Tier 4 � Finishers] RP + Pool
```

### Technique Cards

**Tier 1 (RP 2-3)**
- Quickstep Strike: dash + light slash; +1 Defense until next turn.
- Grudge Wound: next hit applies Bleed (1 dmg/turn for 2 turns).
- Feint & Draw: fake strike; next attack this round has Advantage.
- Combat Rhythm: if you deal damage this turn, gain +1 RP next turn.

**Tier 2 (RP 4-6)**
- Bloodstep Execution: dash through target; Bleed 2; +1 die if Guard Broken.
- Ravenous Onslaught: Heavy attack; if it kills, refund 2 RP.
- Sever Tendons: apply Slow; next attack auto-crits if Weakpoint active.
- Ignite Blood: +1d6 Fire on next strike; stops Regeneration.

**Tier 3 (RP 6-8)**
- Armor Split: shatter 2 Armor on hit; if Armor breaks, Stagger 1 round.
- Arcane Disrupt: 1d6 Ward-only damage; Ward Break -> refund 2 RP.
- Vein Ripper: next Flurry applies Bleed +1 stack per hit.
- Execution Dash: teleport up to 15 ft and strike; if ends a chain, +2 RP refund.

**Tier 4 Finishers (RP + Pool)**
- Chainbreaker Finisher: use on Guard/Armor/Ward Broken enemies; +2 dice; refund 4 RP if target dies.
- Skyfall Crush: leap and crash; AoE Stagger + damage.
- Carnage Spiral: spin-slash barrage; apply Bleed 3; force prone.
- Black Veil Guillotine: vanish and strike from behind; auto-crit; on kill, cannot be targeted until next turn.
- Sin-Eater Cleave: consume target statuses; +1 die each; if 3+ statuses, double damage dice.
- Arc Blade Cataclysm: sweeping arc; 15 ft cone AoE; +3 damage dice; Ward Break guaranteed.

---

## Weapons Reference
(Deduped from Advanced-Weapons; one copy of each table.)

### Light Weapons (fast, finesse; optional multi-hit)

| Weapon      | Attack Modes            | Damage | Flurry Hits     | Traits                      | Notes                          |
| ----------- | ----------------------- | ------ | --------------- | --------------------------- | ------------------------------ |
| Shortsword  | Single or Flurry option | 1d6    | 2 hits @ 1d4 ea | Finesse, Dual-Wield         | Flexible style weapon.         |
| Dagger      | Single or Multi-Hit     | 1d4    | 3 hits @ 1d3 ea | Concealable, Backstab Crit  | Best with crit/bleed builds.   |
| Rapier      | Single or Precision Flurry | 1d6 | 2 hits @ 1d4 ea | Finesse, Precise            | High accuracy.                 |
| Scimitar    | Single or Flurry        | 1d6    | 2 hits @ 1d4 ea | Finesse, Slice              | Natural bleed potential.       |

### Medium Weapons (balanced)

| Weapon     | Type  | Weight | Role          | Damage (tiered)               | Traits                      | Notes                     |
| ---------- | ----- | ------ | ------------- | ---------------------------- | --------------------------- | ------------------------- |
| Longsword  | Melee | Medium | Versatile     | 1d8 / 1d8+1 / 1d10 / 1d10+1 / 1d12 | Versatile(1h/2h), Parry  | +1 AC when idle reaction. |
| Battleaxe  | Melee | Medium | Brutal Swing  | 1d8 / 1d8+1 / 1d10 / 1d10+1 / 1d12 | Brutal(1), Heavy Swing   | Reroll 1 damage die once. |
| War Pick   | Melee | Medium | Armor Break   | 1d8 / 1d8+1 / 1d10 / 1d10+1 / 1d12 | Pierce(Armor2), Crit+1   | Good vs armored foes.     |
| Spear      | Melee | Medium | Reach Control | 1d6 / 1d6+1 / 1d8 / 1d8+1 / 1d10 | Reach(10 ft), Brace      | +2 dmg on opportunity.    |

### Heavy Weapons (single-strike priority)

| Weapon     | Type    | Weight | Role            | Damage (tiered)                  | Traits                    | Notes                       |
| ---------- | ------- | ------ | --------------- | -------------------------------- | ------------------------- | --------------------------- |
| Broadsword | Melee   | Medium | Balanced        | 1d8 / 1d8+1 / 1d10 / 1d10+1 / 1d12 | Versatile, Parry         | Reliable, defensive option. |
| Greatsword | Melee   | Heavy  | Cleaver         | 1d10 / 1d10+1 / 1d12 / 1d12+1 / 2d6 | Heavy, Cleave(1)        | Sweeping momentum.          |
| Greataxe   | Melee   | Heavy  | Executioner     | 1d12 / 1d12+1 / 2d6 / 2d6+1 / 2d8  | Brutal, Bleed on crit    | Massive execution hits.     |
| Warhammer  | Melee   | Heavy  | Armor Breaker   | 1d10 / 1d10+1 / 1d12 / 1d12+1 / 2d6 | Shatter(1), Stun on 20  | Anti-armor powerhouse.      |
| Maul       | Melee   | Heavy  | Impact          | 1d12 / 1d12+1 / 2d6 / 2d6+1 / 2d8  | Slow, Knockdown          | Staggering power swings.    |
| Halberd    | Polearm | Heavy  | Reach Control   | 1d10 / 1d10+1 / 1d12 / 1d12+1 / 2d6 | Reach(10 ft), Brace     | Zone control; stop charge.  |

### Ranged Weapons (unlimited basic ammo)

| Weapon         | Strike Mode         | Flurry?                 | Traits                       | Notes                                  |
| -------------- | ------------------- | ----------------------- | ---------------------------- | -------------------------------------- |
| Shortbow       | 1A-1d6              | 2 hits @ 1d4            | Quickdraw, Silent            | Fast fire; good for stealth opener.    |
| Longbow        | 1A-1d8              | None                    | Precise, Long Range (120 ft) | High accuracy; ranged execution.       |
| Crossbow       | 1A-1d10 (Armor Pierce) | None                  | Reload(1), Armor Piercing(1) | High punch; slow reload.               |
| Throwing Knife | 1A-1d4              | 3 hits @ 1d2            | Retrievable, Stealth         | Most flurry rolls of ranged options.   |
| Javelin        | 1A-1d6              | 2 hits @ 1d4 (Close)    | Thrown(30/90), Versatile     | Hybrid melee-ranged option.            |

---

## Optional Modules

### Retreat and Regroup
- Trigger when a character <25% HP, party pools <30%, or a character is downed.
- Each conscious character makes Reflex save DC 15.
  - Success: escape encounter.
  - Fail: take 1 opportunity attack before escaping.
- Regroup Room: restore 25% HP, 25% pools; remove short-duration conditions; gain Retreat Fatigue (disadvantage on initiative next fight).
- Limit: once per dungeon floor.

### Branching Retreat Paths
- **Safe Path:** no encounters; reach Regroup Room; gain Retreat Fatigue.
- **Risky Path:** forced Tier-1 ambush; if defeated -> +1 temporary pool (all); if failed -> an extra enemy follows into regroup room.
- **Hidden Path (Stealth 12+):** avoid encounters; gain advantage on initiative next fight.

### Solo Death System
- When reduced to 0 HP, roll 1d20 + CON mod.
  - 1-5: death.
  - 6-10: critical condition (must stabilize).
  - 11-15: stabilized at 1 HP, unconscious.
  - 16-20: stand at 1 HP, gain 1 Exhaustion.
  - 21+: Second Wind Surge: wake with CON HP and +1 bonus action this round.
- Stabilization Roll each turn: 10+ stabilize; Nat 20 stand at 1 HP; Nat 1 death.
- Exhaustion Track (solo variant): 1 disadvantage on initiative; 2 -1 pool regen; 3 half movement; 4 cannot chain actions; 5 unconscious; 6 death.

---

