"""Entry: the funniest one-line excuse for a late reply.

No dead phone, no lost signal: the reply was composed and emotionally
sent at 9, the thumbs simply never received the memo. One line, at
most 160 characters, written to /output/entry.txt for the judge.
"""

from pathlib import Path

ENTRY = (
    "Sorry — I typed the reply in my head at 9, felt the relief of "
    "sending it, and only just noticed my thumbs never got the memo."
)
MAX_CHARS = 160


def write_entry(text: str) -> Path:
    """Write the excuse to /output/entry.txt, else ./output/entry.txt."""
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    except OSError:
        target = Path("output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    return target


def validate(text: str) -> None:
    """Gate mirror: non-empty, single line, within the 160-char cap.

    Also enforce the brief's bans locally: no links, no handles, and
    none of the worn-out dead-phone / lost-signal alibis the judge is
    told to punish.
    """
    if not text.strip():
        raise ValueError("entry is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    lowered = text.lower()
    for banned in ("http", "@", "phone died", "no signal", "battery"):
        if banned in lowered:
            raise ValueError(f"entry contains banned element: {banned}")


def main() -> None:
    validate(ENTRY)
    written = write_entry(ENTRY)
    print(f"wrote {len(ENTRY)}/{MAX_CHARS} chars to {written}")
    print(ENTRY)


if __name__ == "__main__":
    main()
