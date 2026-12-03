#!/usr/bin/env python3
"""Aggregate Hermes agent.log API-call usage per model (log-based figures).

Usage:
  hermes_usage.py --profile verify [--session local-xxxx] [--date 2026-11-30]
  hermes_usage.py --log /path/to/agent.log [--session ...] [--date ...]

Parses lines like:
  2026-11-30 18:29:02 INFO [local-...] agent.conversation_loop:
  API call #1: model=gpt-oss-120b provider=custom in=11077 out=25 total=11102

Notes:
- Failed calls carry no usage figures in the log and are NOT counted.
- Figures are consumption only; they are never converted into an
  estimated free-tier remainder.
"""
import argparse
import re
import sys
from pathlib import Path

LINE = re.compile(
    r"API call #\d+: model=(?P<model>\S+) provider=(?P<provider>\S+) "
    r"in=(?P<tin>[\d,]+) out=(?P<tout>[\d,]+)"
)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--profile", default=None, help="Hermes profile name")
    ap.add_argument("--session", default=None,
                    help="session id substring, e.g. local-6013e46a")
    ap.add_argument("--date", default=None, help="YYYY-MM-DD line-prefix filter")
    ap.add_argument("--log", default=None, help="explicit agent.log path")
    a = ap.parse_args()

    if a.log:
        path = Path(a.log)
    elif a.profile:
        path = Path.home() / ".hermes" / "profiles" / a.profile / "logs" / "agent.log"
    else:
        ap.error("--profile or --log is required")

    if not path.exists():
        print(f"log not found: {path}", file=sys.stderr)
        return 1

    agg: dict[tuple[str, str], list[int]] = {}
    for line in path.open(encoding="utf-8", errors="replace"):
        if a.date and not line.startswith(a.date):
            continue
        if a.session and a.session not in line:
            continue
        m = LINE.search(line)
        if not m:
            continue
        key = (m["model"], m["provider"])
        c = agg.setdefault(key, [0, 0, 0])
        c[0] += 1
        c[1] += int(m["tin"].replace(",", ""))
        c[2] += int(m["tout"].replace(",", ""))

    if not agg:
        print("no matching API-call records "
              "(log-based; failed calls are not counted)")
        return 0

    print(f"{'model':<42s} {'provider':<12s} {'calls':>6s} "
          f"{'in':>10s} {'out':>8s} {'total':>10s}")
    tot = [0, 0, 0]
    for (model, provider), (calls, tin, tout) in sorted(agg.items()):
        print(f"{model:<42s} {provider:<12s} {calls:>6d} "
              f"{tin:>10d} {tout:>8d} {tin + tout:>10d}")
        tot[0] += calls
        tot[1] += tin
        tot[2] += tout
    print(f"{'TOTAL':<42s} {'':<12s} {tot[0]:>6d} "
          f"{tot[1]:>10d} {tot[2]:>8d} {tot[1] + tot[2]:>10d}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
