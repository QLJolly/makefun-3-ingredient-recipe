"""Write a 3-ingredient home recipe that tastes expensive to /output/entry.txt.

Gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters, one line.
"""

import os

RECIPE = (
    "Brown butter until nutty, sear scallops in it, finish with lemon: "
    "three ingredients, one pan, and it tastes like a $60 plate at a French bistro."
)


def validate(text: str) -> None:
    """Gate the recipe before writing: UTF-8, 1-160 chars, exactly one line."""
    text.encode("utf-8")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry is {len(text)} chars, must be 1-160")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> None:
    validate(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
