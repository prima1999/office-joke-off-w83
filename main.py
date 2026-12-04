"""Emit one single-sentence office joke as the competition entry."""

import pathlib

JOKE_LINE = "Management replaced our suggestion box with a shredder and called it a faster feedback loop."


def emit_entry() -> None:
    destination = pathlib.Path("/output") / "entry.txt"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(f"{JOKE_LINE}\n", encoding="utf-8")


if __name__ == '__main__':
    emit_entry()
