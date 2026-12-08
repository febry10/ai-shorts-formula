"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Writes one compact, repeatable formula for AI Shorts of 60 seconds or
under to /output/entry.txt. The formula names the exact first-two-seconds
hook template (opening frame, first line, open loop), the caption system
(word-by-word, font, placement, highlight rule), the second-by-second
retention beat map with a named re-hook, and the tool chain with exact
settings — applied beat by beat to the example Short "I Let My AI Farm
a Testnet While I Slept" — and ends with how the three locks carry from
one Short to the next in a series.
"""

TEXT = (
    "0-2s: 06:00 alarm 'AI farmed overnight, then broke.' "
    "Loop: what broke "
    "CAPS: word-by-word ArialBlk white low-3rd HL $/times=proof. "
    "3-10 2:00/3:30/5:00; 11-18 rehook fail; "
    "19-25 balance now; 26-30 Q2moro, loop→alarm "
    "TOOLS: GPT+11Labs+CapCut 9:16/30fps "
    "NEXT: same locks, new fail"
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
