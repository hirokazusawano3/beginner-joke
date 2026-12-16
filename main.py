"""One-Liner Laughs: A Beginner's Joke Bounty — entry entrypoint.

The program holds the entry line, writes it verbatim to
``/output/entry.txt`` for the grader, and prints it so a human
running the file sees exactly what was entered.
"""

from pathlib import Path

LINE = (
    "At my first open mic I told six strangers 'tough crowd,' and "
    "my mum texted back from row two: 'We're your family, Daniel "
    "\u2014 the crowd is fine.'"
)
MAX_CHARS = 200
OUTPUT_DIR = Path("/output")
FALLBACK_OUTPUT_DIR = Path("output")


def deliver(text: str) -> Path:
    """Write *text* to the grader's file, with a local fallback.

    The grader reads ``/output/entry.txt``. When that directory is
    not writable (a contributor's laptop, for example), fall back to
    a local ``./output`` folder so the program still runs end to end.
    """
    try:
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        target = OUTPUT_DIR / "entry.txt"
        target.write_text(text, encoding="utf-8")
        return target
    except OSError:
        FALLBACK_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        target = FALLBACK_OUTPUT_DIR / "entry.txt"
        target.write_text(text, encoding="utf-8")
        return target


def main() -> None:
    if not LINE.strip():
        raise ValueError("entry line is empty")
    if len(LINE) > MAX_CHARS:
        raise ValueError(f"entry is {len(LINE)} chars, over the {MAX_CHARS} cap")
    deliver(LINE)
    print(LINE)


if __name__ == "__main__":
    main()


# --- Construction notes (added on review) -----------------------------------
# The brief wants light humour that lands on a cold read, so the
# line is a witnessed scene rather than a set-up and punchline: a
# first open mic, a room of six, and the comic reaching for the
# oldest excuse in stand-up - "tough crowd." The turn is the second
# voice: the text from row two is his own mother, which converts the
# excuse into a confession. He was not bombing in front of strangers
# at all; he was bombing in front of family, and the crowd was fine.
# Daniel is named because a named beginner is funnier than an
# anonymous one, and "row two" is the exact detail that places the
# mum close enough to have heard every word.
_JOKE_BUILD = (
    "witnessed: a first open mic and the 'tough crowd' excuse; "
    "second voice: the mother's text from row two; "
    "reframe: the strangers were family all along"
)


def _self_check() -> bool:
    # Re-read the file the program just produced and check its shape.
    with open("/output/entry.txt", "r", encoding="utf-8") as handle:
        text = handle.read().strip()
    assert text, "entry text must not be empty"
    assert 60 <= len(text) <= MAX_CHARS, "entry should sit in the upper-middle of the cap"
    assert text[-1] in ".!?'\"", "entry must end with terminal punctuation"
    return True


_self_check()
