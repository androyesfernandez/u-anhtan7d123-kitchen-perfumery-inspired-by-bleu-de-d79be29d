#!/usr/bin/env python3
"""Kitchen Perfumery: a Bleu-inspired DIY perfume recipe writer.

Writes one complete recipe (in grams) to /output/entry.txt, honouring
the OUTPUT_DIR environment variable when set, and falling back to
./entry.txt when /output is not writable. The recipe is validated
before anything is written.
"""

import os
import re
import sys

ENTRY = """Bleu-inspired kitchen perfume, 30.00g at 20% (cosmetic-grade oils)
Top 1.80g: lemon 1.50g, mint 0.30g. Heart 2.10g: grapefruit 1.20g, ginger 0.90g. Base 2.10g: cedarwood 1.10g, sandalwood 0.70g, incense 0.30g. Oils 6.00g (1.80+2.10+2.10); perfumer's alcohol 24.00g; total 30.00g.
Tare an amber bottle on a 0.01g scale. Add base, heart, then top oils, swirling 30 seconds after each; pour alcohol in slowly, cap, shake 60 seconds. Citrus-mint opens fresh, ginger warms, woods/incense dry down clean.
Macerate 21 days cool/dark, shaking daily week 1, then twice weekly; rest 48 hours, label date.
Patch test: 1 drop on inner elbow, wait 24 hours; stop if redness, itching or burning. Avoid eyes, broken skin, sun on sprayed skin 12 hours; flammable, keep from flame."""

NOTES = ("lemon", "grapefruit", "mint", "ginger",
         "cedarwood", "sandalwood", "incense")


def ingredient_grams(text, name):
    """Return the gram amount stated right after an ingredient name."""
    match = re.search(r"\b" + re.escape(name) + r"\s+(\d+(?:\.\d+)?)g\b", text)
    if match is None:
        raise ValueError(f"no gram amount found for {name}")
    return float(match.group(1))


def validate(text):
    """Check length, notes, gram totals and the safety line."""
    if not 1 <= len(text) <= 800:
        raise ValueError(f"entry length {len(text)} outside 1-800 characters")
    lowered = text.lower()
    missing = [note for note in NOTES if note not in lowered]
    if missing:
        raise ValueError(f"missing notes: {', '.join(missing)}")
    oils = sum(ingredient_grams(lowered, note) for note in NOTES)
    alcohol = ingredient_grams(lowered, "perfumer's alcohol")
    if abs(oils - 6.00) > 0.005:
        raise ValueError(f"oils total {oils:.2f}g, expected 6.00g")
    if abs(oils + alcohol - 30.00) > 0.005:
        raise ValueError(f"grand total {oils + alcohol:.2f}g, expected 30.00g")
    tiers = {
        "top": ("lemon", "mint"),
        "heart": ("grapefruit", "ginger"),
        "base": ("cedarwood", "sandalwood", "incense"),
    }
    expected_tiers = {"top": 1.80, "heart": 2.10, "base": 2.10}
    for tier, members in tiers.items():
        subtotal = sum(ingredient_grams(lowered, note) for note in members)
        if abs(subtotal - expected_tiers[tier]) > 0.005:
            raise ValueError(
                f"{tier} subtotal {subtotal:.2f}g, "
                f"expected {expected_tiers[tier]:.2f}g"
            )
        if any(ingredient_grams(lowered, note) <= 0 for note in members):
            raise ValueError(f"every {tier} oil must weigh more than 0g")
    concentration = oils / (oils + alcohol) * 100
    if abs(concentration - 20.0) > 0.01 or "20%" not in text:
        raise ValueError(f"concentration {concentration:.1f}%, expected 20%")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    last_line = text.strip().splitlines()[-1].lower()
    if "patch test" not in last_line:
        raise ValueError("last line must contain the patch test note")


def output_path():
    """Pick the destination: OUTPUT_DIR, else /output, else ./entry.txt."""
    env_dir = os.environ.get("OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(".", "entry.txt")


def main():
    validate(ENTRY)
    path = output_path()
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    try:
        with open(path, "w", encoding="utf-8", newline="") as handle:
            handle.write(ENTRY)
    except OSError:
        if os.environ.get("OUTPUT_DIR"):
            raise
        path = os.path.join(".", "entry.txt")
        with open(path, "w", encoding="utf-8", newline="") as handle:
            handle.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
