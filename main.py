"""The 3-Ingredient Home Recipe That Tastes Expensive — make.fun entry.

Writes one original line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Three cheap ingredients, one small trick: browned butter.
"""
import os

MAX_CHARS = 160

LINE = (
    "Butter, white miso, eggs: brown butter till hazelnutty, whisk in "
    "2 tbsp miso off-heat, spoon over barely-set eggs — tastes like "
    "$28 brunch, costs coins."
)


def validate(text):
    """The entry is one line, non-empty, and inside the character cap."""
    assert text == text.strip(), "entry must not have padding"
    assert "\n" not in text and "\t" not in text, "entry must be one line"
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-160 characters"
    return text


def write_entry(path, text):
    """Write the entry and read it back; a partial write must fail loudly."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "entry.txt does not match the entry"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    write_entry(os.path.join(out_dir, "entry.txt"), validate(LINE))


if __name__ == "__main__":
    main()
