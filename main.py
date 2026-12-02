"""Midnight Soy-Honey Butter Toast — make.fun entry program.

Writes one fixed recipe text to /output/entry.txt (or $OUTPUT_PATH).
Deterministic: no network, no clock, no randomness.
"""

import os

TEXT = """Midnight Soy-Honey Butter Toast

One thick slice of white bread. Toast it until the edges turn deep gold and the middle stays soft.

Melt 1 tablespoon salted butter in a small pan, stir in 1 teaspoon honey and 1/2 teaspoon soy sauce, until it bubbles into a glossy amber glaze.

Brush the glaze over the hot toast so it soaks into every crater. Scatter 1 teaspoon sesame seeds over the top.

Bite in: shattering crisp edges, buttery middle, salty-sweet umami lacquer, and a nutty sesame snap. Three minutes, one pan, zero skill — a midnight snack from a tiny Tokyo cafe."""

def main():
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
