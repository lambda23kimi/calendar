#!/usr/bin/env python3
"""列出 review_by 已过期的 expected 事件（官宣后未更新）。有过期项时退出码 1 并打印清单。"""
import json, glob, sys
from datetime import date
today = date.today().isoformat()
stale = []
for f in sorted(glob.glob("data/*.json")):
    for e in json.load(open(f, encoding="utf-8")):
        if e["status"] == "expected" and e.get("review_by", "9999") < today:
            stale.append(f"- [{f}] {e['title']}（{e['date']}，复核日 {e['review_by']}）")
if stale:
    print(f"{len(stale)} 条预计事件已过复核日，需要查官方源更新：\n" + "\n".join(stale))
    sys.exit(1)
print("无过期预计事件")
