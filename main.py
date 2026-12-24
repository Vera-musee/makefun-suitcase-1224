"""One Line From Your Suitcase After the Trip.

Writes the entry line to $OUTPUT_DIR/entry.txt (default /output).
Pure standard library; the length guard keeps the line within the bounty limit.
"""
import os
from pathlib import Path


class SuitcaseLine:
    """Contrast the passenger's seat with the suitcase's shift."""

    LIMIT = 160

    def __init__(self):
        self.passenger = "You sat in 14A."
        self.suitcase = (
            "I spent six hours under a stroller, wearing your dirty socks, "
            "and now I'm unpacking myself by the door."
        )

    def render(self):
        line = f"{self.passenger} {self.suitcase}"
        assert len(line) <= self.LIMIT, len(line)
        return line


def output_path():
    return Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"


def main():
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(SuitcaseLine().render() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
