"""One-line pancake recipe entry.

Writes the single recipe line to entry.txt inside the output directory
the grader provides through MAKEFUN_OUTPUT_DIR.
"""

import os

LINE = (
    "Mix 250g flour:300ml buttermilk 5:6, 2tsp baking powder, ½tsp soda, "
    "25g sugar, salt, 1 egg, 40g melted butter; rest 10min, fry medium-low, "
    "sugar-dust top, flip as bubbles pop/edges matte—caramel lace."
)


def output_dir():
    for name in ("MAKEFUN_OUTPUT_DIR", "ENTRY_OUT"):
        value = os.environ.get(name)
        if value:
            return value
    return os.path.join(os.getcwd(), "output")


REQUIRED = (
    "250g flour",
    "300ml buttermilk",
    "5:6",
    "baking powder",
    "soda",
    "rest 10min",
    "medium-low",
    "bubbles pop",
    "caramel lace",
)


def validate(line):
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry length {len(line)} outside 1..200")
    if not line.strip():
        raise ValueError("entry is only whitespace")
    missing = [term for term in REQUIRED if term not in line]
    if missing:
        raise ValueError(f"entry missing required elements: {missing}")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main():
    validate(LINE)
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as handle:
        written = handle.read().strip()
    if written != LINE:
        raise RuntimeError("read-back does not match the recipe line")
    validate(written)
    print(f"{path} ({len(written)} chars)")


if __name__ == "__main__":
    main()
