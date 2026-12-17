#!/usr/bin/env python3
"""Midnight Pantry Rescue Recipe Cards.

One recipe card for a real late-night dish from pantry staples.
Writes MAKEFUN_OUTPUT_DIR/entry.txt ("." when the variable is unset).
Python 3.13, standard library only, no network.
"""

import os

CARD = {
    "title": "MIDNIGHT SOY-BUTTER GARLIC NOODLES",
    "hook": "3 a.m. hunger, one pan, nothing left to buy.",
    "needs": [
        "1 pack instant noodles (sachet discarded)",
        "1 tbsp butter",
        "2 cloves garlic, thinly sliced",
        "1 tbsp soy sauce",
        "1 tsp sugar",
        "A pinch of chilli flakes",
        "1 egg",
        "Spring onion, if you have it",
    ],
    "method": [
        "Boil the noodles 2 minutes, then drain, keeping 3 tbsp of the cooking water.",
        "Melt the butter on medium heat. Fry the garlic 30 seconds, until pale gold -- brown garlic ruins it.",
        "Toss in the noodles, soy sauce, sugar and the saved water. Stir 1 minute until glossy.",
        "Slide in the egg and fry 90 seconds. The yolk must still be runny.",
        "Top with the spring onion, if you have it, and eat standing up, straight from the pan.",
    ],
    "tip": (
        "PRO TIP: The starchy noodle water is the whole sauce -- it makes "
        "the soy and butter cling to the noodles instead of pooling at the bottom."
    ),
}


def render(card):
    blocks = [card["title"], card["hook"], "YOU NEED"]
    blocks += card["needs"]
    blocks.append("METHOD")
    blocks += [f"{i}. {step}" for i, step in enumerate(card["method"], 1)]
    blocks.append(card["tip"])
    return "\n\n".join(
        [
            "\n".join(blocks[:2]),
            "\n".join(blocks[2:11]),
            "\n".join(blocks[11:17]),
            blocks[17],
        ]
    ) + "\n"


def write_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(render(CARD))


if __name__ == "__main__":
    write_entry()
