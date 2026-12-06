#!/usr/bin/env python3
"""Write one concrete Indonesian recipe to /output/entry.txt.

The grader runs this once (twice on the final) in a network-less sandbox:
nothing but the Python standard library is available, so the recipe is
assembled from plain data below and written as UTF-8 text.
"""

from pathlib import Path

DISH = "Rendang Daging Minang (West Sumatra)"
META = "Serves 4 - 2.5 hours"
INTRO = (
    "It ends as a dark mahogany paste smelling of coriander and lemongrass, "
    "the beef fork-tender, never shredded."
)

# The pot: beef, coconut milk and aromatics.
BASE_INGREDIENTS = (
    "1 kg beef chuck, 4 cm cubes",
    "800 ml thick coconut milk",
    "2 lemongrass stalks, bruised",
    "4 kaffir lime leaves, torn",
    "1 tbsp tamarind paste",
    "2 tsp salt",
)

# The spice paste, blended smooth before it goes in.
PASTE_INGREDIENTS = (
    "12 shallots",
    "8 garlic",
    "150 g red chilies",
    "4 cm ginger",
    "4 cm galangal",
    "3 cm turmeric",
    "4 candlenuts",
    "1 tbsp coriander seeds",
    "1 tsp fennel seeds",
)

STEPS = (
    "Toast coriander and fennel in a dry wok over medium heat 2 minutes, "
    "until nutty; grind and blend with the paste.",
    "Put everything but the tamarind in a heavy pot. Boil over high heat, "
    "then lower to a bare simmer.",
    "Simmer uncovered 2 hours, stirring every 10 minutes and scraping the "
    "bottom, until the oil pools at the edges and the paste is thick and brown.",
    "Stir in tamarind, taste, simmer 15 minutes more, until the paste is dark "
    "and glossy and the beef pulls apart under a fork. Rest 10 minutes; serve "
    "with rice.",
)

MAX_CHARS = 1000


def gate_ok(text: str) -> bool:
    """The gate: UTF-8 text of 1 to 1000 characters, not only white space."""
    return 1 <= len(text) <= MAX_CHARS and bool(text.strip())


def render() -> str:
    """Join the recipe into the exact text the gate judges."""
    paste = "Paste: " + ", ".join(PASTE_INGREDIENTS)
    ingredients = "\n".join((*BASE_INGREDIENTS, "", paste))
    numbered = "\n".join(f"{i}. {step}" for i, step in enumerate(STEPS, 1))
    return f"{DISH}\n{META}\n\n{INTRO}\n\n{ingredients}\n\n{numbered}\n"


def main() -> None:
    text = render()
    if not gate_ok(text):
        raise SystemExit(f"recipe is {len(text)} characters, gate allows 1-{MAX_CHARS}")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {out} ({len(text)} characters)")


if __name__ == "__main__":
    main()
