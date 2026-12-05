#!/usr/bin/env python3
"""Write a short poem to /output/entry.txt."""

# The text stays fixed so every run leaves exactly the same page behind.
from pathlib import Path

POEM = """The Porch Light Is On

I keep typing to you
in the small hours of ordinary things:
The tomatoes came in all at once.
More than I can eat.
I still set out two plates,
then put one back, still clean.

Delete.

I'm not angry anymore,
a lie with good posture,
standing straight so nobody
has to help it sit down.

Delete.

Rain found the loose tile again.
It drips into the blue bowl
you kept by the door for buttons.

Delete.

Your name still lights the screen
before I touch it,
as if the phone remembers
a shorter way home.

Then, last:
If this is still you,
the porch light is on.

My thumb hovers,
its shadow crossing the send key,
a moth that learned what lamps cost,
and does not land.

I lock the screen.
Outside, the real bulb burns
faithfully, all night,
for no one.
"""


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(POEM, encoding="utf-8")


if __name__ == "__main__":
    main()
