#!/usr/bin/env python3
"""宏观大事日历原型：events 数据 -> 两条 .ics 订阅 + 落地页 index.html
正式版把这份脚本放进 GitHub 仓库，Actions 定时跑，Pages 托管 dist/。
"""
import json, hashlib
from datetime import datetime, date, timedelta, timezone
from zoneinfo import ZoneInfo
from pathlib import Path

OUT = Path(__file__).parent
CST = ZoneInfo("Asia/Shanghai")

# status: confirmed=日期已定（官方日程） / expected=预计窗口（按历年节奏推测，官宣后更新）
EVENTS = []

def cb(bank, name, d, tz, hm, note, src, major=False):
    dt = datetime(d.year, d.month, d.day, *hm, tzinfo=ZoneInfo(tz)) if hm else None
    EVENTS.append(dict(id=f"{bank}-{d.isoformat()}", title=name, date=d.isoformat(),
                       dt=dt.isoformat() if dt else None, end=None, cat="central-bank",
                       bank=bank, status="confirmed", note=note, src=src, major=major, brief=None))

FED_SRC = "https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm"
for d, sep in [(date(2027,1,27),0),(date(2027,3,17),1),(date(2027,4,28),0),(date(2027,6,9),1),
               (date(2027,7,28),0),(date(2027,9,15),1),(date(2027,11,17),1)]:
    cb("fed", "美联储议息决议" + ("＋点阵图" if sep else ""), d, "America/New_York", (14,0),
       "利率决议与声明发布，半小时后主席记者会。" + ("本次含经济预测与点阵图，市场对年内路径的定价主要看它。" if sep else "看声明措辞与记者会对通胀、就业的表述变化。"),
       FED_SRC, major=True)
cb("fed", "美联储策略会议（无利率决议）", date(2027,10,27), "America/New_York", None,
   "2027 年特设的货币政策策略讨论会（10/26-27），不投票、不发声明，具体时间官方未公布；看会后关于政策框架的表态。", FED_SRC)

ECB_SRC = "https://www.ecb.europa.eu/press/calendars/mgcgc/html/index.en.html"
for d in [date(2027,2,4),date(2027,3,18),date(2027,4,29),date(2027,6,10),
          date(2027,7,22),date(2027,9,9),date(2027,10,28),date(2027,12,16)]:
    cb("ecb", "欧央行议息决议", d, "Europe/Berlin", (14,15),
       "利率决议发布，半小时后行长记者会；影响欧元与欧债收益率。", ECB_SRC)

BOE_SRC = "https://www.bankofengland.co.uk/monetary-policy/upcoming-mpc-dates"
for d, mpr in [(date(2027,2,4),1),(date(2027,3,18),0),(date(2027,4,29),1),(date(2027,6,17),0),
               (date(2027,7,29),1),(date(2027,9,16),0),(date(2027,11,4),1),(date(2027,12,16),0)]:
    cb("boe", "英国央行议息决议" + ("＋货币政策报告" if mpr else ""), d, "Europe/London", (12,0),
       "利率决议与投票分布发布。" + ("本次含货币政策报告，给出增长与通胀预测。" if mpr else "看投票比例变化判断下一步方向。"),
       BOE_SRC)

BOJ_SRC = "https://www.boj.or.jp/en/mopo/mpmsche_minu/index.htm"
for d, outlook in [(date(2027,1,22),1),(date(2027,3,18),0),(date(2027,4,28),1),(date(2027,6,11),0),
                   (date(2027,7,22),1),(date(2027,9,22),0),(date(2027,10,29),1),(date(2027,12,17),0)]:
    cb("boj", "日本央行议息决议" + ("＋展望报告" if outlook else ""), d, "Asia/Tokyo", None,
       "决议无固定发布时间，通常在东京时间中午前後；影响日元与日债。" + ("本次含展望报告，更新增长与物价预测。" if outlook else ""),
       BOJ_SRC)

STATS_SRC = "http://www.stats.gov.cn/xw/tjxw/tzgg/202612/t20261227_1966161.html"
def cn(title, start, end, note, major=True, status="expected", src=None, hm=None):
    dt = datetime(start.year, start.month, start.day, *hm, tzinfo=CST) if hm else None
    EVENTS.append(dict(id="cn-" + hashlib.md5(title.encode()).hexdigest()[:8], title=title,
                       date=start.isoformat(), dt=dt.isoformat() if dt else None,
                       end=end.isoformat() if end else None,
                       cat="china", bank=None, status=status, note=note,
                       src=src, major=major, brief=None))

cn("中国 2026 年全年经济数据发布", date(2027,1,18), None, "全年及四季度 GDP 等数据公布，是给 2026 年经济定调的一次发布。统计局 2027 发布日程已定（初步计划，可能调整）。", status="confirmed", src=STATS_SRC, hm=(10,0))
cn("政治局会议（讨论政府工作报告）", date(2027,2,22), date(2027,2,28), "两会前定调全年目标与政策基调的会议。窗口为按历年节奏预计。")
cn("全国两会", date(2027,3,4), date(2027,3,12), "政府工作报告公布全年增长目标、赤字率与重点任务。开幕日为预计，待官宣。")
cn("央行货币政策委员会一季度例会", date(2027,3,22), date(2027,3,31), "看对货币政策取向与流动性的表述变化。窗口为预计。", major=False)
cn("中国一季度经济数据发布", date(2027,4,16), None, "一季度 GDP 等数据公布，验证年初政策效果。统计局 2027 发布日程已定（初步计划，可能调整）。", status="confirmed", src=STATS_SRC, hm=(10,0))
cn("四月政治局会议（研究经济形势）", date(2027,4,26), date(2027,4,30), "年中政策微调的第一个观察点，看是否加码稳增长。窗口为预计。")
cn("陆家嘴论坛", date(2027,6,16), date(2027,6,18), "金融监管层集中发声的场合，常有资本市场政策信号。日期为预计。", major=False)
cn("央行货币政策委员会二季度例会", date(2027,6,21), date(2027,7,5), "看下半年货币政策取向。窗口为预计。", major=False)
cn("中国上半年经济数据发布", date(2027,7,15), None, "上半年及二季度 GDP 等数据公布。统计局 2027 发布日程已定（初步计划，可能调整）。", status="confirmed", src=STATS_SRC, hm=(10,0))
cn("七月政治局会议（研究经济形势）", date(2027,7,26), date(2027,7,30), "下半年经济工作定调，全年最重要的政策窗口之一。窗口为预计。")
cn("杰克逊霍尔全球央行年会", date(2027,8,26), date(2027,8,28), "美联储主席等主要央行行长讲话，常释放政策转向信号。日期为预计。")
cn("央行货币政策委员会三季度例会", date(2027,9,20), date(2027,9,30), "看四季度货币政策取向。窗口为预计。", major=False)
cn("党的二十一大", date(2027,10,15), date(2027,11,15), "五年一次的党代会，定未来五年方向与人事。官方只定 2027 年下半年，月份未定，窗口为预计，官宣后更新。")
cn("中国三季度经济数据发布", date(2027,10,20), None, "三季度 GDP 等数据公布。统计局 2027 发布日程已定（初步计划，可能调整）。", status="confirmed", src=STATS_SRC, hm=(10,0))
cn("APEC 领导人会议周", date(2027,11,5), date(2027,11,11), "亚太经合组织领导人会议，中美高层互动的观察窗口。日期为预计。", major=False)
cn("G20 领导人峰会", date(2027,11,27), date(2027,11,28), "二十国集团领导人峰会，看全球政策协调表态。日期为预计。", major=False)
cn("十二月政治局会议（研究来年经济工作）", date(2027,12,6), date(2027,12,12), "中央经济工作会议前定调来年政策基调。窗口为预计。")
cn("中央经济工作会议", date(2027,12,8), date(2027,12,16), "定 2028 年经济工作总基调与重点任务。窗口为预计（2026 年为 12/9-10）。")
cn("央行货币政策委员会四季度例会", date(2027,12,17), date(2027,12,27), "看跨年流动性与来年货币政策取向。窗口为预计。", major=False)

cn("冬季达沃斯论坛", date(2027,1,18), date(2027,1,22), "全球政商领袖年度聚会，看对增长与地缘的共识变化。WEF 已官宣日期。", status="confirmed", src="https://www.weforum.org/stories/economic-growth/davos-2027-five-questions-shaping-annual-meeting")
cn("IMF 与世界银行春季会议", date(2027,4,12), date(2027,4,18), "华盛顿举行。IMF 发布《世界经济展望》，更新全球增长预测。日期已公布。", status="confirmed", src="https://www.worldbank.org/en/meetings/about")
cn("IMF 与世界银行年会", date(2027,10,4), date(2027,10,9), "华盛顿举行。IMF 发布秋季《世界经济展望》，各国财长与央行行长集中会面。日期已公布。", status="confirmed", src="https://www.worldbank.org/en/meetings/about")

cn("美以对伊朗战争爆发一周年", date(2027,2,28), None, "周年本身不是事件，是观察窗口：各方表态、停火与制裁安排、油价与赔率异动都集中在这前后。")

BRIEFS = {
"fed-2027-01-27": """这是什么：2027 年第一次议息，决议北京时间凌晨 3 点公布，半小时后主席记者会。
为什么重要：这是新一年政策路径的第一次定调。市场真正交易的不是这次动不动，而是声明和记者会里对通胀、就业的措辞有没有变——措辞变了，全年降息/加息次数的定价就跟着变。
看什么信号：①声明里对通胀的定性词；②记者会被问到政治压力时怎么答；③决议后 Polymarket 与利率期货的概率变化。
我们的预判：利率大概率维持不变，真正的变量是措辞；若声明对通胀的定性转松，就是偏鸽信号。预判留档，事后复盘对错。
情景：措辞偏鹰→美元和美债收益率上行，黄金与新兴市场承压；措辞偏鸽→反之；无变化→市场转向等 3 月点阵图。
事后解读（事件发生后更新）：实际结果是什么、与市场预期差在哪、影响往哪传导、下一步看什么——这一段才是解读的主体，事前只给观察框架。
（样例，数据截至 2026-12-30。）""",
"全国两会": """这是什么：政府工作报告公布全年增长目标、赤字率、专项债规模和重点任务。
为什么重要：这是中国全年政策的总开关。目标定多高，决定后面财政和货币要出多少力；赤字率和专项债数字，直接对应基建、地方债和相关行业的订单预期。
看什么信号：①增长目标是单值还是区间；②赤字率与专项债规模比上年多多少；③报告里新出现的提法和排在前面的任务。
我们的预判：目标大概率以区间形式给出、赤字率温和扩张，重心在结构而非强刺激；若出现单值高目标或赤字大幅扩张，就是超预期信号。预判留档，事后复盘对错。
情景：目标积极+赤字扩张→稳增长加码；目标务实+赤字平稳→重结构轻刺激；出现新提法→往往是未来一年的政策主线。
事后解读（报告发布后更新）：目标与数字实际定了多少、与预期差在哪、哪些提法是新的、后续政策怎么跟。
（样例，日期为预计。）""",
"美以对伊朗战争爆发一周年": """这是什么：周年日本身不会发生什么，它是一个观察窗口——各方习惯借周年做表态、亮立场，停火与制裁安排也常以周年为节点复盘或到期。
为什么重要：截至 2026 年底，Polymarket 伊朗停火赔率在 95% 上下，市场定价的是「停火维持」。周年窗口的价值在于验证这个定价：表态是降温还是升温，直接牵动油价、黄金和航运保险费率。
看什么信号：①各方周年表态的措辞强度；②停火/制裁安排有没有到期或续期消息；③油价与停火赔率在窗口前后的异动。
我们的预判：停火维持是大概率（与市场 95% 上下的定价一致），周年窗口以表态为主、实质动作概率低；若赔率或油价先异动，就是预判被挑战的信号。预判留档，事后复盘对错。
情景：表态克制→风险溢价继续消退；言辞升级但无行动→油价短暂冲高；出现实质动作→重新定价，黄金与原油首当其冲。
事后解读（窗口过后更新）：各方实际说了什么、做了什么，油价与赔率怎么反应的，停火定价被验证还是被推翻。
（样例，数据截至 2026-12-30。）""",
}
for e in EVENTS:
    if e["id"] in BRIEFS:
        e["brief"] = BRIEFS[e["id"]]
    elif e["title"] in BRIEFS:
        e["brief"] = BRIEFS[e["title"]]

EVENTS.sort(key=lambda e: (e["date"], e["dt"] or ""))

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
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//lambda23//macro-calendar//CN",
             f"X-WR-CALNAME:{esc(cal_name)}", "X-WR-TIMEZONE:Asia/Shanghai",
             "REFRESH-INTERVAL;VALUE=DURATION:P1D", "X-PUBLISHED-TTL:P1D"]
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    for e in events:
        lines += ["BEGIN:VEVENT", f"UID:{e['id']}@macro-calendar.lambda23", f"DTSTAMP:{stamp}"]
        if e["dt"]:
            start = datetime.fromisoformat(e["dt"]).astimezone(timezone.utc)
            lines.append("DTSTART:" + start.strftime("%Y%m%dT%H%M%SZ"))
            lines.append("DTEND:" + (start + timedelta(hours=1)).strftime("%Y%m%dT%H%M%SZ"))
        else:
            d = date.fromisoformat(e["date"])
            end = date.fromisoformat(e["end"]) if e["end"] else d
            lines.append(f"DTSTART;VALUE=DATE:{d:%Y%m%d}")
            lines.append(f"DTEND;VALUE=DATE:{end + timedelta(days=1):%Y%m%d}")
        tag = "【预计】" if e["status"] == "expected" else ""
        lines.append("SUMMARY:" + esc(tag + e["title"]))
        desc = e["note"] + (("\n\n【事前框架 · 事后解读】\n" + e["brief"]) if e.get("brief") else "") + ("\n来源：" + e["src"] if e["src"] else "")
        lines.append("DESCRIPTION:" + esc(desc))
        if e["src"]:
            lines.append("URL:" + e["src"])
        if e["status"] == "confirmed":
            lines += ["BEGIN:VALARM", "ACTION:DISPLAY", "DESCRIPTION:" + esc(e["title"]),
                      "TRIGGER:-P1D", "END:VALARM",
                      "BEGIN:VALARM", "ACTION:DISPLAY", "DESCRIPTION:" + esc(e["title"]),
                      "TRIGGER:-PT1H", "END:VALARM"]
        lines.append("END:VEVENT")
    lines.append("END:VCALENDAR")
    return "\r\n".join(fold(l) for l in lines) + "\r\n"

major = [e for e in EVENTS if e["major"]]
banks = [e for e in EVENTS if e["cat"] == "central-bank"]
(OUT / "major.ics").write_text(make_ics(major, "宏观大事 · 重磅版"), encoding="utf-8", newline="")
(OUT / "central-banks.ics").write_text(make_ics(banks, "宏观大事 · 全球央行版"), encoding="utf-8", newline="")
(OUT / "events.json").write_text(json.dumps(EVENTS, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"events={len(EVENTS)} major={len(major)} banks={len(banks)}")
for e in EVENTS[:6]:
    t = datetime.fromisoformat(e["dt"]).astimezone(CST).strftime("%m-%d %H:%M") if e["dt"] else e["date"]
    print(t, e["title"])
