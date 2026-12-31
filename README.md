# Lambda23 Calendar · Topic Subscription Calendars

**English** | [简体中文](README.zh.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Español](README.es.md)

**[Open the web version →](https://lambda23kimi.github.io/calendar/)**

![Lambda23 Calendar](assets/preview.png)



Put the things you care about on your calendar, ahead of time.

One subscription link per topic. Add it to your own calendar app (Apple Calendar / Google Calendar / Outlook and more) and upcoming events are always in view; date changes sync automatically. Every date is checked against official schedules, and expected windows are clearly marked and updated once officially announced.

**15 topics · 662 events · 5 languages · checked against official schedules**

Web version: https://lambda23kimi.github.io/calendar/ (Simplified & Traditional Chinese, English, Japanese, Spanish — follows your browser language)

## Subscription links (2027)

### Finance

| Topic | What's inside | Link |
|---|---|---|
| Macro Highlights | Fed decisions, China policy windows, Davos, IMF — only the big ones. | [Subscribe](webcal://lambda23kimi.github.io/calendar/major.en.ics) · `https://lambda23kimi.github.io/calendar/major.en.ics` |
| Central Banks | Fed, ECB, BoE, BoJ, Bank of Canada, RBA and RBNZ rate decisions for the year, incl. dot plot and report sessions. | [Subscribe](webcal://lambda23kimi.github.io/calendar/central-banks.en.ics) · `https://lambda23kimi.github.io/calendar/central-banks.en.ics` |
| China Data | CPI, PMI, GDP, LPR, trade, M2/TSF on official NBS & PBoC schedules. | [Subscribe](webcal://lambda23kimi.github.io/calendar/china-data.en.ics) · `https://lambda23kimi.github.io/calendar/china-data.en.ics` |
| US Data | Nonfarm payrolls, CPI, PCE, GDP, retail sales, ISM PMI (BLS & BEA). | [Subscribe](webcal://lambda23kimi.github.io/calendar/us-data.en.ics) · `https://lambda23kimi.github.io/calendar/us-data.en.ics` |
| Tech Earnings | Earnings dates for TSMC, NVIDIA, Apple, Microsoft and other tech giants, confirmed vs expected. | [Subscribe](webcal://lambda23kimi.github.io/calendar/tech-earnings.en.ics) · `https://lambda23kimi.github.io/calendar/tech-earnings.en.ics` |

### Sports

| Topic | What's inside | Link |
|---|---|---|
| NBA Lakers | Los Angeles Lakers remaining 2026-27 schedule, home/away and tip-off times. | [Subscribe](webcal://lambda23kimi.github.io/calendar/nba-lakers.en.ics) · `https://lambda23kimi.github.io/calendar/nba-lakers.en.ics` |
| NBA Warriors | Golden State Warriors remaining 2026-27 schedule. | [Subscribe](webcal://lambda23kimi.github.io/calendar/nba-warriors.en.ics) · `https://lambda23kimi.github.io/calendar/nba-warriors.en.ics` |
| NBA Bulls | Chicago Bulls remaining 2026-27 schedule. | [Subscribe](webcal://lambda23kimi.github.io/calendar/nba-bulls.en.ics) · `https://lambda23kimi.github.io/calendar/nba-bulls.en.ics` |
| NBA Celtics | Boston Celtics remaining 2026-27 schedule. | [Subscribe](webcal://lambda23kimi.github.io/calendar/nba-celtics.en.ics) · `https://lambda23kimi.github.io/calendar/nba-celtics.en.ics` |
| NBA Knicks | New York Knicks remaining 2026-27 schedule. | [Subscribe](webcal://lambda23kimi.github.io/calendar/nba-knicks.en.ics) · `https://lambda23kimi.github.io/calendar/nba-knicks.en.ics` |
| NBA Events | All-Star, trade deadline, play-in, playoffs, Finals and the draft. | [Subscribe](webcal://lambda23kimi.github.io/calendar/nba-league.en.ics) · `https://lambda23kimi.github.io/calendar/nba-league.en.ics` |
| F1 Schedule | All 24 Grands Prix of 2027, dates and start times (FIA). | [Subscribe](webcal://lambda23kimi.github.io/calendar/f1.en.ics) · `https://lambda23kimi.github.io/calendar/f1.en.ics` |
| Champions League | 2026/27 UEFA Champions League knockout rounds and final. | [Subscribe](webcal://lambda23kimi.github.io/calendar/ucl.en.ics) · `https://lambda23kimi.github.io/calendar/ucl.en.ics` |

### Entertainment

| Topic | What's inside | Link |
|---|---|---|
| Game Releases | 2027 major game release dates, confirmed vs expected clearly separated. | [Subscribe](webcal://lambda23kimi.github.io/calendar/games.en.ics) · `https://lambda23kimi.github.io/calendar/games.en.ics` |
| Esports | LoL, CS2, Valorant and Dota headline events. | [Subscribe](webcal://lambda23kimi.github.io/calendar/esports.en.ics) · `https://lambda23kimi.github.io/calendar/esports.en.ics` |

### Collections

| Topic | What's inside | Link |
|---|---|---|
| NBA All | Five teams + league events, deduplicated | [Subscribe](webcal://lambda23kimi.github.io/calendar/nba-all.en.ics) · `https://lambda23kimi.github.io/calendar/nba-all.en.ics` |
| All Topics | All 15 topics merged | [Subscribe](webcal://lambda23kimi.github.io/calendar/all.en.ics) · `https://lambda23kimi.github.io/calendar/all.en.ics` |

More topics are on the way. Want a topic? Open an Issue or start a Discussion.

## How to subscribe

**iPhone / iPad**: Open the web version in Safari, tap "Subscribe" on a topic, then "Subscribe in Apple Calendar". Or manually: Calendar app → calendar list → Add Calendar → Add Subscription Calendar → paste the link, choose iCloud for cross-device sync. If events don't show, check the calendar is ticked in the list.

**Mac**: Calendar app → File → New Calendar Subscription → paste the link → Subscribe; hourly auto-refresh recommended.

**Google Calendar**: On the web, "Other calendars" → + → From URL → paste the link. Note Google refreshes subscriptions slowly (hours to a day) and ignores built-in reminders.

**Outlook**: Add calendar → Subscribe from web → paste the link.

## About the data

- Sources: official schedules from central banks, China's NBS, BLS, BEA and others; confirmed events carry an official source link, expected ones get theirs once announced.
- Expected = official date not yet published; the window follows historical patterns, carries no reminder, and upgrades to confirmed automatically. Timed events include reminders 1 day and 1 hour ahead; all-day events have none.
- Times: timed events are stored in UTC converted from official release times, so your calendar app shows your local time; events without a fixed time are all-day.
- Updates: data changes are regenerated and sync to subscribers automatically — no need to re-subscribe.

## Repository layout

```
channels.json          Topic registry (build script reads it; register new topics here)
data/                  Event data (hand-maintained against official schedules)
code/                  Build scripts (data -> .ics + landing page, stdlib only)
dist/                  Build output (generated by Actions, deployed to GitHub Pages)
.github/workflows/     Auto build & deploy
.github/ISSUE_TEMPLATE/ Issue templates (new topic / data correction)
assets/                Avatar and static assets
```

Build locally: `python3 code/build_channels.py`

## License

Code is released under GPL-3.0. Event dates come from official public schedules; this project only organizes and converts them.
