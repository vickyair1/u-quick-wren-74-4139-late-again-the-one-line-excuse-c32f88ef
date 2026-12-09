"""Late Again: The One-Line Excuse-Off entry.

Writes the entry's single excuse line to /output/entry.txt.

The champion excuse is one sentence, 125 characters (under the
140-character cap): a smart lock mistook a rushed face for an
intruder, so the narrator spent five minutes proving residency
to their own door. The comedy is the inversion — the security
device becomes the obstacle — delivered as a specific, plausible
mishap rather than a generic traffic or alarm-clock claim. The
text is fixed by design so every run produces identical output.
"""

import os

# Champion excuse: apology, mistaken-identity lockout, and the
# five-minute residency proof, all in a single sentence.
CHAMPION_EXCUSE = (
    "Sorry, my smart lock mistook my rushed face for an intruder, "
    "so I spent five minutes proving to my own door that I live here."
)


def validate(excuse: str) -> None:
    """Enforce the brief's one-line constraints before writing.

    Tournament rationale: the excuse wins on specificity and
    inversion — a named device, a timed five-minute consequence,
    and the narrator arguing with their own door. These checks
    guard the one-sentence, under-cap shape that lets that single
    image land without dilution.
    """
    assert excuse.strip(), "excuse must not be blank"
    assert "\n" not in excuse and "\r" not in excuse, "excuse must be a single line"
    assert len(excuse) <= 140, f"excuse is {len(excuse)} chars; cap is 140"
    assert excuse.endswith("."), "excuse must end as a complete sentence"
    assert excuse.count(".") == 1, "excuse must be exactly one sentence"


def main() -> None:
    validate(CHAMPION_EXCUSE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(CHAMPION_EXCUSE + "\n")


if __name__ == "__main__":
    main()
