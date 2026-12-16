#!/usr/bin/env python3
"""Kitchen perfumery entry: a Bleu-inspired recipe written to entry.txt."""
import os
import sys

TITLE = "Blue Hour Kitchen Perfume"

# Weights are grams of essential oil / absolute; the pyramid is checked below.
TOP = [("lemon oil", 1.2), ("mint oil", 0.4)]
HEART = [("grapefruit oil", 1.4), ("ginger oil", 0.6)]
BASE = [("cedarwood oil", 2.4), ("sandalwood oil", 2.0), ("incense oil", 1.0)]
ALCOHOL_G = 41.0


def layer_text(name, items):
    parts = ", ".join(f"{oil} {grams:.1f} g" for oil, grams in items)
    return f"{name}: {parts}."


def build_entry():
    oils = sum(g for layer in (TOP, HEART, BASE) for _, g in layer)
    total = oils + ALCOHOL_G
    assert abs(oils - 9.0) < 1e-9 and abs(total - 50.0) < 1e-9
    lines = [
        f"{TITLE} (makes {total:.0f} g)",
        layer_text("Top", TOP),
        layer_text("Heart", HEART),
        layer_text("Base", BASE),
        f"Oils total {oils:.0f} g; plus perfumer's alcohol {ALCOHOL_G:.0f} g.",
        "Mix: Tare a clean dark glass bottle on a kitchen scale. Add "
        "base oils one by one, then heart, then top, taring between "
        "each. Pour in alcohol slowly, cap, roll gently until clear.",
        "Macerate: Keep capped in a cool dark cupboard 3 weeks, shaking "
        "gently daily the first week. Rest 2 days, filter through a "
        "coffee filter into a spray bottle; store cool and dark.",
        "Patch test: Dab a pea-sized amount of the finished, "
        "alcohol-diluted blend on your inner elbow, wait 24 hours, and do "
        "not use it if you get redness or itching. Keep away from eyes "
        "and flames.",
    ]
    return "\n".join(lines) + "\n"


def main():
    dest = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    text = build_entry()
    # Gate self-check: 1..800 characters and not only whitespace.
    if not (1 <= len(text) <= 800) or not text.strip():
        raise SystemExit(f"gate check failed: {len(text)} characters")
    folder = os.path.dirname(os.path.abspath(dest))
    os.makedirs(folder, exist_ok=True)
    with open(dest, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(f"wrote {len(text)} characters to {dest}")


if __name__ == "__main__":
    main()
