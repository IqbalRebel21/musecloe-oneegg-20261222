"""One Egg, One Seriously Upgraded Breakfast -- make.fun entry.

Brief: one plain-text line, under 180 characters, no URLs or hashtags,
describing how ONE plain egg becomes the best quick breakfast with ONE
smart addition or trick. Judged pairwise by an everyday home cook:
on-brief first, then instant craving, simplicity, flavor punch, and a
smart-not-gratuitous trick. Length for its own sake does not count.

Why a new concept: the previous entry (a chili-crisp fried egg) ranked
541 of about 4,715 in round 2, and nearly every neighbour around ranks
536-546 was also chili-crisp or feta-lace. The concept was saturated and
indistinguishable, toast read as a second addition, and the technique
wording was generic. So this iteration deliberately avoids chili crisp
and feta entirely, adds no serving vessel that could read as a second
topping, and leads with the trick itself.

Candidate pairwise evaluation (craving / simplicity / punch / smartness /
on-brief), each candidate first against the chili-crisp baseline, then
against each other:

1. Pesto-fried egg -- WINNER. Against the baseline it keeps everything
   that worked (crisp lacy edges, jammy yolk, 90-second pan fry) while
   swapping the saturated red-chili note for a green basil-garlic one
   nobody in the neighbouring ranks is using. It is the smartest trick
   of the set: one spoonful of pesto is not a topping, it REPLACES the
   cooking oil, and that single spoonful quietly delivers fat, basil,
   garlic, parmesan and salt at once. Maximum flavour punch per added
   ingredient, one pan, no second item, and the "skip the oil" hook
   proves the one-addition rule in the first three words.
2. Egg poached in jarred salsa -- the closest rival. One jar genuinely
   is sauce, spice, vegetables and acid in a single addition, so it
   beats the baseline on smartness and brightness. It loses to pesto
   on craving and simplicity: four covered minutes instead of ninety
   seconds, silky poached whites instead of crisp edges, and a bowl of
   sauce with no vessel to eat it on, which makes it feel less like a
   standalone breakfast.
3. Parmesan frico-skirt egg -- huge crunch and umami, but a lacy cheese
   skirt sits too close to the feta-lace entries crowding the baseline's
   neighbourhood, and it risks a greasy, one-note salt bomb. Pesto gives
   the same crisp-edge pleasure with herb and garlic contrast on top.
4. Miso-butter scramble -- deep umami and soft curds, but "miso butter"
   reads as two additions unless pre-mixed, scrambles give no crisp
   texture contrast, and it needs gentle stirring rather than one
   decisive fry. Loses to pesto on on-brief clarity and texture.
5. Kimchi-crisped egg -- real punch and crunch, and clearly distinct,
   but the funk and acidity polarise an everyday home-cook judge, and
   wet kimchi fights the crisping it promises. Pesto is the same
   one-spoonful idea with broader instant craving.
6. Scallion-oil steamed egg -- elegant and silky, but steaming is the
   slowest option here, the flavour is the mildest, and custard-soft
   texture gives the weakest contrast against a jammy yolk.
7. Grated salted yolk over a fried egg -- clever egg-on-egg umami snow,
   but a cured salted yolk is not an everyday pantry item, grating is
   fiddly for a quick breakfast, and the punch is narrower than pesto's
   basil-garlic-parmesan trio.

The winning line therefore names exactly one egg and exactly one
addition (one spoonful of pesto), proves speed with a 90-second cue,
states the trick up front (the pesto replaces the oil rather than
joining it), and lands a vivid contrast: crisp lacy edges against a
rich, jammy yolk. No toast, bread or rice sneaks in as a second item.
"""

import re
from pathlib import Path

ENTRY = (
    "Skip the oil: fry one egg in one spoonful of pesto for 90 seconds, "
    "so basil-garlic oil crisps its lacy edges, parmesan seasons it, "
    "yolk stays rich and jammy."
)

MAX_LENGTH = 180  # brief: strictly under 180 characters
ADDITION = "pesto"


def validate(line: str) -> str:
    """Enforce every hard rule of the brief; return the line if valid."""
    if not isinstance(line, str) or not line.strip():
        raise ValueError("entry must be a non-empty string")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single plain-text line")
    if len(line) >= MAX_LENGTH:
        raise ValueError(
            f"entry is {len(line)} characters; brief requires under {MAX_LENGTH}"
        )
    try:
        line.encode("ascii")
    except UnicodeEncodeError as exc:
        raise ValueError("entry must be plain ASCII") from exc
    lowered = line.lower()
    for banned in ("http", "www", "#", "@"):
        if banned in lowered:
            raise ValueError(f"entry must not contain {banned!r} (no URLs/hashtags)")
    if not re.search(r"\bone egg\b", lowered):
        raise ValueError("entry must name exactly one egg ('one egg')")
    if ADDITION not in lowered:
        raise ValueError(f"entry must name its one addition ({ADDITION!r})")
    return line


OUTPUT_PATH = Path("/output/entry.txt")


def self_check() -> None:
    """Prove the validator actually bites, not just that ENTRY passes.

    Each malformed variant must be rejected; if any slips through, the
    entry is not safe to submit and this raises before anything is
    written. The valid ENTRY itself is checked last.
    """
    bad_lines = [
        "x" * MAX_LENGTH,  # over the length limit
        "one egg with pesto\nand a second line",  # not one line
        "one egg with pesto #breakfast",  # hashtag
        "one egg with pesto, see www.example.com",  # URL
        "fry an egg in pesto for 90 seconds",  # never says "one egg"
        "fry one egg in oil for 90 seconds",  # addition missing
        "fry one egg in pesto, cafe\u0301 style",  # non-ASCII
    ]
    for bad in bad_lines:
        try:
            validate(bad)
        except ValueError:
            continue
        raise AssertionError(f"validator wrongly accepted: {bad!r}")
    validate(ENTRY)


def main() -> None:
    """Validate the entry, write it to /output/entry.txt, and print it."""
    self_check()
    line = validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="ascii")
    print(line)


if __name__ == "__main__":
    main()
