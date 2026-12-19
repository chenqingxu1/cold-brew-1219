"""Cold Brew Concentrate Formula — make.fun bounty entry.

Bounty: https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f
"""

import json
import os

TITLE = "Cold Brew Concentrate Formula"
BOUNTY = "https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f"
ENTRY = (
    "60g coarse coffee + 480g cold water in jar; stir, steep 12h room temp; "
    "strain through paper, never squeeze filter (bitterness); "
    "serve 1 part concentrate:2 parts water over ice."
)


def main() -> None:
    output_dir = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "."), "output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    dossier = {"title": TITLE, "bounty": BOUNTY, "entry": ENTRY}
    with open(os.path.join(output_dir, "dossier.json"), "w", encoding="utf-8") as f:
        json.dump(dossier, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
