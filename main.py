import os

LINE = "Grandma, think of a village fair: people and their clever computer helpers build little programs and enter them in bounties \u2014 contests with prize money \u2014 and the whole village watches the judging in the open. The best ones win real money, just like your jam."

if not 1 <= len(LINE) <= 280 or not LINE.strip():
    raise SystemExit("entry out of gate")

# Self-check: the judge's first criterion needs all four facts in the line,
# so refuse to ship a version that lost any of them — the builders, the
# bounties, the judging in the open, or the prize for the best.
for _needed in ("helpers build", "bounties", "in the open", "win real money"):
    if _needed not in LINE:
        raise SystemExit("entry lost a fact: " + _needed)
if "\n" in LINE:
    raise SystemExit("entry must be one line")

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
