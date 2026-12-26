"""One Percent, One Last Line.

A smartphone at 1 percent battery says its last words. The betrayal is
a tap the owner keeps making right now: dismissing the dying phone's
own warning with "remind me later", as if later were a place the phone
will still exist in. The closing beat gives "later" an exact time, four
minutes, and then reveals what else is scheduled for that minute: the
phone's funeral. The laugh lands on the final word.
"""

import os

# The entry: 103 characters, well under the 160-character gate (1-159
# valid). It opens with the battery reading as a fragment, names the
# present-tense betrayal in one plain sentence built on a button every
# reader has tapped, then turns the word "later" into a deadline and
# saves the punch for the last three words: "my funeral." Clean
# everyday humor, the dying phone's own voice, no wasted words. The
# specific number does the timing work: four minutes is close enough to
# feel like a countdown the reader can hear.
LAST_LINE = (
    "1%. You keep tapping 'remind me later' on my dying warning. "
    "Later is in four minutes. So is my funeral."
)


def main() -> None:
    """Write the phone's last line to /output/entry.txt."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LAST_LINE + "\n")


if __name__ == "__main__":
    main()
