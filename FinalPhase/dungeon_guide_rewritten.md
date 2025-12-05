# 🏰 **Dungeon Master’s Guide — XP-Driven Dungeon Generation (Revised & Expanded)**

A complete guide for generating dynamic, scalable dungeons using XP pacing, procedural tables, cinematic boss rooms, and encounter-scaling rules.

---

# 📘 **Table of Contents**

1. [Introduction](#introduction)  
2. [Core Principles](#core-principles)  
3. [XP Targets & Dungeon Flow](#xp-targets--dungeon-flow)  
4. [Room Generation System](#room-generation-system)  
   - Room Type Table  
   - Tier 1 Combat Table  
   - Trap Table  
   - Ambush Procedure  
   - Rest Chamber Table  
5. [Boss Rooms](#boss-rooms)  
   - Design Principles  
   - Cinematic Elements  
   - Encounter Flow  
   - Boss Stats by Tier  
   - Sample Boss Scripts  
6. [Encounter Scaling System (Canonical)](#encounter-scaling-system-canonical)  
7. [Sample Tier 1 Dungeon Run](#sample-tier-1-dungeon-run)  
8. [Achievement System](#achievement-system)  
   - AI Achievement Generator  
   - Achievement Tables (Tiers 1–4)  
9. [Appendix](#appendix)  

---

# 🧭 **Introduction**

This guide provides a full toolkit for generating rogue-lite, XP-paced dungeons.  
By using XP as the *primary pacing metric*, dungeons naturally scale to player level while keeping resource pressure high and difficulty cinematic.

This system is optimized for:

- Procedural generation  
- Short or long play sessions  
- Boss-centric dungeon runs  
- Tactical chain-based combat  
- Narrative dungeon themes  

---

# 🎲 **Core Principles**

- **Tier Alignment:**  
  Players fight enemies of the same tier as the dungeon (Tier 1 → Tier 1 monsters).

- **XP-Driven Design:**  
  Dungeons grow until they hit the XP target **before the boss**, ensuring consistent pacing.

- **Resource Pressure:**  
  Ambushes, traps, and sustained combat drain pools before the boss fight.

- **Cinematic Boss Rooms:**  
  Boss fights are multi-phase set-pieces intended to be the climax of the run.

---

# 📈 **XP Targets & Dungeon Flow**

## **XP Target Ranges (Pre-Boss)**

| Tier | XP Before Boss | Boss XP | Total |
|------|----------------|---------|--------|
| **Tier 1** | 600–700 | 750 | 1,350–1,450 |
| **Tier 2** | 1,200–1,400 | 1,500 | 2,700–2,900 |
| **Tier 3** | 2,400–2,600 | 3,000 | 5,400–5,600 |

## **Pacing Rule**
Players should enter the boss room **one level below the next tier**, and the boss defeats or elevates them into the next.

---

# 🧩 **Room Generation System**

Generate rooms sequentially until the XP subtotal hits the target range.

## **Dungeon Algorithm**
1. **Initialize Tier & XP Target**  
2. **Generate Rooms**  
   - Roll room type  
   - Add XP  
   - Insert rest rooms as needed  
3. **Stop when XP is in range**  
4. **Place Boss Room**  

## **Tuning Tools**
- Add **low-XP combat (50–100 XP)** to fine-tune totals.  
- Add 1–2 **ambush rooms** to increase tension.  
- Insert **Rest Chambers** every 2–3 rooms.

---

## **Room Type Table (1d20)**

| d20 | Room Type |
|-----|-----------|
| 1–10 | Combat Room |
| 11–14 | Trap Room |
| 15–17 | Rest Chamber |
| 18–20 | Trap Monster Ambush |

---

## **Tier 1 Combat Monsters (1d20)**

| d20 | Encounter | AC | HP | Damage | XP |
|-----|-----------|----|----|--------|----|
| 1–5 | Skeleton Warrior ×2 | 13 | 12 ea | 1d6+2 | 100 |
| 6–10 | Goblin Raider ×3 | 12 | 8 ea | 1d6+2 | 150 |
| 11–15 | Cultist Acolyte ×2 | 12 | 10 ea | 1d8 spell | 100 |
| 16–20 | Dire Rat Pack ×3 | 12 | 6 ea | 1d4+1 | 150 |

**Low-XP Combat:**  
Use single skeleton / two goblins for **50–100 XP** when adjusting subtotals.

---

## **Trap Room Table (1d6)**

| d6 | Trap | Save | Damage | XP |
|----|------|------|--------|----|
| 1–2 | Dart Corridor | Reflex 15 | 2d6 | 50 |
| 3–4 | Pitfall | Reflex 13 | 2d6 + prone | 50 |
| 5 | Poison Gas | Fort 14 | 1d6 + poisoned | 50 |
| 6 | Falling Stones | Reflex 15 | 3d6 | 50 |

---

## **Ambush Room Procedure**
- Roll **once** on the Trap Table  
- Roll **once** on the Combat Table  
- Both trigger at once  
- Award **150–200 XP**

---

## **Rest Chambers (1d4)**

| d4 | Effect |
|----|--------|
| 1 | Short rest (HP full, 50% pools) |
| 2 | Loot cache |
| 3 | Shrine (Faith full) |
| 4 | Checkpoint (respawn here) |

---

# 👑 **Boss Rooms**

Boss rooms are cinematic set-pieces designed to last 4–6 rounds.

## **Design Principles**
- **Scale:** Larger than other rooms, distinct architecture  
- **Foreshadowing:** Clues in previous rooms  
- **Cinematic Entry:** Minions working, fleeing, chanting  
- **Fog Door:** Seals fight arena  

## **Cinematic Elements**
- Environmental storytelling  
- Sound cues  
- Rituals or minion behavior  
- Dramatic reveals  

---

## **Boss Stats by Tier**

| Tier | AC | HP | Specials | XP |
|------|----|----|----------|----|
| **1** | 16 | 60 | 1–2 | 750 |
| **2** | 18 | 90 | 2–3 | 1,500 |
| **3** | 20 | 120+ | 3–4 | 3,000 |

Boss HP assumes **+50% scaling baseline**.

---

# 🎬 **Sample Boss Scripts**

### **1. The Ritual Chamber — Shadow Priest**
- Phase 1: fire-shield  
- Phase 2: spectral chains  
- Phase 3: enraged soul drain  

### **2. The Infernal Forge — Forge Titan**
- Smashes weapons  
- Lava eruptions  
- Chamber collapse on phase 3  

### **3. The Abyssal Library — The Archivist**
- Knowledge drain  
- Exploding tomes  
- Word of Oblivion AoE  

---

# ⚔️ **Encounter Scaling System (Canonical)**

### Monster HP Scaling
- Boss HP +50% (default), up to +100% for hard modes  
- Elites +25–50%  
- Threshold mechanics