#!/usr/bin/env python3
"""BTC Tomorrow call, variant 2.

Thesis: short. While variant 1 rides the Anthropic/OpenAI rebound higher,
this call takes the other side of the flow: US spot Bitcoin ETFs keep
bleeding, and that institutional selling caps the bounce. The call is
written verbatim to /output/entry.txt, pure stdlib, no network.
"""

ENTRY = (
    "Tomorrow, 9 December, BTC slides toward $45,000 as spot ETF outflows "
    "keep draining the bid, with $535 million leaving the funds on Friday "
    "alone and nearly $900 million since Thursday. "
    "The call dies on a daily close above $48,702, the 24-hour high."
)


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 400):
        raise ValueError(f"entry must be 1-400 characters, got {len(text)}")
    text.encode("utf-8")  # gate requires valid UTF-8 text
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
