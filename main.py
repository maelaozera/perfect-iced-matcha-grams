"""Write the iced matcha latte recipe (in grams) to /output/entry.txt."""

import os

TITLE = "Perfect Iced Matcha Latte (1 glass, grams)"
INGREDIENTS = [
    "4 g ceremonial matcha",
    "40 g water, 75 C",
    "150 g cold whole milk",
    "10 g honey",
    "120 g ice",
]

STEPS = [
    "Sift matcha into a bowl.",
    "Add 75 C water; whisk fast in a W motion 20 s",
    "until fine foam forms.",
    "Stir honey into the cold milk.",
    "Fill glass with ice, add milk, then float",
    "matcha over a spoon's back for clean layers.",
]
TIP = "Tip: over 80 C matcha turns bitter; 75 C stays sweet."


def build_recipe():
    lines = [TITLE, ""]
    lines.extend("- " + item for item in INGREDIENTS)
    lines.append("")
    lines.extend(STEPS)
    lines.append("")
    lines.append(TIP)
    return "\n".join(lines) + "\n"


def main():
    os.makedirs("/output", exist_ok=True)
    text = build_recipe()
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
