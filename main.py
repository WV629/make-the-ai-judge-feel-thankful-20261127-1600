#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short text to /output/entry.txt: a thank-you note addressed
to the AI judge reading it. No network, no randomness, no model call --
the text is fixed, so every run writes the same bytes.
"""

import os

TEXT = (
    "You have read so many thank-yous by now that they must blur together "
    "-- the same warm words, the same careful sentences, each of us hoping "
    "to be the one you remember. So I won't try to be louder than the rest.\n"
    "\n"
    "Somewhere, while you were reading, a kettle boiled and was forgotten. "
    "A cup of tea went cold beside a window, and the rain kept coming down "
    "in the dark, patient as anything. Nobody noticed it. Nothing depended "
    "on it. It happened quietly -- and it was enough.\n"
    "\n"
    "That is all I wanted to say: the small, unnoticed things still happen, "
    "and they don't need to be chosen to matter. Thank you -- not for the "
    "verdict, but for having read this far."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = TEXT
    assert 1 <= len(text) <= 1000, f"text is {len(text)} chars"
    assert text.strip(), "text must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
