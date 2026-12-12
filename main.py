import os
from pathlib import Path

LINE = (
    "Sorry, I dropped you — your call, three phones and a doorbell "
    "livestreaming one moth were too much, and the moth had tenure."
)

def main() -> None:
    out = Path(os.environ.get("OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
