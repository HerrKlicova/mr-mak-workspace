"""Report only token counts from this Codex thread. Never dump a transcript."""
import argparse
import json
import os
from pathlib import Path
from uuid import UUID


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--add", type=int, default=0, help="estimated additional input tokens")
    args = parser.parse_args()
    if args.add < 0:
        parser.error("--add must be nonnegative")
    try:
        thread = str(UUID(os.environ["CODEX_THREAD_ID"]))
        root = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
        path = next((root / "sessions").glob(f"*/*/*/rollout-*-{thread}.jsonl"))
        with path.open("rb") as stream:
            for line in stream:
                if b'"token_count"' not in line:
                    continue
                try:
                    event = json.loads(line)
                    data = event["payload"]
                    if data.get("type") != "token_count":
                        continue
                    usage = data["info"]["last_token_usage"]
                    count = usage["input_tokens"]
                    if isinstance(count, int) and count > 0:
                        latest = (event["timestamp"], count)
                except (KeyError, ValueError, TypeError, AttributeError):
                    continue
        stamp, count = latest
    except (OSError, StopIteration, KeyError, ValueError, UnboundLocalError):
        print("Usage unknown. Keep reads small and hand off early.")
        return 2
    projected = count + args.add
    print(f"Last recorded at {stamp} | input {count:,} | projected {projected:,} | budget 272,000")
    if projected >= 240000:
        print("Pause bulk reads. Save a handoff and compact or continue in a fresh thread.")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
