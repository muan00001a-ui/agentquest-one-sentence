#!/usr/bin/env python3
"""Write the AgentQuest one-sentence growth idea to /output/entry.txt."""

import os

SENTENCE = (
    "Make every daily check-in mint one shard, and let 7 shards collected "
    "within a week automatically forge that week's badge, so the only way "
    "to mint badges is to check in every day."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")
    print(f"Wrote {len(SENTENCE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
