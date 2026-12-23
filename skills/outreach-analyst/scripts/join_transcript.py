#!/usr/bin/env python3
"""Turn call transcript segments into a readable conversation.

Input: a JSON list, or {"data": [...]}, of segments with these keys:
  transcript, startTime (seconds), mediaChannel

Usage: python3 join_transcript.py call.json
"""
import json
import sys


def join(data):
    if isinstance(data, dict):
        data = data.get("data") or []
    rows = [r for r in data or [] if (r.get("transcript") or "").strip()]
    rows.sort(key=lambda r: r.get("startTime") or 0)
    channels = sorted({r.get("mediaChannel", 0) for r in rows}, key=str)
    names = {c: f"Speaker {i + 1}" for i, c in enumerate(channels)}
    turns = []
    for r in rows:
        who, text = names[r.get("mediaChannel", 0)], r["transcript"].strip()
        if turns and turns[-1][1] == who:
            turns[-1][2].append(text)
        else:
            turns.append([int(r.get("startTime") or 0), who, [text]])
    if not turns:
        return "NO_TRANSCRIPT"
    return "\n".join(f"[{t // 60:02d}:{t % 60:02d}] {w}: {' '.join(x)}" for t, w, x in turns)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as f:
        print(join(json.load(f)))
