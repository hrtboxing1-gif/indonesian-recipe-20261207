# main.py — make.fun entry: "One Perfect Dish: The Indonesian Recipe"
# (u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3).
# Writes the Rendang Sapi recipe to /output/entry.txt
# (or $MAKEFUN_OUTPUT_DIR/entry.txt). Python 3, standard library only.
# No network. The recipe is 928 characters; the bounty gate allows 1-1000.
import os

ENTRY = """RENDANG SAPI (Beef Rendang) - West Sumatra, Serves 4, 3-3.5hrs
BEEF: 1kg marbled chuck, 4cm cubes, DO NOT blanch
SPICE PASTE (blitz smooth): 10 shallots, 6 garlic, 5cm galangal, 4cm turmeric, 3cm ginger, 8 soaked dried red chillies, 4 candlenuts, 1 tsp coriander seeds
COOKING BASE: 1L full-fat coconut milk, 2 bruised lemongrass stalks, 4 kaffir lime leaves, 1 turmeric leaf, 2cm cinnamon, 3 star anise, 1 tsp seedless tamarind paste, 1 tsp sea salt, 1.5 tsp grated palm sugar
STEPS: 1. Fry paste in 2 tbsp coconut oil 5 mins until fragrant, oil separates
2. Toss beef to coat fully, pour in coconut milk + all base ingredients, NO extra water
3. Simmer on lowest heat, lid off, stir every 10 mins in final 1hr to avoid burning
4. Done when sauce is dark glossy brown, clinging tightly to beef, shreds easily with fork
Serve with steamed jasmine rice. Rich toasted coconut, zesty lime leaf, deep spicy warmth lingers for hours."""

# Gate: 1-1000 characters, no trailing newline, no trailing spaces on a line.
if not 1 <= len(ENTRY) <= 1000:
    raise SystemExit(f"entry is {len(ENTRY)} chars; gate allows 1-1000")
if ENTRY.endswith("\n"):
    raise SystemExit("entry must not end with a newline")
bad = [ln for ln in ENTRY.split("\n") if ln != ln.rstrip()]
if bad:
    raise SystemExit(f"entry has trailing whitespace: {bad[0][:40]!r}")

# Completeness check: a cookable recipe needs the dish, the amounts and the
# steps — all four blocks must be present, and the steps must number four.
for marker in ("RENDANG SAPI", "BEEF:", "SPICE PASTE", "COOKING BASE", "STEPS:"):
    if marker not in ENTRY:
        raise SystemExit(f"entry is missing required block {marker}")
import re
step_lines = [ln for ln in ENTRY.split("\n")
              if re.match(r"^(STEPS: )?[1-4]\. ", ln)]
if len(step_lines) != 4:
    raise SystemExit(f"entry has {len(step_lines)} steps; expected 4")
print("Completeness check passed: dish, amounts and 4 steps present")

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(OUT_DIR, exist_ok=True)
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")
with open(OUT_PATH, "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(f"Wrote {len(ENTRY)} chars to {OUT_PATH}")

# The file on disk must hold exactly the entry's UTF-8 bytes.
if os.path.getsize(OUT_PATH) != len(ENTRY.encode("utf-8")):
    raise SystemExit("mismatch: written file size differs from entry bytes")
print("Byte check passed: file size matches entry bytes")

# The written output must match the entry text kept in the repo.
here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, "entry.txt"), encoding="utf-8") as f:
    if f.read() != ENTRY:
        raise SystemExit("mismatch: written entry differs from entry.txt")
print("Self-check passed: output matches entry.txt")
