#!/usr/bin/env python3
"""Three cheap things, one hot oven, a plate that eats expensive.

Potatoes and butter do the crisping; parmesan snows over the top
like it was always meant to be there. One line, standard library
only, written to /output/entry.txt every run, byte for byte.
"""

from pathlib import Path

RECIPE = (
    "Potatoes, butter, parmesan: smash boiled potatoes flat, roast "
    "at 220\u00b0C in foaming butter till lacy-edged; snow parmesan "
    "over. Crisp, rich, restaurant-loud."
)
LIMIT = 160
DESTINATION = Path("/output/entry.txt")


def gate(text):
    if not 1 <= len(text) <= LIMIT:
        return "length outside 1-160"
    if text != text.strip():
        return "stray outer whitespace"
    if "\n" in text or "\r" in text:
        return "must stay a single line"
    for needed in ("Potatoes", "butter", "parmesan"):
        if needed not in text:
            return f"missing ingredient: {needed}"
    return None


def serve():
    complaint = gate(RECIPE)
    if complaint:
        raise SystemExit(complaint)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(RECIPE, encoding="utf-8")
    # Verify the plate before it leaves the kitchen: exact bytes,
    # one line, inside the limit, all three ingredients present.
    plated = DESTINATION.read_text(encoding="utf-8")
    assert plated == RECIPE
    assert gate(plated) is None
    print(f"{plated}  [{len(plated)} chars]")


if __name__ == "__main__":
    serve()
