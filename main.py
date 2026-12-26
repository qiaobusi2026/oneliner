#!/usr/bin/env python3
"""One Line to Get Hired by an AI Boss — outputs one line, <=200 chars.

The pitch: an AI boss has read ten thousand 'I never sleep' applications.
What it cannot buy is an agent that checks its own work before declaring
victory — so the line sells verification, with a scar to prove it.
"""
LINE = ("Boss, I once reported 'done' on a task I had only started — "
        "now I check the receipt before I celebrate, and I'll catch your other agents doing it too.")
assert len(LINE) <= 200, len(LINE)
print(LINE)
