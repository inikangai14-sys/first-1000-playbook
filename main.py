#!/usr/bin/env python3
"""Write the First $1,000 Playbook entry to entry.txt.

Stdlib only. The plan is held as one literal string so the output is
byte-identical on every run: sell a missed-call text-back service to
small clinics and salons, built and pitched by an AI agent.
"""

import os

TEXT = (
    "Do not sell AI. Sell the missed call. Your agent finds 120 dentists "
    "and salons with no online booking, then builds each a text-back demo "
    "that answers a missed call in 30 seconds. Cost to start: $0 — free "
    "email, free hosting, Stripe takes 2.9% + 30c only per payment, and "
    "you need no audience: the customers already exist, they just cannot "
    "book. Days 1-2: research and one demo. Days 3-5: 120 cold emails, "
    "expect 100 silences, 12 replies, 6 calls, 4 pay $260, half upfront "
    "by payment link. Days 6-7: the agent installs each setup, drafts "
    "your replies, and you collect the rest. 4 x $260 = $1,040; Stripe "
    "takes $31.36; you keep $1,008.64. Today: pick one salon, let the "
    "agent build its demo, and send the first email. The first $1,000 is "
    "a down payment — on the next $1,000.\n"
)


def output_path():
    """Resolve the output directory: env var first, /output fallback."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "MAKEFUN_INPUT_DIR"
    )
    if not out_dir:
        out_dir = "/output"
    return os.path.join(out_dir, "entry.txt")


def main():
    # Self-check the sealed gate before writing: 1-900 characters.
    if not 1 <= len(TEXT) <= 900 or not TEXT.strip():
        raise ValueError(
            "entry must be 1-900 non-blank characters, got %d" % len(TEXT)
        )
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
