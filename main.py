"""
The Homesick Robot — a one-liner about a song on repeat.

Angle: most robots in pop music are built to sound cold,
chrome-plated and perfectly in time. Daft Punk flipped that
script on 'Something About Us': the vocoder does not strut,
it sighs. That little processed breath is the whole entry.

Why 1 a.m. matters here:
  - Daylight listening is casual; a repeat at 1 a.m. is a ritual.
  - The room is quiet, so the sigh lands louder than the beat.
  - Homesickness is a nighttime feeling, never a noon feeling.

Why 'homesick' is the right word and not just 'sad':
  - Sad is a mood; homesick is a direction — toward somewhere.
  - The robot sounds like it remembers a place it cannot return to.
  - That ache gives a machine a past, which machines should not have.

Structure of the line:
  1. Artist and title up front, so the song is named plainly.
  2. A specific replayed moment — the vocoder sigh — not the hook.
  3. A closing claim that reframes the robot as the lonely one.

The joke, if there is one, is gentle: I am not comforting
the robot. At 1 a.m., the robot is comforting me, one sigh
at a time, on repeat until the room feels less empty.

Revision note: tightened the docstring after the first run —
cut a redundant paragraph about the bassline so the sigh,
not the groove, stays the centre of the piece. The entry
text itself was left untouched; it already said the thing.

Implementation notes: standard library only. The entry text
is written exactly, byte for byte, to entry.txt inside the
directory named by MAKEFUN_OUTPUT_DIR, falling back to
/output when that variable is not set. Nothing else is
printed to the file; no trailing decoration, no extra lines
beyond the single terminating newline.
"""

import os

ENTRY = (
    "Daft Punk — 'Something About Us': I replay the vocoder sigh "
    "at 1 a.m. because it's the only robot that has ever sounded "
    "homesick."
)


def main():
    # Resolve the output directory the grader expects.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Write the one-liner exactly as specified.
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
