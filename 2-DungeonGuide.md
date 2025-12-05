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

# 🏰 Dungeon Guide Update: Boss Rooms

Boss rooms are the **meat and potatoes** of the run — the climactic stage where tension peaks and players face their greatest challenges. They should feel larger, more dramatic, and cinematic compared to standard encounters.

---

## ⚔️ Design Principles

* **Scale & Atmosphere:** Boss rooms should be expansive, with unique architecture, lighting, and environmental hazards that set the stage.
* **Clues & Foreshadowing:** Leading up to the boss room, players encounter lore fragments, environmental hints, or weakened minions that reveal potential weaknesses of the boss.
* **Cinematic Entry:** Before the fog door rolls in, create a scene — minions performing rituals, guarding treasure, or fleeing in fear — to build anticipation.
* **Fog Door Mechanic:** Crossing the threshold should feel like entering a cutscene moment. Once inside, the door seals, locking players into the fight.

---

## 🎬 Cinematic Elements

* **Minion Activity:** Minions might be chanting, dragging corpses, or preparing weapons, hinting at the boss’s abilities.
* **Environmental Storytelling:** Broken weapons, scorch marks, or frozen statues foreshadow the boss’s attack style.
* **Sound & Visuals:** Echoing roars, flickering torches, or ominous music cues signal the impending battle.
* **Boss Reveal:** The boss should emerge with a dramatic action — smashing through walls, descending from above, or rising from a ritual circle.

---

## 🧩 Encounter Flow

1. **Approach:** Players notice clues and minion activity.
2. **Scene:** A cinematic event plays out, setting tone and stakes.
3. **Fog Door:** The barrier seals the room, locking players in.
4. **Battle:** Boss fight begins with phase mechanics, minions may join or flee.
5. **Resolution:** Victory or Shade Room duel upon defeat.

---

## 📊 Design Notes

* Boss rooms should last **4–6 rounds minimum** to emphasize resource management.
* Use **phases and environmental hazards** to keep fights dynamic.
* Ensure **clues tie into mechanics** (e.g., minions using fire → boss weak to cold).
* Treat every boss room as a **cinematic event**, not just a combat encounter.
```# 🏰 Dungeon Guide Update: Boss Rooms

Boss rooms are the **meat and potatoes** of the run — the climactic stage where tension peaks and players face their greatest challenges. They should feel larger, more dramatic, and cinematic compared to standard encounters.

---

## ⚔️ Design Principles

* **Scale & Atmosphere:** Boss rooms should be expansive, with unique architecture, lighting, and environmental hazards that set the stage.
* **Clues & Foreshadowing:** Leading up to the boss room, players encounter lore fragments, environmental hints, or weakened minions that reveal potential weaknesses of the boss.
* **Cinematic Entry:** Before the fog door rolls in, create a scene — minions performing rituals, guarding treasure, or fleeing in fear — to build anticipation.
* **Fog Door Mechanic:** Crossing the threshold should feel like entering a cutscene moment. Once inside, the door seals, locking players into the fight.

---

## 🎬 Cinematic Elements

* **Minion Activity:** Minions might be chanting, dragging corpses, or preparing weapons, hinting at the boss’s abilities.
* **Environmental Storytelling:** Broken weapons, scorch marks, or frozen statues foreshadow the boss’s attack style.
* **Sound & Visuals:** Echoing roars, flickering torches, or ominous music cues signal the impending battle.
* **Boss Reveal:** The boss should emerge with a dramatic action — smashing through walls, descending from above, or rising from a ritual circle.

---

## 🧩 Encounter Flow

1. **Approach:** Players notice clues and minion activity.
2. **Scene:** A cinematic event plays out, setting tone and stakes.
3. **Fog Door:** The barrier seals the room, locking players in.
4. **Battle:** Boss fight begins with phase mechanics, minions may join or flee.
5. **Resolution:** Victory or Shade Room duel upon defeat.

---

## 📊 Design Notes

* Boss rooms should last **4–6 rounds minimum** to emphasize resource management.
* Use **phases and environmental hazards** to keep fights dynamic.
* Ensure **clues tie into mechanics** (e.g., minions using fire → boss weak to cold).
* Treat every boss room as a **cinematic event**, not just a combat encounter.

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

# 🎯 Achievement System Goals

The achievement system exists to:
- Celebrate **player milestones** in a playful, LitRPG style.
- Encourage **variety in play** (combat chains, resource use, exploration, survival).
- Provide **small but meaningful rewards** (XP, CP, stat bumps, unlocks).
- Add **humor and flavor text** that makes every achievement memorable.
- Scale across tiers (early game = silly, late game = epic).

---

# 🤖 AI Achievement Generator Prompt

**Instruction to AI/GM:**
"Generate a funny achievement name, flavor text, and reward whenever a player does something notable, unexpected, or hilarious. Achievements should mix humor with LitRPG flair. Keep them short, punchy, and reward with XP, CP, or small stat bumps."

**Examples:**
- *‘First Blood’* — “You killed your first monster. You’re a natural… or just very lucky.” → +50 XP  
- *‘Combo Rookie’* — “You chained 3 attacks in one round and somehow didn’t die.” → +1 Martial pool (temporary)  
- *‘Potion Taster’* — “You drank your first potion. How did it taste? Like regret, probably.” → Unlock potion recipe  
- *‘Oops, All Fireballs’* — “You cast fireball three times in a row. Subtlety is dead.” → +25 XP  
- *‘Floor Inspector’* — “You fell into your first pit trap. Gravity is undefeated.” → +1 HP permanent  

---

# 🧩 Usage

Whenever something funny or milestone‑worthy happens:
1. Roll or decide if it’s achievement‑worthy.  
2. Generate a name + flavor text (lean into humor).  
3. Assign a small reward (XP, CP, stat bump, unlock).  
4. Log it in the player’s achievement sheet.

This keeps the system **dynamic, funny, and personalized** — achievements aren’t just static, they evolve with play.

# 🏆 Achievement Table (Levels 1–20)

## Tier 1 (Lv 1–5)
| Achievement | Flavor Text | Reward |
|-------------|-------------|--------|
| First Blood | “You killed your first monster. You’re a natural… or just very lucky.” | +50 XP |
| Martial Initiate | “You spent your first pool point.” | +1 CP |
| Ouch! | “You triggered your first trap.” | +25 XP |
| Still Standing | “Survived your first trap damage.” | +1 HP permanent |
| Combo Rookie | “You chained 3 attacks in one round and lived.” | +1 Martial pool (temporary) |
| Potion Taster | “You drank your first potion. How did it taste?” | Unlock potion crafting recipe |
| Critical Moment | “The dice gods smile upon you.” | +1d6 bonus damage next attack |
| Near Death Experience | “You saw the Shade Room… and walked away.” | Permanent +1 HP |
| First Rest | “The silence between battles is its own reward.” | Pools restored + bonus consumable |
| Mini‑Boss Slayer | “You toppled your first elite foe.” | +100 XP |

---

## Tier 2 (Lv 6–10)
| Achievement | Flavor Text | Reward |
|-------------|-------------|--------|
| Chain Master | “You burned bright, and nearly burned out.” | Unlock new passive slot |
| Shield Wall | “The wall holds. The enemy breaks.” | +1 AC until next rest |
| Boss Slayer | “Legends are written in blood and dice.” | Unlock Tier progression gate |
| Treasure Hunter | “Shiny things make the world go round.” | +100 XP |
| Firestarter | “You cast your first offensive spell.” | +1 Magic pool |
| Counterplay | “You landed your first reaction strike.” | +25 XP |
| Resourceful | “You survived with <25% pools remaining.” | +1 CP |
| Team Player | “You saved an ally from death.” | Unlock achievement gate (Faith ability bonus) |
| Dungeon Explorer | “You cleared your first full dungeon.” | +250 XP |
| Tactical Rest | “You recharged mid‑fight and lived.” | Pools restored +1 consumable |

---

## Tier 3 (Lv 11–15)
| Achievement | Flavor Text | Reward |
|-------------|-------------|--------|
| Shade Duelist | “You fought death itself… and won.” | Permanent +1 Martial pool |
| Combo Legend | “Your body screams, but your legend grows.” | Unlock advanced chain bonus (+2 attack rolls when chaining) |
| Immortal Moment | “You refused to fall.” | Permanent +1 CON |
| Epic Slayer | “The dungeon remembers your name.” | Unlock Tier 4 gate |
| Collector’s Pride | “You shine brighter than the loot itself.” | +1 CP |
| Elemental Adept | “You used 3 different schools of magic in one fight.” | +1 Magic pool permanent |
| Faithful | “You healed 50+ HP cumulatively.” | Unlock Faith passive slot |
| Stealth Artist | “You evaded 3 traps in one dungeon.” | +1 Stealth pool |
| Resource Burn | “You hit 0 in all pools but survived.” | Permanent +1 HP |
| Legendary Rest | “You recharged after a boss fight.” | Pools fully restored + rare consumable |

---

## Tier 4 (Lv 16–20)
| Achievement | Flavor Text | Reward |
|-------------|-------------|--------|
| Mythic Slayer | “You defeated a Tier 4 boss.” | Unlock Tier 5 gate |
| Combo Mythic | “You chained 9+ abilities in one round.” | Unlock mythic chain bonus (+3 attack rolls when chaining) |
| Eternal Survivor | “You survived 3 Shade Room duels.” | Permanent +1 Martial pool |
| Dungeon Master | “You cleared 10 full dungeons.” | Unlock GM achievement gate |
| Relic Collector | “You equipped 5 rare items at once.” | +2 CP |
| Tactical Genius | “You won a fight without taking damage.” | +1 AC permanent |
| Last Stand | “You killed a boss at <5 HP.” | Permanent +1 STR |
| Arcane Legend | “You cast 100 spells total.” | +1 Magic pool permanent |
| Faith Ascendant | “You resurrected an ally.” | Unlock Faith capstone |
| True Rogue | “You evaded 10 traps total.” | Unlock Stealth capstone |



# 🎬 Sample Boss Room Script: The Ritual Chamber

## Approach
- The corridor widens into a vaulted hall.  
- Torches flicker with unnatural green flame.  
- Scattered notes and broken weapons hint at fire damage resistance.  
- Minions chant around a central altar, dragging corpses toward it.

## Scene
- As players step closer, the chanting grows louder.  
- Minions raise their blades in unison, then scatter as the fog door materializes.  
- A cinematic pause: the altar cracks, spilling shadow energy.  

## Fog Door
- The barrier slams shut behind the party.  
- The room darkens, torches extinguish, leaving only the altar glow.  

## Boss Reveal
- The **Shadow Priest** rises from the altar, robes aflame with green fire.  
- He laughs, summoning spectral chains that rattle across the chamber.  
- Phase 1 begins: minions flee, leaving the boss alone.  

## Encounter Flow
1. **Phase 1 (HP 150–100):** Priest uses fire‑resistant shield, forcing players to use cold or physical damage.  
2. **Phase 2 (HP 99–50):** Chains animate, striking players each round (AoE).  
3. **Phase 3 (HP 49–0):** Priest enrages, casting Soul Drain and summoning 2 shadow minions.  

## Resolution
- Victory: altar collapses, revealing loot chest.  
- Defeat: Shade Room duel triggered, cinematic fade to black.  

---

# 🎯 Design Notes
- **Clues:** Fire damage resistance foreshadowed by scorch marks and minion chants.  
- **Cinematic:** Minions performing ritual before fog door seals.  
- **Phases:** Each stage escalates tension, ensuring 4–6 rounds minimum.  
- **Payoff:** Boss room feels like a mini‑movie, blending mechanics with narrative.

# 🎬 Additional Boss Room Scripts

## Script 4: The Infernal Forge
**Approach:** The corridor grows hotter, walls glowing faintly red. Hammer strikes echo from ahead. Clues: shattered weapons suggest the boss can break gear.  
**Scene:** Minions stoke massive furnaces, hammering molten blades. Sparks fly as the fog door rolls in.  
**Fog Door:** The heat intensifies, sealing the chamber in a haze of fire.  
**Boss Reveal:** The Forge Titan rises from the molten pit, wielding a hammer that drips lava.  
**Encounter Flow:**  
1. Phase 1 (HP 200–150): Titan smashes weapons, forcing Martial pool penalties.  
2. Phase 2 (HP 149–75): Lava eruptions deal AoE fire damage each round.  
3. Phase 3 (HP 74–0): Titan enrages, swinging hammer to collapse parts of the room.  
**Resolution:** Victory cools the forge, revealing rare weapon loot. Defeat melts players into slag.

---

## Script 5: The Abyssal Library
**Approach:** Shelves tower overhead, filled with cursed tomes. Whispering voices echo. Clues: burned pages hint at vulnerability to Faith abilities.  
**Scene:** Minions read forbidden texts aloud, their eyes glowing. The fog door rolls in, silencing the whispers.  
**Fog Door:** Books fly from shelves, swirling in a storm of pages.  
**Boss Reveal:** The Archivist floats above the floor, bound in chains of ink, wielding spectral quills.  
**Encounter Flow:**  
1. Phase 1 (HP 160–120): Archivist casts knowledge drain, reducing Magic pool.  
2. Phase 2 (HP 119–60): Summons cursed tomes that explode if not destroyed.  
3. Phase 3 (HP 59–0): Archivist enrages, casting Word of Oblivion (AoE psychic damage).  
**Resolution:** Victory collapses the library, revealing scroll loot. Defeat traps players inside a cursed tome.


#Combat resolution - %chance for glowing speacial loot
usualy potions investigation has a chance of triggering a trap or ambush may use abilites to avoid