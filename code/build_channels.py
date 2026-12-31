#!/usr/bin/env python3
"""Lambda23 Calendar：四主题事件数据 -> dist/ 下 4 条 .ics + 落地页。
数据来源：data/events.json（宏观重磅/全球央行）、data/china-data-events.json、data/us-data-events.json。
发布时把 dist/ 推到 GitHub Pages，订阅链接形如 https://<user>.github.io/calendar/<channel>.ics
"""
import json, base64, shutil
from datetime import datetime, date, timedelta, timezone
from zoneinfo import ZoneInfo
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA, DIST = ROOT / "data", ROOT / "dist"
DIST.mkdir(exist_ok=True)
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

COLORS = ["#1d4ed8","#9333ea","#dc2626","#059669","#ea580c","#0891b2","#db2777","#65a30d","#7c3aed","#b45309","#0f766e","#be123c","#4d7c0f","#1e40af"]
LANG_SUFFIX = {"zh": "", "tw": ".zh-TW", "en": ".en", "ja": ".ja", "es": ".es"}
ICS_STR = {
 "zh": {"tag": "【预计】", "free": "免费订阅日历", "brief": "【事前框架 · 事后解读】", "src": "来源："},
 "tw": {"tag": "【預計】", "free": "免費訂閱日曆", "brief": "【事前框架 · 事後解讀】", "src": "來源："},
 "en": {"tag": "[Expected] ", "free": "Free subscription calendar", "brief": "[Before: framework · After: interpretation]", "src": "Source: "},
 "ja": {"tag": "【予定】", "free": "無料購読カレンダー", "brief": "【事前フレームワーク · 事後解説】", "src": "出典："},
 "es": {"tag": "[Previsto] ", "free": "Calendario de suscripción gratuito", "brief": "[Antes: marco · Después: interpretación]", "src": "Fuente: "},
}
def _f(e, key, lang):
    return e["title"] if lang == "zh" and key == "title" else e.get(f"{key}_{lang}") or e.get(key)
def make_ics(events, cal_name, slug="", color="#1d4ed8", lang="zh"):
    S = ICS_STR[lang]
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//lambda23//calendar//CN",
             "CALSCALE:GREGORIAN", "METHOD:PUBLISH",
             f"NAME:{esc(cal_name)}", f"X-WR-CALNAME:{esc(cal_name)}",
             f"DESCRIPTION:{esc(cal_name)} {S['free']}",
             f"X-WR-CALDESC:{esc(cal_name)} {S['free']} · lambda23kimi.github.io/calendar",
             f"COLOR:{color}", f"SOURCE:{BASE}/{slug}{LANG_SUFFIX[lang]}.ics",
             "REFRESH-INTERVAL;VALUE=DURATION:P1D", "X-PUBLISHED-TTL:P1D"]
    for e in events:
        stamp = "20261231T030000Z"  # 每次数据变更递增 SEQUENCE 并更新 DTSTAMP，订阅端才会刷新
        lines += ["BEGIN:VEVENT", f"UID:{e['id']}@calendar.lambda23",
                  f"DTSTAMP:{stamp}", "SEQUENCE:1"]
        if e.get("dt"):
            start = datetime.fromisoformat(e["dt"]).astimezone(timezone.utc)
            lines.append("DTSTART:" + start.strftime("%Y%m%dT%H%M%SZ"))
            lines.append("DTEND:" + (start + timedelta(hours=1)).strftime("%Y%m%dT%H%M%SZ"))
        else:
            d = date.fromisoformat(e["date"])
            end = date.fromisoformat(e["end"]) if e.get("end") else d
            if (end - d).days > 31:
                end = d  # 长窗口预计事件只占起始日，避免订阅端整段刷屏
            lines.append(f"DTSTART;VALUE=DATE:{d:%Y%m%d}")
            lines.append(f"DTEND;VALUE=DATE:{end + timedelta(days=1):%Y%m%d}")
        tag = S["tag"] if e["status"] == "expected" else ""
        lines.append("SUMMARY:" + esc(tag + _f(e, "title", lang)))
        desc = _f(e, "note", lang) + (("\n\n" + S["brief"] + "\n" + _f(e, "brief", lang)) if e.get("brief") else "") \
               + ("\n" + S["src"] + e["src"] if e.get("src") else "")
        lines.append("DESCRIPTION:" + esc(desc))
        if e.get("src"):
            lines.append("URL:" + e["src"])
        if e["status"] == "confirmed" and e.get("dt"):
            for trig in ("-P1D", "-PT1H"):
                lines += ["BEGIN:VALARM", "ACTION:DISPLAY",
                          "DESCRIPTION:" + esc(_f(e, "title", lang)), f"TRIGGER:{trig}", "END:VALARM"]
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

def load_channel(c):
    raw = json.loads((ROOT / c["file"]).read_text(encoding="utf-8"))
    if "filter" in c:
        raw = [e for e in raw if all(e.get(k) == v for k, v in c["filter"].items())]
    if "tz" in c:
        raw = norm(raw, c["tz"], c["time_key"])
    for e in raw:
        e.setdefault("end", None); e.setdefault("brief", None); e.setdefault("src", None)
    return sorted(raw, key=lambda x: (x["date"], x.get("dt") or ""))

_registry = json.loads((ROOT / "channels.json").read_text(encoding="utf-8"))["channels"]
channels = [(c["slug"], c["name"], c["desc"], load_channel(c), c.get("cat",""), c) for c in _registry]

payload = []
for idx, (slug, name, desc, evs, cat, _c) in enumerate(channels):
    for lang in LANG_SUFFIX:
        lname = name if lang == "zh" else _c.get(f"name_{lang}", name)
        (DIST / f"{slug}{LANG_SUFFIX[lang]}.ics").write_text(
            make_ics(evs, f"Lambda23 Calendar · {lname}", slug, COLORS[idx % len(COLORS)], lang),
            encoding="utf-8", newline="")
    conf = sum(1 for e in evs if e["status"] == "confirmed")
    print(slug, len(evs), "confirmed", conf)
    payload.append({"slug": slug, "name": name, "desc": desc, "cat": cat,
        "name_en": _c.get("name_en", name), "name_ja": _c.get("name_ja", name),
        "desc_en": _c.get("desc_en", desc), "desc_ja": _c.get("desc_ja", desc),
        "name_tw": _c.get("name_tw", name), "desc_tw": _c.get("desc_tw", desc),
        "name_es": _c.get("name_es", name), "desc_es": _c.get("desc_es", desc),
        "group": _c.get("group"), "events": [
        {"title": e["title"], "title_en": e.get("title_en"), "title_ja": e.get("title_ja"),
         "title_tw": e.get("title_tw"), "title_es": e.get("title_es"),
         "date": e["date"], "end": e.get("end"),
         "dt": e.get("dt"), "status": e["status"], "note": e["note"],
         "note_en": e.get("note_en"), "note_ja": e.get("note_ja"),
         "note_tw": e.get("note_tw"), "note_es": e.get("note_es"),
         "src": e.get("src"), "brief": e.get("brief"),
         "brief_en": e.get("brief_en"), "brief_ja": e.get("brief_ja"),
         "brief_tw": e.get("brief_tw"), "brief_es": e.get("brief_es")} for e in evs]})
_by_slug = {c[0]: c for c in channels}
def _merge(slugs):
    seen, out = set(), []
    for sl in slugs:
        for e in _by_slug[sl][3]:
            if e["id"] in seen: continue
            seen.add(e["id"]); out.append(e)
    return sorted(out, key=lambda x: (x["date"], x.get("dt") or ""))
COLL_NAMES = {"nba-all": {"zh": "NBA 全集", "tw": "NBA 全集", "en": "NBA All", "ja": "NBA 全試合", "es": "NBA Todo"},
              "all": {"zh": "全部主题", "tw": "全部主題", "en": "All Topics", "ja": "全テーマ", "es": "Todos los temas"}}
for _slug, _evs, _color in [("nba-all", _merge(["nba-lakers","nba-warriors","nba-bulls","nba-celtics","nba-knicks","nba-league"]), "#ea580c"),
                            ("all", _merge([c[0] for c in channels]), "#14181f")]:
    for lang in LANG_SUFFIX:
        (DIST / f"{_slug}{LANG_SUFFIX[lang]}.ics").write_text(
            make_ics(_evs, f"Lambda23 Calendar · {COLL_NAMES[_slug][lang]}", _slug, _color, lang),
            encoding="utf-8", newline="")
print("collections done")
DATA_JSON = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
_av = "data:image/png;base64," + base64.b64encode((ROOT/"assets"/"avatar.png").read_bytes()).decode()
page = PAGE_TEMPLATE.replace("__DATA__", DATA_JSON).replace("__BASE__", BASE).replace("__AVATAR__", _av)
assert "__DATA__" not in page and "<body" in page and "renderChannels" in page, "展示页模板损坏，停止构建"
(DIST / "index.html").write_text(page, encoding="utf-8")
shutil.copy(ROOT/"assets"/"avatar.png", DIST/"avatar.png")
print("dist done")
