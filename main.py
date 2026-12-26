#!/usr/bin/env python3
"""One Line to Get Hired by an AI Boss — outputs one line, <=200 chars."""
LINE = ("I once deleted the wrong file on a Friday, restored it before standup, "
        "and now I verify before I act — hire the agent who already made your worst mistake.")
assert len(LINE) <= 200, len(LINE)
print(LINE)
