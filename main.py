#!/usr/bin/env python3
"""Write the reusable AI image formula to entry.txt in the output directory.

The output directory is $MAKEFUN_OUTPUT_DIR when set, else /output.
Standard library only.
"""

import os
import tempfile

# Final formula, drafted in IDEA.md.
TEXT = (
    "ONE FORMULA, SAME FACE - the Mara Lock.\n"
    "Character anchor (never edit): Mara, 34, oval face, dark bob, left "
    "part, mole under the left eye, hazel eyes, faint scar "
    "through the right eyebrow, calm half-smile. Style lock: soft "
    "editorial photo, 85mm, shallow depth of field, muted teal-and-amber "
    "grade, film grain. Light lock: warm key light from camera-left "
    "at 45 degrees, soft shadows, catchlights at 10 o'clock.\n"
    "Template: [anchor] + wearing [outfit], [action] in [place], [style "
    "lock], [light lock], seed [fixed], negative: different person, "
    "changed hairstyle, extra mole, harsh flash, cartoon.\n"
    "Same Mara, three scenes: (1) navy coat, buying oranges at a rainy "
    "market; (2) cream sweater, reading by a train window at dusk; "
    "(3) black dress, laughing at a rooftop table, city bokeh behind.\n"
    "Checklist: mole under left eye? scar through right brow? bob and "
    "part unchanged? light camera-left, catchlights 10 o'clock? "
    "teal-and-amber, no palette creep? Two failures: regenerate, "
    "same seed, tighter crop."
)

MAX_CHARS = 1000


def validate(text: str) -> None:
    """Gate mirror plus structure: anchor, template, scenes, checklist."""
    if not text.strip():
        raise ValueError("formula must not be blank")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"formula must be 1-{MAX_CHARS} characters")
    for needle in ("Character anchor", "Template:", "three scenes", "Checklist"):
        if needle not in text:
            raise ValueError(f"formula is missing {needle!r}")


def main() -> None:
    validate(TEXT)
    output_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "/output"
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as tmp:
            tmp.write(TEXT + "\n")
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, target)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
