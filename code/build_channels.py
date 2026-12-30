#!/usr/bin/env python3
"""Lambda23 Calendar：四主题事件数据 -> dist/ 下 4 条 .ics + 落地页。
数据来源：data/events.json（宏观重磅/全球央行）、data/china-data-events.json、data/us-data-events.json。
发布时把 dist/ 推到 GitHub Pages，订阅链接形如 https://<user>.github.io/calendar/<channel>.ics
"""
import json, html
from datetime import datetime, date, timedelta, timezone
from zoneinfo import ZoneInfo
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA, DIST = ROOT / "data", ROOT / "dist"
DIST.mkdir(exist_ok=True)
CST = ZoneInfo("Asia/Shanghai")
BASE = "https://lambda23kimi.github.io/calendar"
from page_template import PAGE_TEMPLATE

def esc(s):
    return s.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")

def fold(line):
    out, cur = [], ""
    for ch in line:
        if len((cur + ch).encode()) > 73:
            out.append(cur); cur = " " + ch
        else:
            cur += ch
    out.append(cur)
    return "\r\n".join(out)

def make_ics(events, cal_name):
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//lambda23//calendar//CN",
             f"X-WR-CALNAME:{esc(cal_name)}", "X-WR-TIMEZONE:Asia/Shanghai",
             "REFRESH-INTERVAL;VALUE=DURATION:P1D", "X-PUBLISHED-TTL:P1D"]
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    for e in events:
        lines += ["BEGIN:VEVENT", f"UID:{e['id']}@calendar.lambda23",
                  f"DTSTAMP:{stamp}", "SEQUENCE:0"]
        if e.get("dt"):
            start = datetime.fromisoformat(e["dt"]).astimezone(timezone.utc)
            lines.append("DTSTART:" + start.strftime("%Y%m%dT%H%M%SZ"))
            lines.append("DTEND:" + (start + timedelta(hours=1)).strftime("%Y%m%dT%H%M%SZ"))
        else:
            d = date.fromisoformat(e["date"])
            end = date.fromisoformat(e["end"]) if e.get("end") else d
            lines.append(f"DTSTART;VALUE=DATE:{d:%Y%m%d}")
            lines.append(f"DTEND;VALUE=DATE:{end + timedelta(days=1):%Y%m%d}")
        tag = "【预计】" if e["status"] == "expected" else ""
        lines.append("SUMMARY:" + esc(tag + e["title"]))
        desc = e["note"] + (("\n\n【事前框架 · 事后解读】\n" + e["brief"]) if e.get("brief") else "") \
               + ("\n来源：" + e["src"] if e.get("src") else "")
        lines.append("DESCRIPTION:" + esc(desc))
        if e.get("src"):
            lines.append("URL:" + e["src"])
        if e["status"] == "confirmed" and e.get("dt"):
            for trig in ("-P1D", "-PT1H"):
                lines += ["BEGIN:VALARM", "ACTION:DISPLAY",
                          "DESCRIPTION:" + esc(e["title"]), f"TRIGGER:{trig}", "END:VALARM"]
        lines.append("END:VEVENT")
    lines.append("END:VCALENDAR")
    return "\r\n".join(fold(l) for l in lines) + "\r\n"

def norm(raw, tz_name, time_key):
    out = []
    for e in raw:
        e = dict(e)
        if e.get(time_key):
            h, m = map(int, e[time_key].split(":"))
            d = date.fromisoformat(e["date"])
            e["dt"] = datetime(d.year, d.month, d.day, h, m, tzinfo=ZoneInfo(tz_name)).isoformat()
        e.setdefault("end", None); e.setdefault("brief", None)
        out.append(e)
    return sorted(out, key=lambda x: (x["date"], x.get("dt") or ""))

events = json.loads((DATA / "events.json").read_text(encoding="utf-8"))
channels = [
    ("major", "宏观重磅", "美联储议息、中国政策窗口、达沃斯与 IMF 等全年重磅，只挑大事。",
     [e for e in events if e["major"]]),
    ("central-banks", "全球央行", "美联储、欧央行、英国央行、日本央行全年议息决议，含点阵图与报告场次。",
     [e for e in events if e["cat"] == "central-bank"]),
    ("china-data", "中国数据", "CPI、PMI、GDP、LPR、进出口、M2/社融，按统计局与央行官方日程。",
     norm(json.loads((DATA / "china-data-events.json").read_text(encoding="utf-8")), "Asia/Shanghai", "time_cst")),
    ("us-data", "美国数据", "非农、CPI、PCE、GDP、零售、ISM PMI，按 BLS 与 BEA 官方日程。",
     norm(json.loads((DATA / "us-data-events.json").read_text(encoding="utf-8")), "America/New_York", "time_et")),
]

import json as _json
payload = []
for slug, name, desc, evs in channels:
    (DIST / f"{slug}.ics").write_text(make_ics(evs, f"Lambda23 Calendar · {name}"),
                                      encoding="utf-8", newline="")
    conf = sum(1 for e in evs if e["status"] == "confirmed")
    print(slug, len(evs), "confirmed", conf)
    payload.append({"slug": slug, "name": name, "desc": desc, "events": [
        {"title": e["title"], "date": e["date"], "end": e.get("end"),
         "dt": e.get("dt"), "status": e["status"], "note": e["note"],
         "src": e.get("src"), "brief": e.get("brief")} for e in evs]})
DATA_JSON = _json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
import base64
_av = "data:image/png;base64," + base64.b64encode((ROOT/"assets"/"avatar.png").read_bytes()).decode()
page = PAGE_TEMPLATE.replace("__DATA__", DATA_JSON).replace("__BASE__", BASE).replace("__AVATAR__", _av)
assert "__DATA__" not in page and "<body" in page and "renderChannels" in page, "展示页模板损坏，停止构建"
(DIST / "index.html").write_text(page, encoding="utf-8")
import shutil; shutil.copy(ROOT/"assets"/"avatar.png", DIST/"avatar.png")
print("dist done")
