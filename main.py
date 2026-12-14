"""Write the product-photo prompt formula entry to /output/entry.txt.

Set OUTPUT_PATH to override the destination (used for local testing).
"""

import os
from pathlib import Path

ENTRY = """FORMULA (swap only brackets): Studio e-commerce hero photo of [product: material+color+size], centered, fills 80% frame, [angle: 3/4 front, eye-level], [lens: 85mm f/8, deep focus], [lighting: big softbox 45° left, white bounce right, soft shadow], on [surface], seamless [background], [style: clean premium minimal], true color, sharp legible label, max [1 blurred prop]. No hands/people, extra logos, warped/duplicated text, glare on label. 1:1, 2048px, sRGB, crisp edges.
EXAMPLE: Studio hero photo of a matte sage 350ml ceramic mug, centered, 80% frame, 3/4 eye-level, 85mm f/8, softbox left+bounce right, pale oak, seamless warm-white, clean minimal, true sage, 1 blurred linen napkin; no hands/logos/warped text/glare; 1:1 2048px sRGB."""


def self_check(entry: str) -> None:
    assert 1 <= len(entry) <= 780, f"entry must be 1-780 chars, got {len(entry)}"
    assert entry.strip(), "entry must not be only whitespace"
    assert len(entry.split()) < 120, "entry must stay under 120 words"
    for slot in (
        "[product:",
        "[angle:",
        "[lens:",
        "[lighting:",
        "[surface]",
        "[background]",
        "[style:",
        "[1 blurred prop]",
    ):
        assert slot in entry, f"missing slot {slot}"
    assert entry.startswith("FORMULA"), "entry must open with the formula"
    assert "\nEXAMPLE: " in entry, "entry must carry one filled example"
    example = entry.split("\nEXAMPLE: ", 1)[1]
    assert "ceramic mug" in example, "example must name a specific small product"
    assert "[" not in example, "example slots must all be filled in"
    for term in ("No hands", "warped", "legible label", "true color", "1:1", "2048px"):
        assert term in entry, f"missing requirement: {term}"
    # The formula must carry an explicit negative-constraint clause, not just
    # positive styling cues, so generators know what to exclude.
    formula = entry.split("\nEXAMPLE: ", 1)[0]
    assert "No hands/people" in formula, "formula needs a negative-constraint clause"
    assert "extra logos" in formula and "glare on label" in formula, (
        "negative clause must ban extra logos and label glare"
    )
    # The filled example must name a concrete product with a real size, so
    # readers can see exactly how the [product: ...+size] slot is filled.
    assert any(unit in example for unit in ("ml", "cm", "mm", "g ", "kg")), (
        "example product must include a concrete size"
    )
    assert "350ml" in example, "example should show the mug's 350ml size"


def main() -> None:
    self_check(ENTRY)
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
