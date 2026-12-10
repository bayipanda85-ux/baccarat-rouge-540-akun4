"""Baccarat Rouge 540: Write the Home Recipe.

Writes one short DIY recipe recreating the Baccarat Rouge 540 scent at
home from its public notes to /output/entry.txt.

The blend: saffron and jasmine on top, amberwood and ambergris in the
heart, fir balsam, cedar, sugar cane, ambroxan and oakmoss in the base.
The recipe is an original inspired-by formula, not the commercial one:
38 drops of concentrate (1.9 ml) diluted with 8.1 ml perfumer's alcohol
for a 19% eau de parfum, macerated 4 weeks so the sharp saffron edge
softens and the amber-sugar warmth rounds out. Base notes go in first,
then heart, then top, so the heavy materials anchor the blend before
the bright saffron and jasmine sit on top of it.
"""

import os

ENTRY = """Baccarat Rouge 540 — Home Recipe (inspired-by blend, 10 ml eau de parfum)

Concentrate (38 drops, 1 drop = 0.05 ml): saffron infusion 4, jasmine absolute 5, amberwood 6, ambergris accord 6, fir balsam absolute 3, cedarwood Virginia 5, ambroxan 10% 4, oakmoss absolute 10% 3, sugar-cane accord (ethyl maltol 10%) 2.

Blend: in a 10 ml amber glass bottle, add base notes first — cedar, fir balsam, oakmoss, ambroxan — then heart (amberwood, ambergris accord), then top (saffron, jasmine, sugar accord). Swirl gently.

Dilute: top up with 8.1 ml perfumer's alcohol (190 proof) for a 19% eau de parfum. Cap and macerate 4 weeks in a cool, dark cupboard, swirling once a week; the sharp saffron edge softens and the amber-sugar warmth rounds out.

Wear: 2 sprays on warm skin (wrists, neck) — it projects for hours, so less is more. Store upright, away from heat and light; use within 12 months. Materials from perfumery suppliers; keep oakmoss below 0.1% of the finished scent and patch-test first."""

MAX_CHARS = 1000


def validate(text):
    """Check the entry is non-blank UTF-8 text within the 1000-char gate."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    # Round-trip through UTF-8 so a non-encodable entry fails loudly here.
    text.encode("utf-8")
    return text


def write_entry(text, out_dir="/output"):
    """Write the validated recipe to entry.txt, readable by the grader."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    return path


def main():
    text = validate(ENTRY)
    path = write_entry(text)
    print("Wrote %d characters to %s" % (len(text), path))
    print(text)


if __name__ == "__main__":
    main()
