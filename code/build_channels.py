#!/usr/bin/env python3
"""Information Inject 外部轨道：四主题事件数据 -> dist/ 下 4 条 .ics + 落地页。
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

cards = ""
for slug, name, desc, evs in channels:
    (DIST / f"{slug}.ics").write_text(make_ics(evs, f"λ Calendar · {name}"),
                                      encoding="utf-8", newline="")
    conf = sum(1 for e in evs if e["status"] == "confirmed")
    nxt = next((e for e in evs if e["date"] >= "2027-01-01"), evs[0])
    cards += f"""
    <section class="card">
      <h2>{name}</h2><p class="desc">{desc}</p>
      <p class="meta">2027 全年 {len(evs)} 条 · 已定 {conf} · 预计 {len(evs)-conf} · 下一条 {nxt['date']} {html.escape(nxt['title'])}</p>
      <div class="row">
        <a class="btn" href="webcal://lambda23kimi.github.io/calendar/{slug}.ics">订阅到日历</a>
        <button class="ghost" onclick="navigator.clipboard.writeText('{BASE}/{slug}.ics');this.textContent='已复制'">复制订阅链接</button>
        <a class="ghost" href="{slug}.ics" download>下载 .ics</a>
      </div>
    </section>"""
    print(slug, len(evs), "confirmed", conf)

page = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>λ Calendar · 主题订阅日历</title>
<style>
 body{{margin:0;background:#faf6ef;color:#2b2118;font-family:-apple-system,"PingFang SC","Microsoft YaHei",sans-serif}}
 main{{max-width:760px;margin:0 auto;padding:48px 20px 64px}}
 .brand{{color:#e8762c;font-weight:700;letter-spacing:.08em}}
 h1{{font-size:34px;line-height:1.25;margin:10px 0 8px}}
 .sub{{color:#7a6a58;line-height:1.7;margin:0 0 32px}}
 .card{{background:#fff;border:1px solid #f0e2d0;border-radius:16px;padding:22px;margin:16px 0;box-shadow:0 2px 10px rgba(180,120,60,.06)}}
 .card h2{{margin:0 0 6px;font-size:21px}} .desc{{color:#5c4d3d;line-height:1.65;margin:0}}
 .meta{{color:#a08a6f;font-size:13px;margin:12px 0 16px}}
 .row{{display:flex;gap:10px;flex-wrap:wrap}}
 .btn{{background:#e8762c;color:#fff;text-decoration:none;padding:10px 18px;border-radius:999px;font-weight:600}}
 .ghost{{background:#fff;border:1px solid #e8d5bd;color:#8a5a2b;padding:10px 16px;border-radius:999px;text-decoration:none;cursor:pointer;font-size:14px}}
 footer{{color:#a08a6f;font-size:13px;line-height:1.8;margin-top:36px}}
</style></head><body><main>
<p class="brand">λ CALENDAR</p>
<h1>把你关心的事，提前约进日历</h1>
<p class="sub">帮你过滤海量的信息，把你感兴趣的给到你。每个主题一条订阅链接，订进你自己的日历 App，2027 全年大事提前有数。日期按官方日程核对，预计窗口明确标注，官宣后更新。</p>
{cards}
<footer>数据来源：各国央行、国家统计局、BLS、BEA 等官方日程，逐条附来源链接。<br>
Google 日历刷新订阅较慢（数小时至一天），Apple 日历可自设刷新频率。预计事件不带提醒，日期确定后自动升级。</footer>
</main></body></html>"""
(DIST / "index.html").write_text(page, encoding="utf-8")
print("dist done")
