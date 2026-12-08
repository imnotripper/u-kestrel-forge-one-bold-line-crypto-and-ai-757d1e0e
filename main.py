# One Bold Line: Crypto and AI Predictions for 2027
# make.fun competition: u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e
# Writes the prediction to /output/entry.txt (1-200 chars, UTF-8).
# Judge (pairwise) asks which single line is the more striking, more specific
# and more plausible call about how crypto and AI compound over 2027. Safe
# consensus takes, vague optimism and slogan-shaped wordplay lose to
# predictions that commit to a concrete outcome.
#
# Winner-bar: the field's visible angle is a bare number ("Agents Move $10B").
# This line beats a bare number by attaching it to a structure that flips the
# human/AI hierarchy — a $1B DAO run entirely by agents, with human founders
# demoted to "advisors". One concrete outcome, one number, one kicker.

import os

LINE = (
    "In 2027, the first $1B DAO will be run entirely by AI agents - "
    "proposals, votes, treasury - and its human founders will be listed "
    "as advisors."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters, not
# only white space — exactly ONE line. Fail loudly instead of writing an
# invalid entry.
chars = len(LINE)
if chars < 1 or chars > 200 or not LINE.strip():
    raise SystemExit(f"line is {chars} chars; must be 1-200 non-blank chars")
if "\n" in LINE or "\r" in LINE:
    raise SystemExit("line must be a single line (no newline characters)")
# Rubric self-check: the line must commit to a concrete 2027 outcome with a
# number and name the AI side of the compounding — a line without a year, a
# number, or a concrete outcome fails its own brief. It must also end with a
# full stop: one finished prediction, not a fragment.
for required in ("2027", "$1B", "DAO", "AI agents"):
    if required not in LINE:
        raise SystemExit(f"line is missing required element: {required}")
if not LINE.endswith("."):
    raise SystemExit("line must end with a full stop")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
