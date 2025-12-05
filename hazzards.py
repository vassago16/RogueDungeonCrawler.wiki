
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
