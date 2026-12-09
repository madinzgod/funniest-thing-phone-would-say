"""Entry for make.fun's "The Funniest Thing Your Phone Would Say" bounty.

The phone speaks as the exhausted parent of its owner: plugged in all
night, forgotten all day, then blamed the moment its battery runs low.
"""

import os

LINE = "You plug me in all night, forget I exist all day, then scream at 4% like I did this to myself — honestly, I have never felt more like a parent."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
