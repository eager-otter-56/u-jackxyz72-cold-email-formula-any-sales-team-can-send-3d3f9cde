#!/usr/bin/env python3
"""Write the cold-email formula entry to entry.txt.

Stdlib only. The entry text is embedded below as a literal; nothing is
read from the network, secrets, or files outside this repository.
"""
import argparse
import os
import sys
from pathlib import Path

ENTRY = 'Subjects: “[FirstName], thought this might help you”, “A friendly tip for [Company]”, “Your next growth lever?”; Opener: “Hi [FirstName], congrats on the recent [Award/Milestone] at [Company]; I’m curious how you’re handling [Pain point] as you scale.”; CTA: “If you’re open, I’d share a 2‑page cheat sheet that shows exactly how [Product] lifts that bottleneck – just reply ‘yes’ and I’ll send it.”; Follow‑up: “Hey [FirstName], still happy to forward the cheat sheet if you’re interested – no strings attached.”'


def resolve_output(cli_output):
    """Return the entry.txt path from --output, env, or the default.

    Precedence: --output, then $MAKEFUN_OUTPUT_DIR, then /output.
    Blank/whitespace-only values are ignored. A value naming an
    existing directory is always treated as a directory (even if it
    ends in .txt); otherwise a .txt suffix (any case) means the
    value is the file itself, and anything else is a directory
    that will contain entry.txt.
    """
    raw = None
    for candidate in (cli_output, os.environ.get("MAKEFUN_OUTPUT_DIR")):
        if candidate and candidate.strip():
            raw = candidate.strip()
            break
    path = Path(raw or "/output").expanduser()
    if path.is_dir():
        return path / "entry.txt"
    if path.suffix.lower() == ".txt":
        return path
    return path / "entry.txt"


def self_check(entry):
    """Return an error string if the entry fails the gate, else None."""
    if not (1 <= len(entry) <= 1000):
        return f"entry length check failed: {len(entry)} chars (gate 1-1000)"
    if entry != entry.strip():
        return "entry has leading/trailing whitespace"
    for marker in ("Subjects:", "Opener:", "CTA:", "Follow"):
        if marker not in entry:
            return f"entry is missing required section: {marker}"
    return None


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the entry text.")
    parser.add_argument("--output", default=None,
                        help="Output directory (or entry.txt path).")
    parser.add_argument("--input", default=None,
                        help="Accepted for harness compatibility; unused.")
    args = parser.parse_args(argv)

    problem = self_check(ENTRY)
    if problem:
        print(problem, file=sys.stderr)
        return 1

    out = resolve_output(args.output)
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        if out.exists() and not out.is_file():
            print(f"output path is not a file: {out}", file=sys.stderr)
            return 1
        # Write via a sibling temp file, then replace, so a failed
        # write never leaves a truncated entry.txt behind. The
        # output directory itself is never removed.
        tmp = out.with_name(out.name + ".tmp")
        tmp.write_bytes(ENTRY.encode("utf-8"))
        os.replace(tmp, out)
        # Read back and verify byte-for-byte before reporting success.
        if out.read_bytes() != ENTRY.encode("utf-8"):
            print(f"read-back verification failed: {out}", file=sys.stderr)
            return 1
    except OSError as exc:
        print(f"failed to write {out}: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {out} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
