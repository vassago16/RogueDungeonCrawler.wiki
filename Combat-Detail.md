# ⚔ Chained Combat System — Core Rules

Combat in this system revolves around **action economy, chain flow, weapon techniques, and ability resource management.** Players spend **Pool Points** to extend turns, unleash combos, and perform powerful abilities. Planning **when to unleash** and **when to rebuild** Pool is core to mastery.

---

## 🧭 Action Types & Costs

| Action Type                           | Cost                         | Notes                                      |
| ------------------------------------- | ---------------------------- | ------------------------------------------ |
| **Basic Attack**                      | Free                         | Safe, reliable attack. No Pool cost.       |
| **Weapon Technique** (Flurry / Heavy) | **1 Pool**                   | Efficient damage. Higher tempo than basic. |
| **Ability**                           | **2+ Pool**                  | Strong effects, burst power, CC, mobility. |
| **Chain Action**                      | **+1 Pool per extra action** | Each follow‑up action costs more.          |

### Chain Cost Formula

```
First action = base cost
Second action = base +1
Third action = base +2
Fourth = base +3...
```

**Players may chain as far as Pool allows — or until stopped.**

---

## 🔗 Chaining Examples

**Example Turn — Light Weapon User (Pool 6):**

```
Basic Attack (free)
→ Flurry (1 Pool)
→ Shadow Step (2 Pool → counts as +1 = 3)
→ Bleed Slash (2 Pool → counts as +2 = 4)
Total cost = 1 + 3 + 4 = 8 (overspend → chain must stop)
```

**Greedy chains burn Pool fast — smart pacing is rewarded.**

**Example Efficient Turn:**

```
Basic → Flurry(1) → Weapon Buff(2=total3) → Hold for next round
```

Tempo > spam.

---

## 🗡 Weapon Technique Rules

**Basic Attack — Free**

- Single strike, lowest risk.
- Cannot be parried into chain break.

**Light Flurry — 1 Pool**

- Multiple small hits.
- High status trigger chance.
- Chain‑friendly.

**Heavy Strike — 1 Pool**

- One big hit.
- Strong crit scaling.
- Excellent finisher.

---

## 💠 Ability Cost Structure (2+ Pool)

Abilities are **impact actions**, not fillers.

| Tier   | Ability Cost Target | Expected Value                  |
| ------ | ------------------- | ------------------------------- |
| **T1** | 2 Pool              | Burst or minor CC               |
| **T2** | 2–3 Pool            | Large hit or meaningful utility |
| **T3** | 3 Pool              | AoE, control, movement tools    |
| **T4** | 3–4 Pool            | Multi‑target or class defining  |
| **T5** | 4–6 Pool            | Encounter shaping power         |

## 🩸 Chain Break & Parry Interaction

If an enemy **Parries/Dodges/Blocks** a chained action:

```
❗ Chain ends immediately
❗ Chain escalation cost is lost
❗ Player becomes Off‑Balance (-1 Defense until next turn)
```

Optional hardcore toggle:

```
Chain break → lose all Pool
```

Risk vs reward is the **heart of combo play**.

## Reaction & Timing Windows

```
Basic Attack → open state
Weapon Technique → chainable
Ability → chain continues
Reaction → Parry/Block/Counter
Bonus Action → mobility, stance, reload
```



# 🧠 Enemy Parry / Counter AI System

Enemies scale not with numbers, but **decision behavior**. Smart foes punish greedy chains.

## Standard Enemy Parry Rules

- Enemy may Parry once per round.
- Can only Parry **chain actions**, not free basic openers.
- Light attacks easier to Parry but less punishing.
- Heavy attacks harder to Parry but devastating if countered.

### Parry Difficulty Table

| Player Action | Enemy Parry Target | Chain Break On Hit? |
| ------------- | ------------------ | ------------------- |
| Basic Attack  | No                 | No                  |
| Flurry        | Yes                | Yes                 |
| Heavy         | Yes (hard)         | Yes                 |
| Ability       | Yes (rare)         | Yes + Counter       |

---

## Counter Responses

On successful enemy Parry:

```
Break chain
Inflict Off‑Balance
Optional: counter hit for 1d4–1d8
```

Bosses may react harder.

---

## Boss-Level Counterplay

Bosses track **player rhythm**.

| Boss Awareness | Behavior                                     |
| -------------- | -------------------------------------------- |
| Low            | Rare parry, focuses HP damage                |
| Medium         | Parry flurries + punish over‑extend          |
| High           | Learns patterns, punishes predictable combos |
| Apex           | Reactive difficulty — “reads” player timing  |

Future upgrade: **Adaptive AI table**.

---

## Enemy Reaction Examples

- Shield Knight → Parry heavy swings, punish with bash.
- Assassin → Evade flurry, counter‑stab.
- Golem → Ignores flurry, breaks chain on heavy.
- Wraith → Vanish, reappear behind.

Enemies become interesting instead of just sacks of HP.

---

## Anti-Chain & Guard Break Mechanics

Guard Bars are an **optional mechanic** used for select elite monsters, bosses, and special encounters. They do **not appear universally** — this keeps them fresh and avoids every fight feeling the same.

### Purpose of Guard Bars

- Adds tactical depth to some encounters
- Rewards aggressive chain play and flurries
- Creates cinematic *"break the shield, punish hard"* moments
- Differentiates enemy types beyond raw HP

### How Guard Bars Work

```
Only special enemies have Guard Bars.
Guard reduces when struck by Flurries or repeated hits.
Heavy Attacks reduce Guard more per hit.
When Guard reaches 0 → Guard Break triggers.
```

### Guard Break Effect

```
Guard Break → Enemy staggered
Next hit against that enemy = guaranteed crit
Enemy cannot Parry or Counter during stagger
```

### Encounter Variety Examples

- Skeleton Knight (Guard Bar)
- Stone Golem (High Guard, slow HP damage)
- Elite Duelist (Low HP, high Guard challenge)
- Warlord Boss (Phased Guard breaks)

###



# 🧩 Enemy Defense Systems&#x20;

*These mechanics are optional modules used to create encounter variety. Only some enemies use them — not a core rule for every fight.*



## 🛡 1. Guard Bar

*Already implemented — shown here for structure consistency*

Represents enemy posture/stability. Light flurries chip guard fast; heavy blows break it open. **Guard Break → next attack auto-critical + enemy stagger**

Use for: Knights, duelists, elite melee fighters. Countered by: Flurry, rapid hits, precision strikes.

---

## 🔮 2. Ward Bar (Magic Shield)

A secondary HP layer protecting health from physical damage.

```
Physical attacks reduced or null until Ward is broken.
Magic/elemental damage reduces Ward directly.
```

**Ward Break → spells hit harder or auto-apply effects**

Use for: Mages, wraiths, crystal constructs. Countered by: Magic abilities, elemental weapons.

---

## ⚙ 3. Armor Plates

Damage reduction layer that must be cracked.

```
Normal attacks deal half damage until armor broken.
Heavy attacks + shatter abilities deal bonus armor damage.
```

**Armor Break → disable damage reduction permanently**

Use for: Golems, armored beasts, stone/metal foes. Countered by: Heavy weapons, shatter abilities.

---

## 🔥 4. Regeneration Threshold

Enemy constantly heals unless interrupted.

```
Heals X HP each round unless Bleed/Burn/Poison active.
```

**Stopping regen is key** — encourages status application.

Use for: Trolls, undead horrors, biomass creatures. Countered by: Bleed, fire, poison, radiant spells.

---

## 😡 5. Rage Meter

Enemy grows stronger if attacked rapidly.

```
Multiple hits per turn increase Rage.
If maxed → Enrage, heavy retaliation.
```

Players must pace aggression instead of spamming.

Use for: Berserkers, beasts, blood-frenzied foes. Countered by: Control, parry, stagger, kiting.

---

## 🎯 6. Weakpoint Exposure

Vulnerable windows instead of constant damage.

```
Weakpoint appears after specific triggers:
- post heavy swing recovery
- mid-ability animation
- after player parry
```

**Precision timing = huge reward.**

Use for: Large monsters, dragons, animated constructs. Countered by: Patient attackers, precise heavy strikes.

---

## 💨 7. Momentum (Evasion Scaling)

Fast enemies get harder to hit unless slowed.

```
Each round enemy avoids first attack unless slowed/stunned.
```

Encourages disruption, not brute force.

Use for: Rogues, panthers, teleporting shades. Countered by: Stuns, roots, slows, traps.

---

## ☠ 8. Corruption / Aura Zones

Standing near the enemy inflicts status or drains Pool.

```
Aura effects apply each round:
- poison cloud, sanity drain, frost aura
- lose 1 Pool per round inside aura radius
```

Push/pull combat movement.

Use for: Demons, plague beasts, necrotic spirits. Countered by: Ranged tactics, cleansing abilities.

---

## 🔗 9. Linked Enemies

Enemies share buffs/HP/mechanics.

```
Hitting one affects another.
Kill order matters.
```

Example variants:

- Shared HP
- Shared damage reflection
- Killing one enrages the other

Use for: Cult pairs, bonded golems, twin bosses. Countered by: Focus-fire planning or split tactics.

---

# 🧩 Summary Table (Quick GM Reference)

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

---

*Next build step: Monster examples, counter abilities, encounter templates.*

