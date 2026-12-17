import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ENTRY = (
    "Mom's printing this thread for Grandma, who hasn't read it "
    "and already knows who's wrong."
)


def main() -> None:
    outputs = [Path("/output/entry.txt"), Path("entry.txt")]
    written = None
    for path in outputs:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(ENTRY, encoding="utf-8")
            written = path
            break
        except OSError:
            continue
    if written is None:
        raise OSError("could not write entry.txt to /output or ./entry.txt")
    print(ENTRY)


if __name__ == "__main__":
    main()
