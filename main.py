"""Phone Dies at 1%: One-Line Joke Contest entry.

Entry: 'Mum, I kept all 47 voicemails,' I typed at 1%, deleted it, and sent 'charger??' Then it died. So did my nerve.
"""

import os
from pathlib import Path

ENTRY = "'Mum, I kept all 47 voicemails,' I typed at 1%, deleted it, and sent 'charger??' Then it died. So did my nerve."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    Path("/output/entry.txt").write_text(ENTRY, encoding="ascii")
    print(ENTRY)
    print(f"chars: {len(ENTRY)}")


if __name__ == "__main__":
    main()
