# 🏰 Dungeon Master’s Guide — XP‑driven dungeon generation

## 🎲 Core principles
- **Tier alignment:** Players at Tier 1 face Tier 1 monsters; bosses match the dungeon tier.
- **XP awards:** Standard monsters 50 XP each, traps 50 XP, mini‑bosses 250 XP, Tier 1 boss 750 XP (scale by tier).
- **Pacing rule:** Before the boss, the party should end the run one level below the next tier. The boss fight grants enough XP to level into the next tier.
- **XP targets (pre‑boss subtotal):**
  - **Tier 1:** 600–700 XP → Boss +750 XP pushes to next tier.
  - **Tier 2:** 1,200–1,400 XP → Boss +1,500 XP pushes to next tier.
  - **Tier 3:** 2,400–2,600 XP → Boss +3,000 XP pushes to next tier.

---

## ⚔️ XP‑driven dungeon size and flow
- **Goal:** Generate rooms until the pre‑boss XP subtotal reaches the tier’s target range. Then place the boss.
- **Algorithm:**
  1. **Initialize:** Set tier and XP target range (e.g., Tier 1 → 600–700 XP).
  2. **Loop rooms:** Roll for room type and populate from tables.
     - Add room XP to the **subtotal**.
     - If subtotal is **below target**, continue generating rooms.
     - If a roll would **overshoot the target upper bound**, replace with a **Rest Chamber** or a **low‑XP combat** (50–100 XP) to land in range.
  3. **Checkpoint cadence:** Insert a Rest Chamber every 2–3 rooms or after an ambush to stabilize resources.
  4. **Boss placement:** When subtotal is in range, place the **boss** as the final room.
- **Tuning knobs:**
  - **Ambush rooms** increase tension and XP density; use 1–2 per Tier 1 dungeon.
  - **Low‑XP combats** (1–2 enemies) help you fine‑tune the subtotal near the upper bound.
  - **Optional mini‑boss** (250 XP) if you need a mid‑run spike (only if it won’t break pacing).

---

## 🧩 Procedural tables

### Room type (roll 1d20 per room)
| d20 roll | Room type |
|----------|-----------|
| 1–10     | Combat Room (50%) |
| 11–14    | Trap Room (20%) |
| 15–17    | Rest Chamber (15%) |
| 18–20    | Trap Monster Ambush Room (15%) |

> Sources: Use the distribution to guide pacing; adjust manually when near the XP upper bound.

### Tier 1 combat monsters (roll 1d20)
| d20 roll | Monster | AC | HP | Damage | XP |
|----------|---------|----|----|--------|----|
| 1–5      | Skeleton Warrior ×2 | 13 | 12 ea | 1d6+2 | 100 |
| 6–10     | Goblin Raider ×3 | 12 | 8 ea | 1d6+2 | 150 |
| 11–15    | Cultist Acolyte ×2 | 12 | 10 ea | 1d8 spell | 100 |
| 16–20    | Dire Rat Pack ×3 | 12 | 6 ea | 1d4+1 | 150 |

> Notes: For finer control near the upper bound, substitute **low‑XP combat**: any single group worth **50–100 XP** (e.g., Skeleton ×1, Goblin ×2).

### Tier 1 trap room (roll 1d6)
| d6 roll | Trap | Save | Damage | XP |
|---------|------|------|--------|----|
| 1–2     | Dart Corridor | Reflex DC 15 | 2d6 | 50 |
| 3–4     | Pitfall | Reflex DC 13 | 2d6 + prone | 50 |
| 5       | Poison Gas | Fortitude DC 14 | 1d6 + poisoned | 50 |
| 6       | Falling Stones | Reflex DC 15 | 3d6 | 50 |

### Trap monster ambush room (combine trap + monsters)
- **Procedure:** Roll once on the Trap Table and once on the Combat Table; both trigger immediately.
- **XP award:** Trap (50) + Monsters (100–150) → **150–200 XP** typical.

| Example | Combined effect | Total XP |
|---------|------------------|----------|
| Poison Gas + Goblin ×2 | Gas weakens; goblins press from cover | 150 |
| Pitfall + Skeleton ×2 | Players prone; skeletons punish positioning | 150 |
| Falling Stones + Dire Rats ×3 | Area hazard while swarmed | 200 |
| Dart Corridor + Cultist ×2 | Ranged pressure under trap fire | 150 |

### Rest chamber (roll 1d4)
| d4 roll | Rest effect |
|---------|-------------|
| 1       | Short Rest: heal to full; restore 50% pools |
| 2       | Loot Cache: consumables, minor upgrades |
| 3       | Shrine: Faith pool fully restored |
| 4       | Checkpoint: set respawn; refresh once‑per‑day item negations |

---

## 👑 Boss rooms and rewards
- **Placement:** Always last room after reaching the XP target range.
- **Tier 1 boss:** AC 16, HP 60 (scaled), 1–2 specials; **750 XP**.
- **Tier 2 boss:** AC 18, HP 90 (scaled), 2–3 specials; **1,500 XP**.
- **Tier 3 boss:** AC 20, HP 120+ (scaled), 3–4 specials; **3,000 XP**.
- **Outcome:** Boss XP should push characters from one level below the next tier into that next tier.
- **Scaling note:** Boss HP values above reflect the repository's Encounter Scaling Rules (increase base boss HP by ~50%). Use the Encounter Scaling section below to tune Elite/Boss HP further (up to +100% for very hard variants) and to add threshold behaviors at 75%/50%/25% HP.

---

## 📊 XP pacing quick reference
- **Tier 1:** Build to **600–700 XP**, then boss **+750 XP**.
- **Tier 2:** Build to **1,200–1,400 XP**, then boss **+1,500 XP**.
- **Tier 3:** Build to **2,400–2,600 XP**, then boss **+3,000 XP**.
- **Fine‑tuning near the upper bound:**
  - **Add:** Low‑XP combat (50–100 XP) or a Trap Room (50 XP).
  - **Avoid:** High‑XP ambush if it would overshoot; use a Rest Chamber instead.

---

# 🧪 Sample Tier 1 dynamic dungeon run (XP‑driven size)

### Setup
- **Tier:** 1
- **Target pre‑boss XP:** 600–700
- **Subtotal:** 0 XP

### Generation
- **Room 1 (roll 8): Combat — Goblin ×3**
  - **XP:** +150 → Subtotal 150
  - **Loot:** Minor consumable
- **Room 2 (roll 12): Trap — Pitfall**
  - **XP:** +50 → Subtotal 200
- **Room 3 (roll 19): Ambush — Poison Gas + Skeleton ×2**
  - **XP:** +150 → Subtotal 350
  - **Checkpoint:** Set (optional after ambush)
- **Room 4 (roll 6): Combat — Skeleton ×2**
  - **XP:** +100 → Subtotal 450
- **Room 5 (near upper bound): Choose low‑XP Combat — Goblin ×2**
  - **XP:** +100 → Subtotal 550
- **Room 6 (roll 14): Trap — Dart Corridor**
  - **XP:** +50 → Subtotal 600 (IN RANGE)
- **Boss (final room): Tier 1 boss**
  - **XP:** +750 → Total 1,350

### Result
- **Pre‑boss:** 600 XP (one level below next tier)
- **Post‑boss:** +750 XP → Level up into Tier 2
- **Layout summary:**
  1. Combat (Goblin ×3) — 150 XP
  2. Trap (Pitfall) — 50 XP
  3. Ambush (Poison Gas + Skeleton ×2) — 150 XP
  4. Combat (Skeleton ×2) — 100 XP
  5. Low‑XP Combat (Goblin ×2) — 100 XP
  6. Trap (Dart Corridor) — 50 XP
  7. Boss (Tier 1) — 750 XP

---

## 🔧 Optional scaling notes
- **Mini‑boss insertion:** Use sparingly (250 XP) to create mid‑run drama; ensure subtotal still lands in the target range.
- **Tier 2/3 content:** Multiply monster counts or upgrade stat blocks to match tier AC/HP/damage; keep per‑group XP consistent with tier baselines (100 for Tier 2 groups, 150 for Tier 3).
- **Resource cadence:** Encourage Rest Chambers after ambushes or every 2–3 rooms to stabilize pools without breaking pacing.

---

## ⚔️ Encounter Scaling (canonical)

These rules consolidate encounter difficulty tuning and intentionally take precedence over conflicting notes elsewhere in this guide. The goal is to encourage chaining and varied ability use while preventing single-ability burst dominance.

### 🏰 Monster Health Scaling

* **Boss HP (default):** Increase base boss HP by ~50% compared to tier baseline (documented above). For harder variants, increase up to +100%.
* **Elite HP:** Increase by ~25–50%.
* **Threshold Mechanics:** Bosses gain new behaviors at 75%, 50%, and 25% HP (examples: enrages, summons adds, temporary shields).
* **Design Impact:** Higher HP and thresholds make single attacks insufficient and reward sustained, varied chains.

### ⚔️ Ability Effect Adjustments

* **Weaker Single Abilities:** Slightly reduce single-ability base damage to encourage combinations (e.g., tune dice or flat values during balancing).
* **Chain Bonus:** If a player uses 2+ different abilities in the same round, grant a chaining bonus (recommended: +1d6 damage or +1 effect tier).
* **Cooldown Stress:** Repeatedly using the same ability increases its cooldown by +1 round (reset after long rest or special recovery).

### 🛡️ Enemy Defenses

* **Regeneration:** Bosses may heal 5–10 HP/round unless hit multiple times in the round (e.g., at least 2 successful hits negate regen).
* **Shield Mechanic:** Some bosses block or absorb the first source of damage each round (force players to chain multiple distinct hits).
* **Condition Immunities:** Design some enemies to be immune or highly resistant to standard crowd-control effects, encouraging creative combos.

### 🎯 Encounter Composition

* **Swarm Fights:** Use groups of weaker enemies (4–6) with a shared XP budget to pressure resources and encourage AoE.
* **Elite + Adds:** Pair bosses with minions that force target prioritization; adds should distract but not trivialize the boss.

### ⚡ Stress Mechanics

* **Fatigue:** Repeated use of the same ability applies −1 to attack rolls after N uses (tune N per tier). This penalty resets on short rest or special recovery.
* **Combo Bonus:** Chaining 2+ different abilities in a round grants +2 to attack rolls or an equivalent benefit to reward variety.
* **Exhaustion Phase:** When a character's pools fall below 25%, they may only use basic attacks and passives until they recharge (short rest, consumable, or long rest).

### 📊 Quick Reference (summary)

| Mechanic Type | Change Applied | Player Impact |
| --- | --- | --- |
| Monster HP | +50% Boss HP (default), up to +100% for hard variants | Chains required; longer fights |
| Ability Adjustments | Slightly weaker base, chain bonuses | Variety rewarded; spamming discouraged |
| Enemy Defenses | Regen, shields, immunities | Players must hit multiple times or chain correctly |
| Encounter Composition | Swarms, elites + adds | Requires AoE + single-target chains |
| Stress Mechanics | Fatigue, combo bonuses, exhaustion | Prevents spamming, rewards chaining |

---

Use these rules as the canonical reference when constructing or tuning encounters. They supersede conflicting guidance elsewhere in this file; when in doubt, prefer the Encounter Scaling settings above.

