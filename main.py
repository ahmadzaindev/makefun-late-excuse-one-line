"""One Line: The Funniest Excuse for Being Late.

Gate: entry.txt 1-200 chars. Judge: one funny late excuse, fast
punchline, specific and absurd, deadpan, short and clean.
"""

import os

LIMIT = 200

CANDIDATES = [
    "Sorry I am late, the traffic was really bad this morning.",
    "My smartwatch scored my sleep 41, so I stayed in bed to protect the team from the other 59.",
    "I left on time, but my bus driver stopped to argue with a goose that had right of way and seniority.",
    "Sorry I'm late — I was early, panicked, went home to look less eager, and fell asleep on the couch in my coat.",
    "My neighbour's parrot learned my alarm, repeated it at 3 a.m., and I showered and went back to bed fully dressed.",
]

# Specific absurd furniture beats generic traffic; twist must end the line.
SPECIFIC = ["smartwatch", "sleep 41", "goose", "seniority", "parrot", "fully dressed", "less eager"]
TWIST = ["the other 59", "seniority", "in my coat", "fully dressed"]
BAD = ["traffic was really bad", "sorry i am late,"]


def score(text):
    low = text.lower()
    points = 0
    points += 4 * sum(w in low for w in SPECIFIC)
    points += 8 * sum(low.rstrip(".").endswith(w) for w in TWIST)
    points -= 10 * sum(w in low for w in BAD)
    if len(text) + 1 > LIMIT:
        points -= 1000
    points -= max(0, len(text) - 100) // 15  # economy: judge rewards short
    return points


def main():
    for cand in CANDIDATES:
        print(f"{score(cand):4d}  {len(cand) + 1:3d} chars  {cand}")
    best = max(CANDIDATES, key=score)
    assert "\n" not in best, "gate: exactly one line"
    assert "41" in best and "59" in best, "gate: concrete numbers carry the joke"
    assert 1 <= len(best) + 1 <= LIMIT, f"gate: {len(best)} chars over {LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print("WINNER:", best)


if __name__ == "__main__":
    main()
