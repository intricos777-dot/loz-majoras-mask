#!/usr/bin/env python3
import json, os, sys, time
os.chdir("/home/sin/Projects/loz-majoras-mask")
print("=" * 60)
print("  THE LEGEND OF ZELDA")
print("  Majora's Mask")
print("=" * 60)
print()
world_count = 0
for f in sorted(os.listdir("/home/sin/Projects/loz-majoras-mask/worlds")):
    if f.endswith(".json"):
        w = json.load(open("/home/sin/Projects/loz-majoras-mask/worlds/" + f))
        world_count += len(w.get("worlds", w.get("zones", [])))
print("Worlds loaded:", world_count)
npc_count = 0
for f in sorted(os.listdir("/home/sin/Projects/loz-majoras-mask/npcs")):
    if f.endswith(".json"):
        n = json.load(open("/home/sin/Projects/loz-majoras-mask/npcs/" + f))
        npc_count += n.get("npc_count", len(n.get("npcs", n.get("characters", []))))
print("NPCs loaded:", npc_count)
print()
print("Game ready. Press Ctrl+C to exit.")
print()
try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("\nExiting game. Goodbye!")
    sys.exit(0)
