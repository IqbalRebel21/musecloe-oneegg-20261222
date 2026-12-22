"""One Egg, One Seriously Upgraded Breakfast — make.fun entry.

The judge is an everyday home cook weighing, in order: on-brief (one plain
egg, one smart addition or trick, quick breakfast), instant craving,
simplicity, flavor punch, and whether the single trick feels smart rather
than gratuitous. Length for its own sake does not count.

Candidates considered and compared pairwise on craving / simplicity /
punch / smartness:

- Chili-crisp fried egg: the egg fries *in* the condiment instead of plain
  oil, so one spoonful delivers heat, crunch, garlic-shallot savoriness and
  the frying fat at once. Basting the yolk with that fiery oil is the smart
  technique half: whites go lacy-crisp while the yolk stays jammy, a real
  texture contrast from a single pan in about ninety seconds.
- Feta-lace egg: crumbled feta sizzled into a salty golden lace under the
  egg. Genuinely smart and shatteringly crisp, but the flavor punch is
  mostly salt and tang; it loses the craving round to chili heat + crunch.
- Miso-butter scramble: deep umami, silky curds, very simple. Loses on
  visual craving — no crisp edges, no color, nothing to picture biting.
- Pesto-fried egg: basil, garlic and parmesan in one spoonful, summery and
  smart. Loses on punch to chili crisp and reads slightly lunch-like.
- Kewpie-and-furikake egg: delicious, but that is two additions, off-brief.
- Soy-marinated jammy egg: superb flavor, but an overnight marinade is the
  opposite of a quick breakfast, so it fails the brief's speed test.
- Brown-butter egg: nutty and elegant, yet too subtle to win a craving
  contest against heat, crunch and a jammy yolk.
- Harissa-butter egg: strong punch, but harissa butter is a compound the
  reader must first make, so it is less simple than one jarred spoonful.

The chili-crisp line wins because every clause earns its place: the time
cue proves "quick", "one egg" and "a spoonful" prove "one smart addition",
basting proves technique, lacy-crisp versus jammy is the texture contrast
that creates craving, and toast catching every drop promises none of the
flavored oil is wasted. No second topping sneaks in.
"""

ENTRY = (
    "In 90 seconds: fry one egg in a spoonful of chili crisp, basting the "
    "yolk with its fiery oil until whites are lacy-crisp and yolk jammy; "
    "slide onto toast to catch every drop."
)


def validate(entry: str) -> str:
    """Enforce the brief before anything is written.

    The gate accepts 1-199 UTF-8 characters, but the brief itself caps the
    line under 180 characters, plain text only, no URLs, no hashtags, and
    a single line. Checking the stricter brief here means a future edit
    that breaks the sponsor's rules fails loudly instead of silently
    entering a line the judge was told to penalize.
    """
    assert entry == entry.strip(), "no leading/trailing whitespace"
    assert "\n" not in entry and "\r" not in entry, "must be one line"
    assert 1 <= len(entry) < 180, f"length {len(entry)} not under 180"
    assert entry.isascii(), "plain ASCII text only"
    lowered = entry.lower()
    for banned in ("http", "www.", "#", "@"):
        assert banned not in lowered, f"banned token present: {banned}"
    assert "one egg" in lowered, "must name the single egg"
    assert "chili crisp" in lowered, "must name the one smart addition"
    return entry


def main() -> None:
    """Write the validated one-line entry to /output/entry.txt."""
    import os

    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(f"wrote {len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()
