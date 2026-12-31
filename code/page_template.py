PAGE_TEMPLATE = r"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Lambda23 Calendar · 主题订阅日历</title>
<meta name="description" content="Lambda23 Calendar: free subscription calendars for finance, sports and entertainment — NBA, F1, Champions League, central bank decisions and economic data. English / 繁體中文 / 简体中文 / 日本語 / Español.">
<link rel="icon" href="avatar.png"><link rel="canonical" href="https://lambda23kimi.github.io/calendar/">
<meta property="og:type" content="website"><meta property="og:title" content="Lambda23 Calendar · Topic Calendars">
<meta property="og:description" content="Free subscription calendars: central banks, macro data, NBA, F1, Champions League, game releases. Subscribe once, dates update automatically. 5 languages.">
<meta property="og:image" content="https://lambda23kimi.github.io/calendar/avatar.png"><meta property="og:url" content="https://lambda23kimi.github.io/calendar/">
<meta name="twitter:card" content="summary">
<style>
:root{--bg:#fff;--side:#f5f5f7;--panel:#fff;--ink:#1d1d1f;--mut:#6e6e73;--mut2:#86868b;--faint:#c7c7cc;--line:#f0f0f2;--acc:#0066cc;--red:#ff3b30;--track:#e8e8ed;--hover:#e8e8ed;--segon:#fff}
@media(prefers-color-scheme:dark){:root{--bg:#1c1c1e;--side:#2c2c2e;--panel:#2c2c2e;--ink:#f5f5f7;--mut:#aeaeb2;--mut2:#8e8e93;--faint:#48484a;--line:#38383a;--acc:#2997ff;--track:#3a3a3c;--hover:#3a3a3c;--segon:#636366}}
:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
@media(prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font-family:-apple-system,"SF Pro Text","PingFang SC",sans-serif;-webkit-font-smoothing:antialiased}
a{color:var(--acc);text-decoration:none}button{font:inherit;cursor:pointer;background:none;border:0;color:inherit}
.layout{display:flex;min-height:100vh;max-width:1440px;margin:0 auto}
aside{width:284px;flex:none;background:var(--side);padding:20px 12px;position:sticky;top:0;height:100vh;overflow:auto;display:flex;flex-direction:column;transition:margin-left .25s ease,opacity .2s ease}
.layout.side-off aside{margin-left:-264px;opacity:0;pointer-events:none}
.brandrow{display:flex;color:var(--ink);align-items:center;gap:9px;font-size:15px;font-weight:600;padding:2px 10px 16px}
.brandrow img{width:28px;height:28px;border-radius:50%}
#channels{flex:1}
.cathead{display:flex;align-items:center;padding:7px 10px;border-radius:7px;font-size:13.5px;font-weight:600;cursor:pointer;user-select:none}
.cathead:hover{background:var(--hover)}
.cathead .chev{color:var(--mut2);font-size:10px;margin-right:6px;transition:transform .15s;display:inline-block}
.cathead.closed .chev{transform:rotate(-90deg)}
.cathead button,.ch .acts button,.grp .acts button{margin-left:auto;font-size:12px;color:var(--acc);padding:2px 4px;white-space:nowrap;opacity:0;transition:opacity .12s}
.cathead:hover button,.ch:hover .acts button,.grp:hover .acts button,.cathead:focus-within button,.ch:focus-within .acts button,.grp:focus-within .acts button,.cathead button:focus-visible,.ch .acts button:focus-visible,.grp .acts button:focus-visible{opacity:1}
.cathead.all{cursor:default}
.ch{display:flex;align-items:center;gap:8px;padding:5px 10px 5px 26px;border-radius:7px}
.ch:hover{background:var(--hover)}
.ch .pick{display:flex;align-items:center;gap:9px;cursor:pointer;flex:1;min-width:0}
.ch input{appearance:none;width:16px;height:16px;margin:0;flex:none;border:1.5px solid var(--faint);border-radius:5px;background:var(--panel);cursor:pointer;transition:background-color .12s,border-color .12s}
.ch input:checked{background:var(--c);border-color:var(--c)}
.ch input:focus-visible{outline:2px solid var(--c);outline-offset:2px}
.ch b{font-size:13.5px;font-weight:400;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ch.off b{color:var(--mut2)}
.ch .acts{margin-left:auto;display:flex}
.grp{display:flex;align-items:center;padding:5px 10px 5px 26px;border-radius:7px}
.grp:hover{background:var(--hover)}
.grp .tog{display:flex;align-items:center;gap:6px;flex:1;text-align:left;padding:0}
.grp .tog b{font-size:13.5px;font-weight:400}
.grp .chev{color:var(--mut2);font-size:10px;transition:transform .15s;display:inline-block}
.grp.open .chev{transform:rotate(90deg)}
.grp .acts{margin-left:auto;display:flex}
.kids .ch{padding-left:44px}
.langrow{display:flex;background:var(--track);border-radius:8px;padding:2px;margin-top:18px}
.langrow button{flex:1;padding:4px 2px;border-radius:6px;color:var(--ink);font-size:12px;white-space:nowrap;text-align:center}
.langrow button.on{background:var(--segon);box-shadow:0 1px 3px rgba(0,0,0,.12);font-weight:600}
main{flex:1;padding:24px 32px 40px;min-width:0}
.bar{display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin-bottom:14px}
#sideBtn{color:var(--mut2);font-size:17px;padding:4px 6px}
#backdrop,#drawerClose{display:none}
body.drawer-lock{overflow:hidden}
.bar h2{font-size:30px;font-weight:700;letter-spacing:-.02em;margin:0}
.nav{display:flex;align-items:center;gap:2px}
.nav button{color:var(--acc);font-size:16px;padding:4px 8px}
.nav #todayBtn{color:var(--ink);font-size:14px}
.segs{margin-left:auto;display:flex;gap:10px;flex-wrap:wrap}
.views,.mode{display:inline-flex;background:var(--track);border-radius:9px;padding:2px}
.views button,.mode button{border-radius:7px;padding:5px 18px;font-size:13px;color:var(--ink)}
.views button.on,.mode button.on{background:var(--segon);box-shadow:0 1px 4px rgba(0,0,0,.14);font-weight:600}
.searchbox{position:relative;margin-bottom:14px;max-width:420px}
#search{width:100%;padding:9px 14px;border:0;border-radius:10px;background:var(--side);color:var(--ink);font:inherit;font-size:14px}
#sres{position:absolute;top:calc(100% + 6px);left:0;right:0;background:var(--panel);border:1px solid var(--line);border-radius:14px;box-shadow:0 16px 40px rgba(0,0,0,.16);z-index:90;overflow:hidden;display:none}
#sres button{display:block;width:100%;text-align:left;padding:10px 14px;font-size:13.5px;color:var(--ink)}
#sres button:hover{background:var(--hover)}#sres .sd{color:var(--mut2);font-size:12px;margin-right:8px}
.grid{display:grid;grid-template-columns:repeat(7,1fr)}
.dow{color:var(--mut2);font-size:11px;letter-spacing:.06em;padding:6px 10px}
.cell{min-height:108px;padding:8px 10px;border-bottom:1px solid var(--line);overflow:hidden}
.cell.dim .d{color:var(--faint)}
.cell .d{display:inline-flex;align-items:center;justify-content:center;width:27px;height:27px;font-size:16px;font-weight:300;color:var(--ink);border-radius:50%;margin-bottom:4px;font-variant-numeric:tabular-nums}
.cell.today .d{background:var(--red);color:#fff;font-weight:600}
.ev{display:block;width:100%;text-align:left;position:relative;color:var(--ink);padding:2px 0 2px 14px;margin:1px 0;font-size:12.5px;line-height:1.45;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;border-radius:5px}
.ev::before{content:"";position:absolute;left:2px;top:50%;transform:translateY(-50%);width:7px;height:7px;border-radius:50%;background:var(--fg)}
.ev:hover{background:var(--hover)}
.ev.exp{color:var(--mut2)}
.more{color:var(--acc);font-size:11px;padding:2px 0 2px 14px;display:block;text-align:left}
.week .cell{min-height:260px}.week .ev{white-space:normal}
.year{display:grid;grid-template-columns:repeat(auto-fill,minmax(252px,1fr));gap:22px}
.ym{background:var(--side);border-radius:16px;padding:20px;cursor:pointer;transition:background-color .15s}
.ym:hover{background:var(--hover)}
.ym h3{margin:0 0 13px;font-size:16px;font-weight:700}
.ym .mg{display:grid;grid-template-columns:repeat(7,1fr);gap:2px;text-align:center}
.ym .md{font-size:11.5px;color:var(--faint);padding:3px 0 2px;border-radius:6px;font-variant-numeric:tabular-nums}
.ym .md.has{color:var(--ink);font-weight:700}.ym .dots{display:flex;gap:2px;justify-content:center;height:5px;margin-top:1px}.ym .dots i{width:5px;height:5px;border-radius:50%}
.ym .cnt{color:var(--mut);font-size:12px;margin-top:13px}
.tl{max-width:820px}
.tl h3{font-size:22px;font-weight:700;letter-spacing:-.01em;margin:36px 0 4px}
.tl h3:first-child{margin-top:6px}
.tlday{display:flex;gap:26px;padding:18px 0;border-top:1px solid var(--line)}
.tlday .dn{font-size:34px;font-weight:300;width:56px;flex:none;font-variant-numeric:tabular-nums}
.tlday.today .dn{color:var(--red);font-weight:600}
.tlday .dw{color:var(--mut2);font-size:13px;padding-top:14px;width:76px;flex:none}
.tlday .its{flex:1;min-width:0;padding-top:4px}
.tlday .ev{font-size:15px;padding:6px 0 6px 18px;white-space:normal}
.tlday .ev::before{width:8px;height:8px;left:2px}
.legend{color:var(--mut2);font-size:11.5px;margin:22px 2px 0}
.empty{padding:60px 20px;text-align:center;color:var(--mut)}
.detail{background:var(--side);border-radius:18px;padding:26px 30px;margin-top:24px;display:none}
.detail.show{display:block;animation:up .25s ease;position:sticky;bottom:16px;z-index:50;box-shadow:0 12px 32px rgba(0,0,0,.14)}
.detail h3{margin:0 0 8px;font-size:20px;font-weight:700}
.detail .meta{color:var(--mut);font-size:13px;margin-bottom:12px}
.detail p{line-height:1.85;color:var(--mut);white-space:pre-wrap;margin:8px 0;font-size:14.5px}
.tag{display:inline-block;background:var(--track);color:var(--mut);border-radius:999px;padding:2px 11px;font-size:12px;font-weight:600;margin-left:8px}
.tag.exp{background:transparent;border:1px dashed var(--faint);color:var(--mut2)}
.submenu{position:fixed;z-index:100;max-height:calc(100vh - 16px);overflow:auto;background:var(--panel);border:1px solid var(--line);border-radius:14px;box-shadow:0 16px 40px rgba(0,0,0,.16);padding:6px;min-width:210px}
.submenu a,.submenu button{display:block;width:100%;text-align:left;padding:10px 14px;border:0;background:none;font-size:14px;color:var(--ink);border-radius:9px;cursor:pointer;text-decoration:none;box-sizing:border-box}
.submenu a:hover,.submenu button:hover{background:var(--hover)}
.qrbox{display:flex;flex-direction:column;align-items:center;gap:4px;padding:10px 0 4px;border-top:1px solid var(--line);margin-top:6px}.qrbox svg{width:128px;height:128px;background:#fff;border-radius:8px}.qrbox span{color:var(--mut2);font-size:11.5px}
#toast{position:fixed;left:50%;bottom:34px;transform:translate(-50%,16px);background:#14181f;color:#fff;padding:12px 22px;border-radius:999px;font-size:14px;opacity:0;pointer-events:none;transition:.25s;z-index:99;box-shadow:0 12px 32px rgba(0,0,0,.25);max-width:90vw;text-align:center}
#toast.show{opacity:1;transform:translate(-50%,0)}
@keyframes up{from{opacity:0;transform:translateY(6px)}to{opacity:1}}
@media(hover:none),(pointer:coarse){.cathead button,.ch .acts button,.grp .acts button{opacity:1}}
@media(max-width:860px){
.layout{flex-direction:column}
aside{position:fixed;left:0;top:0;bottom:0;width:min(320px,85vw);height:100dvh;z-index:120;transform:translateX(-105%);transition:transform .28s ease;box-shadow:0 0 40px rgba(0,0,0,.25);padding:16px 12px calc(12px + env(safe-area-inset-bottom));overflow:hidden}
.layout.chan-open aside{transform:none}
.layout.side-off aside{margin-left:0;opacity:1;pointer-events:auto}
.brandrow{padding-right:56px}
#channels{display:block;flex:1;min-height:0;overflow-y:auto;margin-top:8px;-webkit-overflow-scrolling:touch}
.langrow{display:flex;margin-top:12px;flex:none}
#backdrop{display:block;position:fixed;inset:0;background:rgba(0,0,0,.4);opacity:0;pointer-events:none;transition:opacity .28s ease;z-index:110}
.layout.chan-open #backdrop{opacity:1;pointer-events:auto}
#drawerClose{display:flex;position:absolute;top:10px;right:10px;width:44px;height:44px;align-items:center;justify-content:center;font-size:17px;color:var(--mut);border-radius:50%;background:var(--track);z-index:1}
main{padding:18px 12px 44px}
.bar{gap:10px}.bar h2{font-size:24px}
.segs{margin-left:0}
.views button,.mode button{padding:5px 13px}
.cell{min-height:76px;padding:5px 4px}
.cell .d{width:23px;height:23px;font-size:14px}
.ev{font-size:10px;padding:2px 0 2px 10px}.ev::before{width:5px;height:5px;left:1px}
.dow{padding:6px 4px}
.week .cell{min-height:200px}
.year{grid-template-columns:1fr 1fr;gap:12px}
.ym{padding:13px}
.detail{padding:18px}
.tlday{gap:14px}.tlday .dn{font-size:28px;width:44px}.tlday .dw{width:58px}
/* UI/UX Pro Max mobile pass: touch targets >=44, spacing >=8, safe-area, 16px input */
:root{--mut2:#6e6e73}
@media(prefers-color-scheme:dark){:root{--mut2:#a1a1a6}}
body{overflow-x:clip;-webkit-tap-highlight-color:transparent}
button,a,input,label,.cathead,.ym{touch-action:manipulation}
.layout{min-height:100dvh}
main{padding-bottom:calc(44px + env(safe-area-inset-bottom))}
aside{padding-top:calc(16px + env(safe-area-inset-top));padding-left:calc(12px + env(safe-area-inset-left))}
#drawerClose{top:calc(10px + env(safe-area-inset-top))}
.cathead{min-height:44px;padding-top:10px;padding-bottom:10px}
.ch,.grp{min-height:44px;padding-top:8px;padding-bottom:8px}
.ch .pick{min-height:44px;margin:-8px 0;padding:8px 0}
.grp .tog{min-height:44px;margin:-8px 0;padding:8px 0}
.cathead button,.ch .acts button,.grp .acts button{min-height:44px;min-width:44px;padding:10px 8px;margin-top:-10px;margin-bottom:-10px}
.langrow button{min-height:44px;padding:10px 2px}
#sideBtn{min-width:44px;min-height:44px;margin:-8px 0}
.nav{gap:8px}.nav button{min-width:44px;min-height:44px}
.views button,.mode button{min-height:44px;padding-top:10px;padding-bottom:10px}
#search{font-size:16px;min-height:48px}
#sres button{min-height:48px;padding-top:12px;padding-bottom:12px}
.submenu{max-height:calc(100dvh - 16px - env(safe-area-inset-bottom))}
.submenu a,.submenu button{min-height:48px;padding-top:13px;padding-bottom:13px}
.ev{font-size:11px;padding-top:5px;padding-bottom:5px;margin:2px 0}
.more{font-size:12px;min-height:32px;padding-top:7px;padding-bottom:7px;width:100%}
.tlday .ev{font-size:15px;min-height:44px;display:flex;align-items:center;padding-top:10px;padding-bottom:10px}
.detail.show{bottom:calc(16px + env(safe-area-inset-bottom))}
#toast{bottom:calc(34px + env(safe-area-inset-bottom))}
button:active,.cathead:active,.ch:active,.grp:active,.ym:active{background:var(--hover)}
.views button:active,.mode button:active,.langrow button:active{background:var(--segon)}
.ev:active{background:var(--hover)}
.cathead button,.ch .acts button,.grp .acts button{opacity:1}
}

/* polish pass: 8pt rhythm, Apple radii/shadows */
aside{padding:24px 16px 20px}
.brandrow{gap:10px;font-size:15px;font-weight:650;letter-spacing:-.01em;padding:2px 8px 20px}
.brandrow img{width:30px;height:30px}
.cathead{padding:8px;border-radius:8px;font-size:13px;font-weight:600;letter-spacing:.02em;margin-top:16px}
.cathead:first-child{margin-top:0}
.ch,.grp{padding:6px 8px 6px 28px;border-radius:8px}
.kids .ch{padding-left:48px}
.ch b,.grp .tog b{font-size:13.5px;letter-spacing:-.005em}
.ghrow{display:flex;align-items:center;gap:8px;margin-top:20px;padding:14px 8px 2px;border-top:1px solid var(--line)}
.ghrow .ghlink{display:flex;align-items:center;gap:8px;color:var(--mut);font-size:13px;font-weight:500;transition:color .15s}
.ghrow .ghlink:hover{color:var(--ink)}
.ghrow svg{width:18px;height:18px;fill:currentColor;flex:none}
.ghrow .star{margin-left:auto;display:inline-flex;align-items:center;gap:5px;color:var(--mut);font-size:12.5px;font-weight:600;border:1px solid var(--faint);border-radius:999px;padding:5px 12px;transition:color .15s,border-color .15s,background-color .15s}
.ghrow .star:hover{color:var(--ink);border-color:var(--mut2);background:var(--panel)}
.ghrow .star .st{color:#f5a623;font-size:13px;line-height:1}
.langrow{margin-top:12px;border-radius:10px}
.langrow button{border-radius:8px;padding:5px 2px}
.langrow button.on{box-shadow:0 1px 4px rgba(0,0,0,.10)}
main{padding:28px 40px 48px}
.bar{gap:16px;margin-bottom:16px}
.bar h2{letter-spacing:-.025em}
.views,.mode{border-radius:10px}
.views button,.mode button{border-radius:8px;padding:6px 18px}
.views button.on,.mode button.on{box-shadow:0 1px 4px rgba(0,0,0,.10)}
.searchbox{margin-bottom:20px}
#search{border-radius:12px;padding:10px 16px}
#sres{border-radius:12px;box-shadow:0 8px 28px rgba(0,0,0,.10)}
.dow{font-size:11px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;padding:8px 12px}
.cell{padding:10px 12px}
.cell .d{margin-bottom:6px}
.ev{padding:3px 6px 3px 16px;margin:2px -6px;border-radius:6px}
.ev::before{left:4px}
.more{padding:3px 0 3px 10px}
.detail{border-radius:16px;padding:28px 32px}
.detail.show{box-shadow:0 8px 28px rgba(0,0,0,.10)}
.submenu{border-radius:12px;box-shadow:0 8px 28px rgba(0,0,0,.12)}
.ym{border-radius:16px;padding:24px}
.legend{margin-top:24px}
@media(max-width:860px){
aside{padding-left:calc(16px + env(safe-area-inset-left));padding-right:16px}
.ghrow{flex:none;margin-top:12px;padding:12px 8px 0}
.ghrow .ghlink,.ghrow .star{min-height:44px}
.ghrow .star{padding:10px 16px}
.langrow{margin-top:10px}
main{padding:20px 16px calc(48px + env(safe-area-inset-bottom))}
.bar{margin-bottom:12px}
.searchbox{margin-bottom:16px}
.cell{padding:6px 5px}
.ev{margin:2px -2px;padding-left:12px}
.ev::before{left:2px}
.dow{padding:8px 5px}
}

/* sidebar hierarchy: category cards on gray, selected pill */
:root{--card:#fff;--selpill:#e8e8ed}
@media(prefers-color-scheme:dark){:root{--card:#2c2c2e;--selpill:#3a3a3c}aside{background:#1c1c1e}}
aside{padding:28px 16px 20px}
.brandrow{font-size:17px;font-weight:700;letter-spacing:-.02em;gap:11px;padding:2px 6px 24px}
.brandrow img{width:34px;height:34px;box-shadow:0 1px 4px rgba(0,0,0,.12)}
.catcard{background:var(--card);border-radius:14px;padding:8px;margin-bottom:12px;box-shadow:0 1px 3px rgba(0,0,0,.05),0 4px 14px rgba(0,0,0,.03)}
.catcard .cathead{margin:0;padding:6px 8px 8px;font-size:11.5px;font-weight:700;letter-spacing:.09em;text-transform:uppercase;color:var(--mut2)}
.catcard .cathead:hover{background:transparent}
.catcard .cathead .chev{margin-right:5px}
.catcard .ch,.catcard .grp{padding:6px 8px;border-radius:8px}
.catcard .kids .ch{padding-left:28px}
.ch:not(.off){background:var(--selpill)}
.ch:not(.off) b{font-weight:600}
.ch:hover{background:var(--selpill)}
.allcard .cathead{font-size:13.5px;letter-spacing:0;text-transform:none;color:var(--ink);padding:8px}
.ghrow{margin-top:8px;padding:14px 10px 4px;border-top:0}
.langrow{background:var(--card);border-radius:12px;padding:3px;box-shadow:0 1px 3px rgba(0,0,0,.05)}
.langrow button.on{background:var(--selpill);box-shadow:none}
@media(max-width:860px){.catcard{margin-bottom:12px}.brandrow{padding-bottom:20px}}
</style></head><body>
<div class="layout">
<div id="backdrop" aria-hidden="true"></div>
<aside id="sidebar">
<button id="drawerClose" aria-label="关闭">✕</button>
<a class="brandrow" href="https://github.com/lambda23kimi/calendar" title="GitHub 仓库"><img src="__AVATAR__" alt="Lambda23"><span>Lambda23 Calendar</span></a>
<div id="channels"></div>
<div class="ghrow"><a class="ghlink" href="https://github.com/lambda23kimi/calendar" target="_blank" rel="noopener"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27s1.36.09 2 .27c1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.01 8.01 0 0 0 16 8c0-4.42-3.58-8-8-8Z"/></svg><span>GitHub</span></a><a class="star" href="https://github.com/lambda23kimi/calendar" target="_blank" rel="noopener"><span class="st">★</span><span id="starTxt">Star</span></a></div>
<div class="langrow" role="group" aria-label="Language"><button data-lang="zh">简体</button><button data-lang="tw">繁體</button><button data-lang="en">EN</button><button data-lang="ja">日本語</button><button data-lang="es">ES</button></div>

</aside>
<main>
<div class="bar"><button id="sideBtn" aria-label="主题" aria-expanded="false" aria-controls="sidebar">☰</button>
<h2 id="title"></h2>
<div class="nav"><button id="prev" aria-label="上一个">‹</button> <button id="todayBtn">今天</button> <button id="next" aria-label="下一个">›</button></div>
<div class="segs"><div class="mode" role="tablist" aria-label="Mode"><button data-m="cal" class="on">日历</button><button data-m="tl">时间线</button></div><div class="views" role="tablist" aria-label="视图"><button data-v="week">周</button><button data-v="month" class="on">月</button><button data-v="year">年</button></div></div>
</div>
<div class="searchbox"><input id="search" type="search" autocomplete="off"><div id="sres"></div></div>
<div id="cal"></div>
<div class="detail" id="detail"></div>
</main></div><div id="toast" role="status"></div>
<script>
//---------------------------------------------------------------------
//
// QR Code Generator for JavaScript
//
// Copyright (c) 2009 Kazuhiko Arase
//
// URL: http://www.d-project.com/
//
// Licensed under the MIT license:
//  http://www.opensource.org/licenses/mit-license.php
//
// The word 'QR Code' is registered trademark of
// DENSO WAVE INCORPORATED
//  http://www.denso-wave.com/qrcode/faqpatent-e.html
//
//---------------------------------------------------------------------

var qrcode = function() {

  //---------------------------------------------------------------------
  // qrcode
  //---------------------------------------------------------------------

  /**
   * qrcode
   * @param typeNumber 1 to 40
   * @param errorCorrectionLevel 'L','M','Q','H'
   */
  var qrcode = function(typeNumber, errorCorrectionLevel) {

    var PAD0 = 0xEC;
    var PAD1 = 0x11;

    var _typeNumber = typeNumber;
    var _errorCorrectionLevel = QRErrorCorrectionLevel[errorCorrectionLevel];
    var _modules = null;
    var _moduleCount = 0;
    var _dataCache = null;
    var _dataList = [];

    var _this = {};

    var makeImpl = function(test, maskPattern) {

      _moduleCount = _typeNumber * 4 + 17;
      _modules = function(moduleCount) {
        var modules = new Array(moduleCount);
        for (var row = 0; row < moduleCount; row += 1) {
          modules[row] = new Array(moduleCount);
          for (var col = 0; col < moduleCount; col += 1) {
            modules[row][col] = null;
          }
        }
        return modules;
      }(_moduleCount);

      setupPositionProbePattern(0, 0);
      setupPositionProbePattern(_moduleCount - 7, 0);
      setupPositionProbePattern(0, _moduleCount - 7);
      setupPositionAdjustPattern();
      setupTimingPattern();
      setupTypeInfo(test, maskPattern);

      if (_typeNumber >= 7) {
        setupTypeNumber(test);
      }

      if (_dataCache == null) {
        _dataCache = createData(_typeNumber, _errorCorrectionLevel, _dataList);
      }

      mapData(_dataCache, maskPattern);
    };

    var setupPositionProbePattern = function(row, col) {

      for (var r = -1; r <= 7; r += 1) {

        if (row + r <= -1 || _moduleCount <= row + r) continue;

        for (var c = -1; c <= 7; c += 1) {

          if (col + c <= -1 || _moduleCount <= col + c) continue;

          if ( (0 <= r && r <= 6 && (c == 0 || c == 6) )
              || (0 <= c && c <= 6 && (r == 0 || r == 6) )
              || (2 <= r && r <= 4 && 2 <= c && c <= 4) ) {
            _modules[row + r][col + c] = true;
          } else {
            _modules[row + r][col + c] = false;
          }
        }
      }
    };

    var getBestMaskPattern = function() {

      var minLostPoint = 0;
      var pattern = 0;

      for (var i = 0; i < 8; i += 1) {

        makeImpl(true, i);

        var lostPoint = QRUtil.getLostPoint(_this);

        if (i == 0 || minLostPoint > lostPoint) {
          minLostPoint = lostPoint;
          pattern = i;
        }
      }

      return pattern;
    };

    var setupTimingPattern = function() {

      for (var r = 8; r < _moduleCount - 8; r += 1) {
        if (_modules[r][6] != null) {
          continue;
        }
        _modules[r][6] = (r % 2 == 0);
      }

      for (var c = 8; c < _moduleCount - 8; c += 1) {
        if (_modules[6][c] != null) {
          continue;
        }
        _modules[6][c] = (c % 2 == 0);
      }
    };

    var setupPositionAdjustPattern = function() {

      var pos = QRUtil.getPatternPosition(_typeNumber);

      for (var i = 0; i < pos.length; i += 1) {

        for (var j = 0; j < pos.length; j += 1) {

          var row = pos[i];
          var col = pos[j];

          if (_modules[row][col] != null) {
            continue;
          }

          for (var r = -2; r <= 2; r += 1) {

            for (var c = -2; c <= 2; c += 1) {

              if (r == -2 || r == 2 || c == -2 || c == 2
                  || (r == 0 && c == 0) ) {
                _modules[row + r][col + c] = true;
              } else {
                _modules[row + r][col + c] = false;
              }
            }
          }
        }
      }
    };

    var setupTypeNumber = function(test) {

      var bits = QRUtil.getBCHTypeNumber(_typeNumber);

      for (var i = 0; i < 18; i += 1) {
        var mod = (!test && ( (bits >> i) & 1) == 1);
        _modules[Math.floor(i / 3)][i % 3 + _moduleCount - 8 - 3] = mod;
      }

      for (var i = 0; i < 18; i += 1) {
        var mod = (!test && ( (bits >> i) & 1) == 1);
        _modules[i % 3 + _moduleCount - 8 - 3][Math.floor(i / 3)] = mod;
      }
    };

    var setupTypeInfo = function(test, maskPattern) {

      var data = (_errorCorrectionLevel << 3) | maskPattern;
      var bits = QRUtil.getBCHTypeInfo(data);

      // vertical
      for (var i = 0; i < 15; i += 1) {

        var mod = (!test && ( (bits >> i) & 1) == 1);

        if (i < 6) {
          _modules[i][8] = mod;
        } else if (i < 8) {
          _modules[i + 1][8] = mod;
        } else {
          _modules[_moduleCount - 15 + i][8] = mod;
        }
      }

      // horizontal
      for (var i = 0; i < 15; i += 1) {

        var mod = (!test && ( (bits >> i) & 1) == 1);

        if (i < 8) {
          _modules[8][_moduleCount - i - 1] = mod;
        } else if (i < 9) {
          _modules[8][15 - i - 1 + 1] = mod;
        } else {
          _modules[8][15 - i - 1] = mod;
        }
      }

      // fixed module
      _modules[_moduleCount - 8][8] = (!test);
    };

    var mapData = function(data, maskPattern) {

      var inc = -1;
      var row = _moduleCount - 1;
      var bitIndex = 7;
      var byteIndex = 0;
      var maskFunc = QRUtil.getMaskFunction(maskPattern);

      for (var col = _moduleCount - 1; col > 0; col -= 2) {

        if (col == 6) col -= 1;

        while (true) {

          for (var c = 0; c < 2; c += 1) {

            if (_modules[row][col - c] == null) {

              var dark = false;

              if (byteIndex < data.length) {
                dark = ( ( (data[byteIndex] >>> bitIndex) & 1) == 1);
              }

              var mask = maskFunc(row, col - c);

              if (mask) {
                dark = !dark;
              }

              _modules[row][col - c] = dark;
              bitIndex -= 1;

              if (bitIndex == -1) {
                byteIndex += 1;
                bitIndex = 7;
              }
            }
          }

          row += inc;

          if (row < 0 || _moduleCount <= row) {
            row -= inc;
            inc = -inc;
            break;
          }
        }
      }
    };

    var createBytes = function(buffer, rsBlocks) {

      var offset = 0;

      var maxDcCount = 0;
      var maxEcCount = 0;

      var dcdata = new Array(rsBlocks.length);
      var ecdata = new Array(rsBlocks.length);

      for (var r = 0; r < rsBlocks.length; r += 1) {

        var dcCount = rsBlocks[r].dataCount;
        var ecCount = rsBlocks[r].totalCount - dcCount;

        maxDcCount = Math.max(maxDcCount, dcCount);
        maxEcCount = Math.max(maxEcCount, ecCount);

        dcdata[r] = new Array(dcCount);

        for (var i = 0; i < dcdata[r].length; i += 1) {
          dcdata[r][i] = 0xff & buffer.getBuffer()[i + offset];
        }
        offset += dcCount;

        var rsPoly = QRUtil.getErrorCorrectPolynomial(ecCount);
        var rawPoly = qrPolynomial(dcdata[r], rsPoly.getLength() - 1);

        var modPoly = rawPoly.mod(rsPoly);
        ecdata[r] = new Array(rsPoly.getLength() - 1);
        for (var i = 0; i < ecdata[r].length; i += 1) {
          var modIndex = i + modPoly.getLength() - ecdata[r].length;
          ecdata[r][i] = (modIndex >= 0)? modPoly.getAt(modIndex) : 0;
        }
      }

      var totalCodeCount = 0;
      for (var i = 0; i < rsBlocks.length; i += 1) {
        totalCodeCount += rsBlocks[i].totalCount;
      }

      var data = new Array(totalCodeCount);
      var index = 0;

      for (var i = 0; i < maxDcCount; i += 1) {
        for (var r = 0; r < rsBlocks.length; r += 1) {
          if (i < dcdata[r].length) {
            data[index] = dcdata[r][i];
            index += 1;
          }
        }
      }

      for (var i = 0; i < maxEcCount; i += 1) {
        for (var r = 0; r < rsBlocks.length; r += 1) {
          if (i < ecdata[r].length) {
            data[index] = ecdata[r][i];
            index += 1;
          }
        }
      }

      return data;
    };

    var createData = function(typeNumber, errorCorrectionLevel, dataList) {

      var rsBlocks = QRRSBlock.getRSBlocks(typeNumber, errorCorrectionLevel);

      var buffer = qrBitBuffer();

      for (var i = 0; i < dataList.length; i += 1) {
        var data = dataList[i];
        buffer.put(data.getMode(), 4);
        buffer.put(data.getLength(), QRUtil.getLengthInBits(data.getMode(), typeNumber) );
        data.write(buffer);
      }

      // calc num max data.
      var totalDataCount = 0;
      for (var i = 0; i < rsBlocks.length; i += 1) {
        totalDataCount += rsBlocks[i].dataCount;
      }

      if (buffer.getLengthInBits() > totalDataCount * 8) {
        throw 'code length overflow. ('
          + buffer.getLengthInBits()
          + '>'
          + totalDataCount * 8
          + ')';
      }

      // end code
      if (buffer.getLengthInBits() + 4 <= totalDataCount * 8) {
        buffer.put(0, 4);
      }

      // padding
      while (buffer.getLengthInBits() % 8 != 0) {
        buffer.putBit(false);
      }

      // padding
      while (true) {

        if (buffer.getLengthInBits() >= totalDataCount * 8) {
          break;
        }
        buffer.put(PAD0, 8);

        if (buffer.getLengthInBits() >= totalDataCount * 8) {
          break;
        }
        buffer.put(PAD1, 8);
      }

      return createBytes(buffer, rsBlocks);
    };

    _this.addData = function(data, mode) {

      mode = mode || 'Byte';

      var newData = null;

      switch(mode) {
      case 'Numeric' :
        newData = qrNumber(data);
        break;
      case 'Alphanumeric' :
        newData = qrAlphaNum(data);
        break;
      case 'Byte' :
        newData = qr8BitByte(data);
        break;
      case 'Kanji' :
        newData = qrKanji(data);
        break;
      default :
        throw 'mode:' + mode;
      }

      _dataList.push(newData);
      _dataCache = null;
    };

    _this.isDark = function(row, col) {
      if (row < 0 || _moduleCount <= row || col < 0 || _moduleCount <= col) {
        throw row + ',' + col;
      }
      return _modules[row][col];
    };

    _this.getModuleCount = function() {
      return _moduleCount;
    };

    _this.make = function() {
      if (_typeNumber < 1) {
        var typeNumber = 1;

        for (; typeNumber < 40; typeNumber++) {
          var rsBlocks = QRRSBlock.getRSBlocks(typeNumber, _errorCorrectionLevel);
          var buffer = qrBitBuffer();

          for (var i = 0; i < _dataList.length; i++) {
            var data = _dataList[i];
            buffer.put(data.getMode(), 4);
            buffer.put(data.getLength(), QRUtil.getLengthInBits(data.getMode(), typeNumber) );
            data.write(buffer);
          }

          var totalDataCount = 0;
          for (var i = 0; i < rsBlocks.length; i++) {
            totalDataCount += rsBlocks[i].dataCount;
          }

          if (buffer.getLengthInBits() <= totalDataCount * 8) {
            break;
          }
        }

        _typeNumber = typeNumber;
      }

      makeImpl(false, getBestMaskPattern() );
    };

    _this.createTableTag = function(cellSize, margin) {

      cellSize = cellSize || 2;
      margin = (typeof margin == 'undefined')? cellSize * 4 : margin;

      var qrHtml = '';

      qrHtml += '<table style="';
      qrHtml += ' border-width: 0px; border-style: none;';
      qrHtml += ' border-collapse: collapse;';
      qrHtml += ' padding: 0px; margin: ' + margin + 'px;';
      qrHtml += '">';
      qrHtml += '<tbody>';

      for (var r = 0; r < _this.getModuleCount(); r += 1) {

        qrHtml += '<tr>';

        for (var c = 0; c < _this.getModuleCount(); c += 1) {
          qrHtml += '<td style="';
          qrHtml += ' border-width: 0px; border-style: none;';
          qrHtml += ' border-collapse: collapse;';
          qrHtml += ' padding: 0px; margin: 0px;';
          qrHtml += ' width: ' + cellSize + 'px;';
          qrHtml += ' height: ' + cellSize + 'px;';
          qrHtml += ' background-color: ';
          qrHtml += _this.isDark(r, c)? '#000000' : '#ffffff';
          qrHtml += ';';
          qrHtml += '"/>';
        }

        qrHtml += '</tr>';
      }

      qrHtml += '</tbody>';
      qrHtml += '</table>';

      return qrHtml;
    };

    _this.createSvgTag = function(cellSize, margin, alt, title) {

      var opts = {};
      if (typeof arguments[0] == 'object') {
        // Called by options.
        opts = arguments[0];
        // overwrite cellSize and margin.
        cellSize = opts.cellSize;
        margin = opts.margin;
        alt = opts.alt;
        title = opts.title;
      }

      cellSize = cellSize || 2;
      margin = (typeof margin == 'undefined')? cellSize * 4 : margin;

      // Compose alt property surrogate
      alt = (typeof alt === 'string') ? {text: alt} : alt || {};
      alt.text = alt.text || null;
      alt.id = (alt.text) ? alt.id || 'qrcode-description' : null;

      // Compose title property surrogate
      title = (typeof title === 'string') ? {text: title} : title || {};
      title.text = title.text || null;
      title.id = (title.text) ? title.id || 'qrcode-title' : null;

      var size = _this.getModuleCount() * cellSize + margin * 2;
      var c, mc, r, mr, qrSvg='', rect;

      rect = 'l' + cellSize + ',0 0,' + cellSize +
        ' -' + cellSize + ',0 0,-' + cellSize + 'z ';

      qrSvg += '<svg version="1.1" xmlns="http://www.w3.org/2000/svg"';
      qrSvg += !opts.scalable ? ' width="' + size + 'px" height="' + size + 'px"' : '';
      qrSvg += ' viewBox="0 0 ' + size + ' ' + size + '" ';
      qrSvg += ' preserveAspectRatio="xMinYMin meet"';
      qrSvg += (title.text || alt.text) ? ' role="img" aria-labelledby="' +
          escapeXml([title.id, alt.id].join(' ').trim() ) + '"' : '';
      qrSvg += '>';
      qrSvg += (title.text) ? '<title id="' + escapeXml(title.id) + '">' +
          escapeXml(title.text) + '</title>' : '';
      qrSvg += (alt.text) ? '<description id="' + escapeXml(alt.id) + '">' +
          escapeXml(alt.text) + '</description>' : '';
      qrSvg += '<rect width="100%" height="100%" fill="white" cx="0" cy="0"/>';
      qrSvg += '<path d="';

      for (r = 0; r < _this.getModuleCount(); r += 1) {
        mr = r * cellSize + margin;
        for (c = 0; c < _this.getModuleCount(); c += 1) {
          if (_this.isDark(r, c) ) {
            mc = c*cellSize+margin;
            qrSvg += 'M' + mc + ',' + mr + rect;
          }
        }
      }

      qrSvg += '" stroke="transparent" fill="black"/>';
      qrSvg += '</svg>';

      return qrSvg;
    };

    _this.createDataURL = function(cellSize, margin) {

      cellSize = cellSize || 2;
      margin = (typeof margin == 'undefined')? cellSize * 4 : margin;

      var size = _this.getModuleCount() * cellSize + margin * 2;
      var min = margin;
      var max = size - margin;

      return createDataURL(size, size, function(x, y) {
        if (min <= x && x < max && min <= y && y < max) {
          var c = Math.floor( (x - min) / cellSize);
          var r = Math.floor( (y - min) / cellSize);
          return _this.isDark(r, c)? 0 : 1;
        } else {
          return 1;
        }
      } );
    };

    _this.createImgTag = function(cellSize, margin, alt) {

      cellSize = cellSize || 2;
      margin = (typeof margin == 'undefined')? cellSize * 4 : margin;

      var size = _this.getModuleCount() * cellSize + margin * 2;

      var img = '';
      img += '<img';
      img += '\u0020src="';
      img += _this.createDataURL(cellSize, margin);
      img += '"';
      img += '\u0020width="';
      img += size;
      img += '"';
      img += '\u0020height="';
      img += size;
      img += '"';
      if (alt) {
        img += '\u0020alt="';
        img += escapeXml(alt);
        img += '"';
      }
      img += '/>';

      return img;
    };

    var escapeXml = function(s) {
      var escaped = '';
      for (var i = 0; i < s.length; i += 1) {
        var c = s.charAt(i);
        switch(c) {
        case '<': escaped += '&lt;'; break;
        case '>': escaped += '&gt;'; break;
        case '&': escaped += '&amp;'; break;
        case '"': escaped += '&quot;'; break;
        default : escaped += c; break;
        }
      }
      return escaped;
    };

    var _createHalfASCII = function(margin) {
      var cellSize = 1;
      margin = (typeof margin == 'undefined')? cellSize * 2 : margin;

      var size = _this.getModuleCount() * cellSize + margin * 2;
      var min = margin;
      var max = size - margin;

      var y, x, r1, r2, p;

      var blocks = {
        '██': '█',
        '█ ': '▀',
        ' █': '▄',
        '  ': ' '
      };

      var blocksLastLineNoMargin = {
        '██': '▀',
        '█ ': '▀',
        ' █': ' ',
        '  ': ' '
      };

      var ascii = '';
      for (y = 0; y < size; y += 2) {
        r1 = Math.floor((y - min) / cellSize);
        r2 = Math.floor((y + 1 - min) / cellSize);
        for (x = 0; x < size; x += 1) {
          p = '█';

          if (min <= x && x < max && min <= y && y < max && _this.isDark(r1, Math.floor((x - min) / cellSize))) {
            p = ' ';
          }

          if (min <= x && x < max && min <= y+1 && y+1 < max && _this.isDark(r2, Math.floor((x - min) / cellSize))) {
            p += ' ';
          }
          else {
            p += '█';
          }

          // Output 2 characters per pixel, to create full square. 1 character per pixels gives only half width of square.
          ascii += (margin < 1 && y+1 >= max) ? blocksLastLineNoMargin[p] : blocks[p];
        }

        ascii += '\n';
      }

      if (size % 2 && margin > 0) {
        return ascii.substring(0, ascii.length - size - 1) + Array(size+1).join('▀');
      }

      return ascii.substring(0, ascii.length-1);
    };

    _this.createASCII = function(cellSize, margin) {
      cellSize = cellSize || 1;

      if (cellSize < 2) {
        return _createHalfASCII(margin);
      }

      cellSize -= 1;
      margin = (typeof margin == 'undefined')? cellSize * 2 : margin;

      var size = _this.getModuleCount() * cellSize + margin * 2;
      var min = margin;
      var max = size - margin;

      var y, x, r, p;

      var white = Array(cellSize+1).join('██');
      var black = Array(cellSize+1).join('  ');

      var ascii = '';
      var line = '';
      for (y = 0; y < size; y += 1) {
        r = Math.floor( (y - min) / cellSize);
        line = '';
        for (x = 0; x < size; x += 1) {
          p = 1;

          if (min <= x && x < max && min <= y && y < max && _this.isDark(r, Math.floor((x - min) / cellSize))) {
            p = 0;
          }

          // Output 2 characters per pixel, to create full square. 1 character per pixels gives only half width of square.
          line += p ? white : black;
        }

        for (r = 0; r < cellSize; r += 1) {
          ascii += line + '\n';
        }
      }

      return ascii.substring(0, ascii.length-1);
    };

    _this.renderTo2dContext = function(context, cellSize) {
      cellSize = cellSize || 2;
      var length = _this.getModuleCount();
      for (var row = 0; row < length; row++) {
        for (var col = 0; col < length; col++) {
          context.fillStyle = _this.isDark(row, col) ? 'black' : 'white';
          context.fillRect(row * cellSize, col * cellSize, cellSize, cellSize);
        }
      }
    }

    return _this;
  };

  //---------------------------------------------------------------------
  // qrcode.stringToBytes
  //---------------------------------------------------------------------

  qrcode.stringToBytesFuncs = {
    'default' : function(s) {
      var bytes = [];
      for (var i = 0; i < s.length; i += 1) {
        var c = s.charCodeAt(i);
        bytes.push(c & 0xff);
      }
      return bytes;
    }
  };

  qrcode.stringToBytes = qrcode.stringToBytesFuncs['default'];

  //---------------------------------------------------------------------
  // qrcode.createStringToBytes
  //---------------------------------------------------------------------

  /**
   * @param unicodeData base64 string of byte array.
   * [16bit Unicode],[16bit Bytes], ...
   * @param numChars
   */
  qrcode.createStringToBytes = function(unicodeData, numChars) {

    // create conversion map.

    var unicodeMap = function() {

      var bin = base64DecodeInputStream(unicodeData);
      var read = function() {
        var b = bin.read();
        if (b == -1) throw 'eof';
        return b;
      };

      var count = 0;
      var unicodeMap = {};
      while (true) {
        var b0 = bin.read();
        if (b0 == -1) break;
        var b1 = read();
        var b2 = read();
        var b3 = read();
        var k = String.fromCharCode( (b0 << 8) | b1);
        var v = (b2 << 8) | b3;
        unicodeMap[k] = v;
        count += 1;
      }
      if (count != numChars) {
        throw count + ' != ' + numChars;
      }

      return unicodeMap;
    }();

    var unknownChar = '?'.charCodeAt(0);

    return function(s) {
      var bytes = [];
      for (var i = 0; i < s.length; i += 1) {
        var c = s.charCodeAt(i);
        if (c < 128) {
          bytes.push(c);
        } else {
          var b = unicodeMap[s.charAt(i)];
          if (typeof b == 'number') {
            if ( (b & 0xff) == b) {
              // 1byte
              bytes.push(b);
            } else {
              // 2bytes
              bytes.push(b >>> 8);
              bytes.push(b & 0xff);
            }
          } else {
            bytes.push(unknownChar);
          }
        }
      }
      return bytes;
    };
  };

  //---------------------------------------------------------------------
  // QRMode
  //---------------------------------------------------------------------

  var QRMode = {
    MODE_NUMBER :    1 << 0,
    MODE_ALPHA_NUM : 1 << 1,
    MODE_8BIT_BYTE : 1 << 2,
    MODE_KANJI :     1 << 3
  };

  //---------------------------------------------------------------------
  // QRErrorCorrectionLevel
  //---------------------------------------------------------------------

  var QRErrorCorrectionLevel = {
    L : 1,
    M : 0,
    Q : 3,
    H : 2
  };

  //---------------------------------------------------------------------
  // QRMaskPattern
  //---------------------------------------------------------------------

  var QRMaskPattern = {
    PATTERN000 : 0,
    PATTERN001 : 1,
    PATTERN010 : 2,
    PATTERN011 : 3,
    PATTERN100 : 4,
    PATTERN101 : 5,
    PATTERN110 : 6,
    PATTERN111 : 7
  };

  //---------------------------------------------------------------------
  // QRUtil
  //---------------------------------------------------------------------

  var QRUtil = function() {

    var PATTERN_POSITION_TABLE = [
      [],
      [6, 18],
      [6, 22],
      [6, 26],
      [6, 30],
      [6, 34],
      [6, 22, 38],
      [6, 24, 42],
      [6, 26, 46],
      [6, 28, 50],
      [6, 30, 54],
      [6, 32, 58],
      [6, 34, 62],
      [6, 26, 46, 66],
      [6, 26, 48, 70],
      [6, 26, 50, 74],
      [6, 30, 54, 78],
      [6, 30, 56, 82],
      [6, 30, 58, 86],
      [6, 34, 62, 90],
      [6, 28, 50, 72, 94],
      [6, 26, 50, 74, 98],
      [6, 30, 54, 78, 102],
      [6, 28, 54, 80, 106],
      [6, 32, 58, 84, 110],
      [6, 30, 58, 86, 114],
      [6, 34, 62, 90, 118],
      [6, 26, 50, 74, 98, 122],
      [6, 30, 54, 78, 102, 126],
      [6, 26, 52, 78, 104, 130],
      [6, 30, 56, 82, 108, 134],
      [6, 34, 60, 86, 112, 138],
      [6, 30, 58, 86, 114, 142],
      [6, 34, 62, 90, 118, 146],
      [6, 30, 54, 78, 102, 126, 150],
      [6, 24, 50, 76, 102, 128, 154],
      [6, 28, 54, 80, 106, 132, 158],
      [6, 32, 58, 84, 110, 136, 162],
      [6, 26, 54, 82, 110, 138, 166],
      [6, 30, 58, 86, 114, 142, 170]
    ];
    var G15 = (1 << 10) | (1 << 8) | (1 << 5) | (1 << 4) | (1 << 2) | (1 << 1) | (1 << 0);
    var G18 = (1 << 12) | (1 << 11) | (1 << 10) | (1 << 9) | (1 << 8) | (1 << 5) | (1 << 2) | (1 << 0);
    var G15_MASK = (1 << 14) | (1 << 12) | (1 << 10) | (1 << 4) | (1 << 1);

    var _this = {};

    var getBCHDigit = function(data) {
      var digit = 0;
      while (data != 0) {
        digit += 1;
        data >>>= 1;
      }
      return digit;
    };

    _this.getBCHTypeInfo = function(data) {
      var d = data << 10;
      while (getBCHDigit(d) - getBCHDigit(G15) >= 0) {
        d ^= (G15 << (getBCHDigit(d) - getBCHDigit(G15) ) );
      }
      return ( (data << 10) | d) ^ G15_MASK;
    };

    _this.getBCHTypeNumber = function(data) {
      var d = data << 12;
      while (getBCHDigit(d) - getBCHDigit(G18) >= 0) {
        d ^= (G18 << (getBCHDigit(d) - getBCHDigit(G18) ) );
      }
      return (data << 12) | d;
    };

    _this.getPatternPosition = function(typeNumber) {
      return PATTERN_POSITION_TABLE[typeNumber - 1];
    };

    _this.getMaskFunction = function(maskPattern) {

      switch (maskPattern) {

      case QRMaskPattern.PATTERN000 :
        return function(i, j) { return (i + j) % 2 == 0; };
      case QRMaskPattern.PATTERN001 :
        return function(i, j) { return i % 2 == 0; };
      case QRMaskPattern.PATTERN010 :
        return function(i, j) { return j % 3 == 0; };
      case QRMaskPattern.PATTERN011 :
        return function(i, j) { return (i + j) % 3 == 0; };
      case QRMaskPattern.PATTERN100 :
        return function(i, j) { return (Math.floor(i / 2) + Math.floor(j / 3) ) % 2 == 0; };
      case QRMaskPattern.PATTERN101 :
        return function(i, j) { return (i * j) % 2 + (i * j) % 3 == 0; };
      case QRMaskPattern.PATTERN110 :
        return function(i, j) { return ( (i * j) % 2 + (i * j) % 3) % 2 == 0; };
      case QRMaskPattern.PATTERN111 :
        return function(i, j) { return ( (i * j) % 3 + (i + j) % 2) % 2 == 0; };

      default :
        throw 'bad maskPattern:' + maskPattern;
      }
    };

    _this.getErrorCorrectPolynomial = function(errorCorrectLength) {
      var a = qrPolynomial([1], 0);
      for (var i = 0; i < errorCorrectLength; i += 1) {
        a = a.multiply(qrPolynomial([1, QRMath.gexp(i)], 0) );
      }
      return a;
    };

    _this.getLengthInBits = function(mode, type) {

      if (1 <= type && type < 10) {

        // 1 - 9

        switch(mode) {
        case QRMode.MODE_NUMBER    : return 10;
        case QRMode.MODE_ALPHA_NUM : return 9;
        case QRMode.MODE_8BIT_BYTE : return 8;
        case QRMode.MODE_KANJI     : return 8;
        default :
          throw 'mode:' + mode;
        }

      } else if (type < 27) {

        // 10 - 26

        switch(mode) {
        case QRMode.MODE_NUMBER    : return 12;
        case QRMode.MODE_ALPHA_NUM : return 11;
        case QRMode.MODE_8BIT_BYTE : return 16;
        case QRMode.MODE_KANJI     : return 10;
        default :
          throw 'mode:' + mode;
        }

      } else if (type < 41) {

        // 27 - 40

        switch(mode) {
        case QRMode.MODE_NUMBER    : return 14;
        case QRMode.MODE_ALPHA_NUM : return 13;
        case QRMode.MODE_8BIT_BYTE : return 16;
        case QRMode.MODE_KANJI     : return 12;
        default :
          throw 'mode:' + mode;
        }

      } else {
        throw 'type:' + type;
      }
    };

    _this.getLostPoint = function(qrcode) {

      var moduleCount = qrcode.getModuleCount();

      var lostPoint = 0;

      // LEVEL1

      for (var row = 0; row < moduleCount; row += 1) {
        for (var col = 0; col < moduleCount; col += 1) {

          var sameCount = 0;
          var dark = qrcode.isDark(row, col);

          for (var r = -1; r <= 1; r += 1) {

            if (row + r < 0 || moduleCount <= row + r) {
              continue;
            }

            for (var c = -1; c <= 1; c += 1) {

              if (col + c < 0 || moduleCount <= col + c) {
                continue;
              }

              if (r == 0 && c == 0) {
                continue;
              }

              if (dark == qrcode.isDark(row + r, col + c) ) {
                sameCount += 1;
              }
            }
          }

          if (sameCount > 5) {
            lostPoint += (3 + sameCount - 5);
          }
        }
      };

      // LEVEL2

      for (var row = 0; row < moduleCount - 1; row += 1) {
        for (var col = 0; col < moduleCount - 1; col += 1) {
          var count = 0;
          if (qrcode.isDark(row, col) ) count += 1;
          if (qrcode.isDark(row + 1, col) ) count += 1;
          if (qrcode.isDark(row, col + 1) ) count += 1;
          if (qrcode.isDark(row + 1, col + 1) ) count += 1;
          if (count == 0 || count == 4) {
            lostPoint += 3;
          }
        }
      }

      // LEVEL3

      for (var row = 0; row < moduleCount; row += 1) {
        for (var col = 0; col < moduleCount - 6; col += 1) {
          if (qrcode.isDark(row, col)
              && !qrcode.isDark(row, col + 1)
              &&  qrcode.isDark(row, col + 2)
              &&  qrcode.isDark(row, col + 3)
              &&  qrcode.isDark(row, col + 4)
              && !qrcode.isDark(row, col + 5)
              &&  qrcode.isDark(row, col + 6) ) {
            lostPoint += 40;
          }
        }
      }

      for (var col = 0; col < moduleCount; col += 1) {
        for (var row = 0; row < moduleCount - 6; row += 1) {
          if (qrcode.isDark(row, col)
              && !qrcode.isDark(row + 1, col)
              &&  qrcode.isDark(row + 2, col)
              &&  qrcode.isDark(row + 3, col)
              &&  qrcode.isDark(row + 4, col)
              && !qrcode.isDark(row + 5, col)
              &&  qrcode.isDark(row + 6, col) ) {
            lostPoint += 40;
          }
        }
      }

      // LEVEL4

      var darkCount = 0;

      for (var col = 0; col < moduleCount; col += 1) {
        for (var row = 0; row < moduleCount; row += 1) {
          if (qrcode.isDark(row, col) ) {
            darkCount += 1;
          }
        }
      }

      var ratio = Math.abs(100 * darkCount / moduleCount / moduleCount - 50) / 5;
      lostPoint += ratio * 10;

      return lostPoint;
    };

    return _this;
  }();

  //---------------------------------------------------------------------
  // QRMath
  //---------------------------------------------------------------------

  var QRMath = function() {

    var EXP_TABLE = new Array(256);
    var LOG_TABLE = new Array(256);

    // initialize tables
    for (var i = 0; i < 8; i += 1) {
      EXP_TABLE[i] = 1 << i;
    }
    for (var i = 8; i < 256; i += 1) {
      EXP_TABLE[i] = EXP_TABLE[i - 4]
        ^ EXP_TABLE[i - 5]
        ^ EXP_TABLE[i - 6]
        ^ EXP_TABLE[i - 8];
    }
    for (var i = 0; i < 255; i += 1) {
      LOG_TABLE[EXP_TABLE[i] ] = i;
    }

    var _this = {};

    _this.glog = function(n) {

      if (n < 1) {
        throw 'glog(' + n + ')';
      }

      return LOG_TABLE[n];
    };

    _this.gexp = function(n) {

      while (n < 0) {
        n += 255;
      }

      while (n >= 256) {
        n -= 255;
      }

      return EXP_TABLE[n];
    };

    return _this;
  }();

  //---------------------------------------------------------------------
  // qrPolynomial
  //---------------------------------------------------------------------

  function qrPolynomial(num, shift) {

    if (typeof num.length == 'undefined') {
      throw num.length + '/' + shift;
    }

    var _num = function() {
      var offset = 0;
      while (offset < num.length && num[offset] == 0) {
        offset += 1;
      }
      var _num = new Array(num.length - offset + shift);
      for (var i = 0; i < num.length - offset; i += 1) {
        _num[i] = num[i + offset];
      }
      return _num;
    }();

    var _this = {};

    _this.getAt = function(index) {
      return _num[index];
    };

    _this.getLength = function() {
      return _num.length;
    };

    _this.multiply = function(e) {

      var num = new Array(_this.getLength() + e.getLength() - 1);

      for (var i = 0; i < _this.getLength(); i += 1) {
        for (var j = 0; j < e.getLength(); j += 1) {
          num[i + j] ^= QRMath.gexp(QRMath.glog(_this.getAt(i) ) + QRMath.glog(e.getAt(j) ) );
        }
      }

      return qrPolynomial(num, 0);
    };

    _this.mod = function(e) {

      if (_this.getLength() - e.getLength() < 0) {
        return _this;
      }

      var ratio = QRMath.glog(_this.getAt(0) ) - QRMath.glog(e.getAt(0) );

      var num = new Array(_this.getLength() );
      for (var i = 0; i < _this.getLength(); i += 1) {
        num[i] = _this.getAt(i);
      }

      for (var i = 0; i < e.getLength(); i += 1) {
        num[i] ^= QRMath.gexp(QRMath.glog(e.getAt(i) ) + ratio);
      }

      // recursive call
      return qrPolynomial(num, 0).mod(e);
    };

    return _this;
  };

  //---------------------------------------------------------------------
  // QRRSBlock
  //---------------------------------------------------------------------

  var QRRSBlock = function() {

    var RS_BLOCK_TABLE = [

      // L
      // M
      // Q
      // H

      // 1
      [1, 26, 19],
      [1, 26, 16],
      [1, 26, 13],
      [1, 26, 9],

      // 2
      [1, 44, 34],
      [1, 44, 28],
      [1, 44, 22],
      [1, 44, 16],

      // 3
      [1, 70, 55],
      [1, 70, 44],
      [2, 35, 17],
      [2, 35, 13],

      // 4
      [1, 100, 80],
      [2, 50, 32],
      [2, 50, 24],
      [4, 25, 9],

      // 5
      [1, 134, 108],
      [2, 67, 43],
      [2, 33, 15, 2, 34, 16],
      [2, 33, 11, 2, 34, 12],

      // 6
      [2, 86, 68],
      [4, 43, 27],
      [4, 43, 19],
      [4, 43, 15],

      // 7
      [2, 98, 78],
      [4, 49, 31],
      [2, 32, 14, 4, 33, 15],
      [4, 39, 13, 1, 40, 14],

      // 8
      [2, 121, 97],
      [2, 60, 38, 2, 61, 39],
      [4, 40, 18, 2, 41, 19],
      [4, 40, 14, 2, 41, 15],

      // 9
      [2, 146, 116],
      [3, 58, 36, 2, 59, 37],
      [4, 36, 16, 4, 37, 17],
      [4, 36, 12, 4, 37, 13],

      // 10
      [2, 86, 68, 2, 87, 69],
      [4, 69, 43, 1, 70, 44],
      [6, 43, 19, 2, 44, 20],
      [6, 43, 15, 2, 44, 16],

      // 11
      [4, 101, 81],
      [1, 80, 50, 4, 81, 51],
      [4, 50, 22, 4, 51, 23],
      [3, 36, 12, 8, 37, 13],

      // 12
      [2, 116, 92, 2, 117, 93],
      [6, 58, 36, 2, 59, 37],
      [4, 46, 20, 6, 47, 21],
      [7, 42, 14, 4, 43, 15],

      // 13
      [4, 133, 107],
      [8, 59, 37, 1, 60, 38],
      [8, 44, 20, 4, 45, 21],
      [12, 33, 11, 4, 34, 12],

      // 14
      [3, 145, 115, 1, 146, 116],
      [4, 64, 40, 5, 65, 41],
      [11, 36, 16, 5, 37, 17],
      [11, 36, 12, 5, 37, 13],

      // 15
      [5, 109, 87, 1, 110, 88],
      [5, 65, 41, 5, 66, 42],
      [5, 54, 24, 7, 55, 25],
      [11, 36, 12, 7, 37, 13],

      // 16
      [5, 122, 98, 1, 123, 99],
      [7, 73, 45, 3, 74, 46],
      [15, 43, 19, 2, 44, 20],
      [3, 45, 15, 13, 46, 16],

      // 17
      [1, 135, 107, 5, 136, 108],
      [10, 74, 46, 1, 75, 47],
      [1, 50, 22, 15, 51, 23],
      [2, 42, 14, 17, 43, 15],

      // 18
      [5, 150, 120, 1, 151, 121],
      [9, 69, 43, 4, 70, 44],
      [17, 50, 22, 1, 51, 23],
      [2, 42, 14, 19, 43, 15],

      // 19
      [3, 141, 113, 4, 142, 114],
      [3, 70, 44, 11, 71, 45],
      [17, 47, 21, 4, 48, 22],
      [9, 39, 13, 16, 40, 14],

      // 20
      [3, 135, 107, 5, 136, 108],
      [3, 67, 41, 13, 68, 42],
      [15, 54, 24, 5, 55, 25],
      [15, 43, 15, 10, 44, 16],

      // 21
      [4, 144, 116, 4, 145, 117],
      [17, 68, 42],
      [17, 50, 22, 6, 51, 23],
      [19, 46, 16, 6, 47, 17],

      // 22
      [2, 139, 111, 7, 140, 112],
      [17, 74, 46],
      [7, 54, 24, 16, 55, 25],
      [34, 37, 13],

      // 23
      [4, 151, 121, 5, 152, 122],
      [4, 75, 47, 14, 76, 48],
      [11, 54, 24, 14, 55, 25],
      [16, 45, 15, 14, 46, 16],

      // 24
      [6, 147, 117, 4, 148, 118],
      [6, 73, 45, 14, 74, 46],
      [11, 54, 24, 16, 55, 25],
      [30, 46, 16, 2, 47, 17],

      // 25
      [8, 132, 106, 4, 133, 107],
      [8, 75, 47, 13, 76, 48],
      [7, 54, 24, 22, 55, 25],
      [22, 45, 15, 13, 46, 16],

      // 26
      [10, 142, 114, 2, 143, 115],
      [19, 74, 46, 4, 75, 47],
      [28, 50, 22, 6, 51, 23],
      [33, 46, 16, 4, 47, 17],

      // 27
      [8, 152, 122, 4, 153, 123],
      [22, 73, 45, 3, 74, 46],
      [8, 53, 23, 26, 54, 24],
      [12, 45, 15, 28, 46, 16],

      // 28
      [3, 147, 117, 10, 148, 118],
      [3, 73, 45, 23, 74, 46],
      [4, 54, 24, 31, 55, 25],
      [11, 45, 15, 31, 46, 16],

      // 29
      [7, 146, 116, 7, 147, 117],
      [21, 73, 45, 7, 74, 46],
      [1, 53, 23, 37, 54, 24],
      [19, 45, 15, 26, 46, 16],

      // 30
      [5, 145, 115, 10, 146, 116],
      [19, 75, 47, 10, 76, 48],
      [15, 54, 24, 25, 55, 25],
      [23, 45, 15, 25, 46, 16],

      // 31
      [13, 145, 115, 3, 146, 116],
      [2, 74, 46, 29, 75, 47],
      [42, 54, 24, 1, 55, 25],
      [23, 45, 15, 28, 46, 16],

      // 32
      [17, 145, 115],
      [10, 74, 46, 23, 75, 47],
      [10, 54, 24, 35, 55, 25],
      [19, 45, 15, 35, 46, 16],

      // 33
      [17, 145, 115, 1, 146, 116],
      [14, 74, 46, 21, 75, 47],
      [29, 54, 24, 19, 55, 25],
      [11, 45, 15, 46, 46, 16],

      // 34
      [13, 145, 115, 6, 146, 116],
      [14, 74, 46, 23, 75, 47],
      [44, 54, 24, 7, 55, 25],
      [59, 46, 16, 1, 47, 17],

      // 35
      [12, 151, 121, 7, 152, 122],
      [12, 75, 47, 26, 76, 48],
      [39, 54, 24, 14, 55, 25],
      [22, 45, 15, 41, 46, 16],

      // 36
      [6, 151, 121, 14, 152, 122],
      [6, 75, 47, 34, 76, 48],
      [46, 54, 24, 10, 55, 25],
      [2, 45, 15, 64, 46, 16],

      // 37
      [17, 152, 122, 4, 153, 123],
      [29, 74, 46, 14, 75, 47],
      [49, 54, 24, 10, 55, 25],
      [24, 45, 15, 46, 46, 16],

      // 38
      [4, 152, 122, 18, 153, 123],
      [13, 74, 46, 32, 75, 47],
      [48, 54, 24, 14, 55, 25],
      [42, 45, 15, 32, 46, 16],

      // 39
      [20, 147, 117, 4, 148, 118],
      [40, 75, 47, 7, 76, 48],
      [43, 54, 24, 22, 55, 25],
      [10, 45, 15, 67, 46, 16],

      // 40
      [19, 148, 118, 6, 149, 119],
      [18, 75, 47, 31, 76, 48],
      [34, 54, 24, 34, 55, 25],
      [20, 45, 15, 61, 46, 16]
    ];

    var qrRSBlock = function(totalCount, dataCount) {
      var _this = {};
      _this.totalCount = totalCount;
      _this.dataCount = dataCount;
      return _this;
    };

    var _this = {};

    var getRsBlockTable = function(typeNumber, errorCorrectionLevel) {

      switch(errorCorrectionLevel) {
      case QRErrorCorrectionLevel.L :
        return RS_BLOCK_TABLE[(typeNumber - 1) * 4 + 0];
      case QRErrorCorrectionLevel.M :
        return RS_BLOCK_TABLE[(typeNumber - 1) * 4 + 1];
      case QRErrorCorrectionLevel.Q :
        return RS_BLOCK_TABLE[(typeNumber - 1) * 4 + 2];
      case QRErrorCorrectionLevel.H :
        return RS_BLOCK_TABLE[(typeNumber - 1) * 4 + 3];
      default :
        return undefined;
      }
    };

    _this.getRSBlocks = function(typeNumber, errorCorrectionLevel) {

      var rsBlock = getRsBlockTable(typeNumber, errorCorrectionLevel);

      if (typeof rsBlock == 'undefined') {
        throw 'bad rs block @ typeNumber:' + typeNumber +
            '/errorCorrectionLevel:' + errorCorrectionLevel;
      }

      var length = rsBlock.length / 3;

      var list = [];

      for (var i = 0; i < length; i += 1) {

        var count = rsBlock[i * 3 + 0];
        var totalCount = rsBlock[i * 3 + 1];
        var dataCount = rsBlock[i * 3 + 2];

        for (var j = 0; j < count; j += 1) {
          list.push(qrRSBlock(totalCount, dataCount) );
        }
      }

      return list;
    };

    return _this;
  }();

  //---------------------------------------------------------------------
  // qrBitBuffer
  //---------------------------------------------------------------------

  var qrBitBuffer = function() {

    var _buffer = [];
    var _length = 0;

    var _this = {};

    _this.getBuffer = function() {
      return _buffer;
    };

    _this.getAt = function(index) {
      var bufIndex = Math.floor(index / 8);
      return ( (_buffer[bufIndex] >>> (7 - index % 8) ) & 1) == 1;
    };

    _this.put = function(num, length) {
      for (var i = 0; i < length; i += 1) {
        _this.putBit( ( (num >>> (length - i - 1) ) & 1) == 1);
      }
    };

    _this.getLengthInBits = function() {
      return _length;
    };

    _this.putBit = function(bit) {

      var bufIndex = Math.floor(_length / 8);
      if (_buffer.length <= bufIndex) {
        _buffer.push(0);
      }

      if (bit) {
        _buffer[bufIndex] |= (0x80 >>> (_length % 8) );
      }

      _length += 1;
    };

    return _this;
  };

  //---------------------------------------------------------------------
  // qrNumber
  //---------------------------------------------------------------------

  var qrNumber = function(data) {

    var _mode = QRMode.MODE_NUMBER;
    var _data = data;

    var _this = {};

    _this.getMode = function() {
      return _mode;
    };

    _this.getLength = function(buffer) {
      return _data.length;
    };

    _this.write = function(buffer) {

      var data = _data;

      var i = 0;

      while (i + 2 < data.length) {
        buffer.put(strToNum(data.substring(i, i + 3) ), 10);
        i += 3;
      }

      if (i < data.length) {
        if (data.length - i == 1) {
          buffer.put(strToNum(data.substring(i, i + 1) ), 4);
        } else if (data.length - i == 2) {
          buffer.put(strToNum(data.substring(i, i + 2) ), 7);
        }
      }
    };

    var strToNum = function(s) {
      var num = 0;
      for (var i = 0; i < s.length; i += 1) {
        num = num * 10 + chatToNum(s.charAt(i) );
      }
      return num;
    };

    var chatToNum = function(c) {
      if ('0' <= c && c <= '9') {
        return c.charCodeAt(0) - '0'.charCodeAt(0);
      }
      throw 'illegal char :' + c;
    };

    return _this;
  };

  //---------------------------------------------------------------------
  // qrAlphaNum
  //---------------------------------------------------------------------

  var qrAlphaNum = function(data) {

    var _mode = QRMode.MODE_ALPHA_NUM;
    var _data = data;

    var _this = {};

    _this.getMode = function() {
      return _mode;
    };

    _this.getLength = function(buffer) {
      return _data.length;
    };

    _this.write = function(buffer) {

      var s = _data;

      var i = 0;

      while (i + 1 < s.length) {
        buffer.put(
          getCode(s.charAt(i) ) * 45 +
          getCode(s.charAt(i + 1) ), 11);
        i += 2;
      }

      if (i < s.length) {
        buffer.put(getCode(s.charAt(i) ), 6);
      }
    };

    var getCode = function(c) {

      if ('0' <= c && c <= '9') {
        return c.charCodeAt(0) - '0'.charCodeAt(0);
      } else if ('A' <= c && c <= 'Z') {
        return c.charCodeAt(0) - 'A'.charCodeAt(0) + 10;
      } else {
        switch (c) {
        case ' ' : return 36;
        case '$' : return 37;
        case '%' : return 38;
        case '*' : return 39;
        case '+' : return 40;
        case '-' : return 41;
        case '.' : return 42;
        case '/' : return 43;
        case ':' : return 44;
        default :
          throw 'illegal char :' + c;
        }
      }
    };

    return _this;
  };

  //---------------------------------------------------------------------
  // qr8BitByte
  //---------------------------------------------------------------------

  var qr8BitByte = function(data) {

    var _mode = QRMode.MODE_8BIT_BYTE;
    var _data = data;
    var _bytes = qrcode.stringToBytes(data);

    var _this = {};

    _this.getMode = function() {
      return _mode;
    };

    _this.getLength = function(buffer) {
      return _bytes.length;
    };

    _this.write = function(buffer) {
      for (var i = 0; i < _bytes.length; i += 1) {
        buffer.put(_bytes[i], 8);
      }
    };

    return _this;
  };

  //---------------------------------------------------------------------
  // qrKanji
  //---------------------------------------------------------------------

  var qrKanji = function(data) {

    var _mode = QRMode.MODE_KANJI;
    var _data = data;

    var stringToBytes = qrcode.stringToBytesFuncs['SJIS'];
    if (!stringToBytes) {
      throw 'sjis not supported.';
    }
    !function(c, code) {
      // self test for sjis support.
      var test = stringToBytes(c);
      if (test.length != 2 || ( (test[0] << 8) | test[1]) != code) {
        throw 'sjis not supported.';
      }
    }('\u53cb', 0x9746);

    var _bytes = stringToBytes(data);

    var _this = {};

    _this.getMode = function() {
      return _mode;
    };

    _this.getLength = function(buffer) {
      return ~~(_bytes.length / 2);
    };

    _this.write = function(buffer) {

      var data = _bytes;

      var i = 0;

      while (i + 1 < data.length) {

        var c = ( (0xff & data[i]) << 8) | (0xff & data[i + 1]);

        if (0x8140 <= c && c <= 0x9FFC) {
          c -= 0x8140;
        } else if (0xE040 <= c && c <= 0xEBBF) {
          c -= 0xC140;
        } else {
          throw 'illegal char at ' + (i + 1) + '/' + c;
        }

        c = ( (c >>> 8) & 0xff) * 0xC0 + (c & 0xff);

        buffer.put(c, 13);

        i += 2;
      }

      if (i < data.length) {
        throw 'illegal char at ' + (i + 1);
      }
    };

    return _this;
  };

  //=====================================================================
  // GIF Support etc.
  //

  //---------------------------------------------------------------------
  // byteArrayOutputStream
  //---------------------------------------------------------------------

  var byteArrayOutputStream = function() {

    var _bytes = [];

    var _this = {};

    _this.writeByte = function(b) {
      _bytes.push(b & 0xff);
    };

    _this.writeShort = function(i) {
      _this.writeByte(i);
      _this.writeByte(i >>> 8);
    };

    _this.writeBytes = function(b, off, len) {
      off = off || 0;
      len = len || b.length;
      for (var i = 0; i < len; i += 1) {
        _this.writeByte(b[i + off]);
      }
    };

    _this.writeString = function(s) {
      for (var i = 0; i < s.length; i += 1) {
        _this.writeByte(s.charCodeAt(i) );
      }
    };

    _this.toByteArray = function() {
      return _bytes;
    };

    _this.toString = function() {
      var s = '';
      s += '[';
      for (var i = 0; i < _bytes.length; i += 1) {
        if (i > 0) {
          s += ',';
        }
        s += _bytes[i];
      }
      s += ']';
      return s;
    };

    return _this;
  };

  //---------------------------------------------------------------------
  // base64EncodeOutputStream
  //---------------------------------------------------------------------

  var base64EncodeOutputStream = function() {

    var _buffer = 0;
    var _buflen = 0;
    var _length = 0;
    var _base64 = '';

    var _this = {};

    var writeEncoded = function(b) {
      _base64 += String.fromCharCode(encode(b & 0x3f) );
    };

    var encode = function(n) {
      if (n < 0) {
        // error.
      } else if (n < 26) {
        return 0x41 + n;
      } else if (n < 52) {
        return 0x61 + (n - 26);
      } else if (n < 62) {
        return 0x30 + (n - 52);
      } else if (n == 62) {
        return 0x2b;
      } else if (n == 63) {
        return 0x2f;
      }
      throw 'n:' + n;
    };

    _this.writeByte = function(n) {

      _buffer = (_buffer << 8) | (n & 0xff);
      _buflen += 8;
      _length += 1;

      while (_buflen >= 6) {
        writeEncoded(_buffer >>> (_buflen - 6) );
        _buflen -= 6;
      }
    };

    _this.flush = function() {

      if (_buflen > 0) {
        writeEncoded(_buffer << (6 - _buflen) );
        _buffer = 0;
        _buflen = 0;
      }

      if (_length % 3 != 0) {
        // padding
        var padlen = 3 - _length % 3;
        for (var i = 0; i < padlen; i += 1) {
          _base64 += '=';
        }
      }
    };

    _this.toString = function() {
      return _base64;
    };

    return _this;
  };

  //---------------------------------------------------------------------
  // base64DecodeInputStream
  //---------------------------------------------------------------------

  var base64DecodeInputStream = function(str) {

    var _str = str;
    var _pos = 0;
    var _buffer = 0;
    var _buflen = 0;

    var _this = {};

    _this.read = function() {

      while (_buflen < 8) {

        if (_pos >= _str.length) {
          if (_buflen == 0) {
            return -1;
          }
          throw 'unexpected end of file./' + _buflen;
        }

        var c = _str.charAt(_pos);
        _pos += 1;

        if (c == '=') {
          _buflen = 0;
          return -1;
        } else if (c.match(/^\s$/) ) {
          // ignore if whitespace.
          continue;
        }

        _buffer = (_buffer << 6) | decode(c.charCodeAt(0) );
        _buflen += 6;
      }

      var n = (_buffer >>> (_buflen - 8) ) & 0xff;
      _buflen -= 8;
      return n;
    };

    var decode = function(c) {
      if (0x41 <= c && c <= 0x5a) {
        return c - 0x41;
      } else if (0x61 <= c && c <= 0x7a) {
        return c - 0x61 + 26;
      } else if (0x30 <= c && c <= 0x39) {
        return c - 0x30 + 52;
      } else if (c == 0x2b) {
        return 62;
      } else if (c == 0x2f) {
        return 63;
      } else {
        throw 'c:' + c;
      }
    };

    return _this;
  };

  //---------------------------------------------------------------------
  // gifImage (B/W)
  //---------------------------------------------------------------------

  var gifImage = function(width, height) {

    var _width = width;
    var _height = height;
    var _data = new Array(width * height);

    var _this = {};

    _this.setPixel = function(x, y, pixel) {
      _data[y * _width + x] = pixel;
    };

    _this.write = function(out) {

      //---------------------------------
      // GIF Signature

      out.writeString('GIF87a');

      //---------------------------------
      // Screen Descriptor

      out.writeShort(_width);
      out.writeShort(_height);

      out.writeByte(0x80); // 2bit
      out.writeByte(0);
      out.writeByte(0);

      //---------------------------------
      // Global Color Map

      // black
      out.writeByte(0x00);
      out.writeByte(0x00);
      out.writeByte(0x00);

      // white
      out.writeByte(0xff);
      out.writeByte(0xff);
      out.writeByte(0xff);

      //---------------------------------
      // Image Descriptor

      out.writeString(',');
      out.writeShort(0);
      out.writeShort(0);
      out.writeShort(_width);
      out.writeShort(_height);
      out.writeByte(0);

      //---------------------------------
      // Local Color Map

      //---------------------------------
      // Raster Data

      var lzwMinCodeSize = 2;
      var raster = getLZWRaster(lzwMinCodeSize);

      out.writeByte(lzwMinCodeSize);

      var offset = 0;

      while (raster.length - offset > 255) {
        out.writeByte(255);
        out.writeBytes(raster, offset, 255);
        offset += 255;
      }

      out.writeByte(raster.length - offset);
      out.writeBytes(raster, offset, raster.length - offset);
      out.writeByte(0x00);

      //---------------------------------
      // GIF Terminator
      out.writeString(';');
    };

    var bitOutputStream = function(out) {

      var _out = out;
      var _bitLength = 0;
      var _bitBuffer = 0;

      var _this = {};

      _this.write = function(data, length) {

        if ( (data >>> length) != 0) {
          throw 'length over';
        }

        while (_bitLength + length >= 8) {
          _out.writeByte(0xff & ( (data << _bitLength) | _bitBuffer) );
          length -= (8 - _bitLength);
          data >>>= (8 - _bitLength);
          _bitBuffer = 0;
          _bitLength = 0;
        }

        _bitBuffer = (data << _bitLength) | _bitBuffer;
        _bitLength = _bitLength + length;
      };

      _this.flush = function() {
        if (_bitLength > 0) {
          _out.writeByte(_bitBuffer);
        }
      };

      return _this;
    };

    var getLZWRaster = function(lzwMinCodeSize) {

      var clearCode = 1 << lzwMinCodeSize;
      var endCode = (1 << lzwMinCodeSize) + 1;
      var bitLength = lzwMinCodeSize + 1;

      // Setup LZWTable
      var table = lzwTable();

      for (var i = 0; i < clearCode; i += 1) {
        table.add(String.fromCharCode(i) );
      }
      table.add(String.fromCharCode(clearCode) );
      table.add(String.fromCharCode(endCode) );

      var byteOut = byteArrayOutputStream();
      var bitOut = bitOutputStream(byteOut);

      // clear code
      bitOut.write(clearCode, bitLength);

      var dataIndex = 0;

      var s = String.fromCharCode(_data[dataIndex]);
      dataIndex += 1;

      while (dataIndex < _data.length) {

        var c = String.fromCharCode(_data[dataIndex]);
        dataIndex += 1;

        if (table.contains(s + c) ) {

          s = s + c;

        } else {

          bitOut.write(table.indexOf(s), bitLength);

          if (table.size() < 0xfff) {

            if (table.size() == (1 << bitLength) ) {
              bitLength += 1;
            }

            table.add(s + c);
          }

          s = c;
        }
      }

      bitOut.write(table.indexOf(s), bitLength);

      // end code
      bitOut.write(endCode, bitLength);

      bitOut.flush();

      return byteOut.toByteArray();
    };

    var lzwTable = function() {

      var _map = {};
      var _size = 0;

      var _this = {};

      _this.add = function(key) {
        if (_this.contains(key) ) {
          throw 'dup key:' + key;
        }
        _map[key] = _size;
        _size += 1;
      };

      _this.size = function() {
        return _size;
      };

      _this.indexOf = function(key) {
        return _map[key];
      };

      _this.contains = function(key) {
        return typeof _map[key] != 'undefined';
      };

      return _this;
    };

    return _this;
  };

  var createDataURL = function(width, height, getPixel) {
    var gif = gifImage(width, height);
    for (var y = 0; y < height; y += 1) {
      for (var x = 0; x < width; x += 1) {
        gif.setPixel(x, y, getPixel(x, y) );
      }
    }

    var b = byteArrayOutputStream();
    gif.write(b);

    var base64 = base64EncodeOutputStream();
    var bytes = b.toByteArray();
    for (var i = 0; i < bytes.length; i += 1) {
      base64.writeByte(bytes[i]);
    }
    base64.flush();

    return 'data:image/gif;base64,' + base64;
  };

  //---------------------------------------------------------------------
  // returns qrcode function.

  return qrcode;
}();

// multibyte support
!function() {

  qrcode.stringToBytesFuncs['UTF-8'] = function(s) {
    // http://stackoverflow.com/questions/18729405/how-to-convert-utf8-string-to-byte-array
    function toUTF8Array(str) {
      var utf8 = [];
      for (var i=0; i < str.length; i++) {
        var charcode = str.charCodeAt(i);
        if (charcode < 0x80) utf8.push(charcode);
        else if (charcode < 0x800) {
          utf8.push(0xc0 | (charcode >> 6),
              0x80 | (charcode & 0x3f));
        }
        else if (charcode < 0xd800 || charcode >= 0xe000) {
          utf8.push(0xe0 | (charcode >> 12),
              0x80 | ((charcode>>6) & 0x3f),
              0x80 | (charcode & 0x3f));
        }
        // surrogate pair
        else {
          i++;
          // UTF-16 encodes 0x10000-0x10FFFF by
          // subtracting 0x10000 and splitting the
          // 20 bits of 0x0-0xFFFFF into two halves
          charcode = 0x10000 + (((charcode & 0x3ff)<<10)
            | (str.charCodeAt(i) & 0x3ff));
          utf8.push(0xf0 | (charcode >>18),
              0x80 | ((charcode>>12) & 0x3f),
              0x80 | ((charcode>>6) & 0x3f),
              0x80 | (charcode & 0x3f));
        }
      }
      return utf8;
    }
    return toUTF8Array(s);
  };

}();

(function (factory) {
  if (typeof define === 'function' && define.amd) {
      define([], factory);
  } else if (typeof exports === 'object') {
      module.exports = factory();
  }
}(function () {
    return qrcode;
}));

</script><script>
const DATA=__DATA__, BASE="__BASE__";
const COLORS=[["#1d4ed8","#e3ecfd"],["#9333ea","#f3e8fd"],["#dc2626","#fde8e8"],["#059669","#e0f5ec"],["#ea580c","#fdeee3"],["#0891b2","#e0f4f9"],["#db2777","#fce7f3"],["#65a30d","#ecfccb"],["#7c3aed","#ede9fe"],["#b45309","#fef3c7"],["#0f766e","#ccfbf1"],["#be123c","#ffe4e6"],["#4d7c0f","#f7fee7"],["#1e40af","#dbeafe"]];
let sel=new Set([0]), view="month", mode="cal", cur=new Date(2027,0,1), nbaOpen=false, catOpen={};
try{const sv=JSON.parse(localStorage.getItem("l23-sel"));if(Array.isArray(sv))sel=new Set(sv.filter(i=>i>=0&&i<DATA.length));
const vv=localStorage.getItem("l23-view");if(["week","month","year"].includes(vv)){view=vv;document.querySelectorAll(".views button").forEach(x=>x.classList.toggle("on",x.dataset.v===view))}
const mv=localStorage.getItem("l23-mode");if(["cal","tl"].includes(mv))mode=mv;
const cv=JSON.parse(localStorage.getItem("l23-cats"));if(cv&&typeof cv==="object")catOpen=cv}catch(e){}
const STR={
zh:{star:"Star",side:"主题",close:"关闭",scan:"扫码在手机上订阅",search:"搜索事件…",tagline:"免费主题日历",legend:"灰字 = 预计日期，官宣后自动修正",allSub:"全部主题",empty:"没有选中任何主题，勾选左侧主题即可预览",tlEmpty:"接下来没有事件了，换个主题看看",cal:"日历",tl:"时间线",today:"今天",week:"周",month:"月",year:"年",sub:"订阅",apple:"Apple 日历订阅",google:"Google 日历订阅",outlook:"Outlook 订阅",copy:"复制订阅链接",copied:"订阅链接已复制，去粘贴到你的日历里面去",prompt:"复制这个订阅链接，粘贴到你的日历里：",allday:"全天",local:"（你的本地时间）",expected:"预计 · ",more:n=>"还有 "+n+" 条",events:n=>n+" 条事件",expTag:"预计窗口",confTag:"日期已定",source:"官方来源",cats:{"财经":"财经","体育":"体育","娱乐":"娱乐"},nbaAll:"NBA 全集",title:"Lambda23 Calendar · 主题订阅日历",locale:"zh-CN"},
en:{star:"Star",side:"Topics",close:"Close",scan:"Scan to subscribe on your phone",search:"Search events…",tagline:"Free topic calendars",legend:"Gray = expected date, corrected when announced",allSub:"All Topics",empty:"No topics selected — tick topics on the left to preview",tlEmpty:"No upcoming events — try another topic",cal:"Calendar",tl:"Timeline",today:"Today",week:"Week",month:"Month",year:"Year",sub:"Subscribe",apple:"Subscribe in Apple Calendar",google:"Subscribe in Google Calendar",outlook:"Subscribe in Outlook",copy:"Copy subscription link",copied:"Link copied — paste it into your calendar app",prompt:"Copy this subscription link into your calendar:",allday:"All day",local:" (your local time)",expected:"Expected · ",more:n=>"+"+n+" more",events:n=>n+" events",expTag:"Expected window",confTag:"Confirmed",source:"Official source",cats:{"财经":"Finance","体育":"Sports","娱乐":"Entertainment"},nbaAll:"NBA All",title:"Lambda23 Calendar · Topic Calendars",locale:"en-US"},
ja:{star:"スター",side:"テーマ",close:"閉じる",scan:"スマホでスキャンして購読",search:"イベント検索…",tagline:"無料テーマカレンダー",legend:"グレー = 予定日、正式発表後に自動修正",allSub:"全テーマ",empty:"テーマが選択されていません。左で選んでください",tlEmpty:"今後のイベントはありません。別のテーマをお試しください",cal:"カレンダー",tl:"タイムライン",today:"今日",week:"週",month:"月",year:"年",sub:"購読",apple:"Appleカレンダーで購読",google:"Googleカレンダーで購読",outlook:"Outlookで購読",copy:"購読リンクをコピー",copied:"リンクをコピーしました。カレンダーに貼り付けてください",prompt:"この購読リンクをカレンダーに貼り付けてください：",allday:"終日",local:"（あなたの現地時間）",expected:"予定 · ",more:n=>"他 "+n+" 件",events:n=>n+" 件",expTag:"予定",confTag:"確定",source:"公式ソース",cats:{"财经":"金融","体育":"スポーツ","娱乐":"エンタメ"},nbaAll:"NBA 全試合",title:"Lambda23 Calendar · テーマ別カレンダー",locale:"ja-JP"},
tw:{star:"Star",side:"主題",close:"關閉",scan:"掃碼在手機上訂閱",search:"搜尋事件…",tagline:"免費主題日曆",legend:"灰字 = 預計日期，官宣後自動修正",allSub:"全部主題",empty:"沒有選中任何主題，勾選左側主題即可預覽",tlEmpty:"接下來沒有事件了，換個主題看看",cal:"日曆",tl:"時間線",today:"今天",week:"週",month:"月",year:"年",sub:"訂閱",apple:"Apple 行事曆訂閱",google:"Google 日曆訂閱",outlook:"Outlook 訂閱",copy:"複製訂閱連結",copied:"訂閱連結已複製，去貼到你的行事曆裡面去",prompt:"複製這個訂閱連結，貼到你的行事曆裡：",allday:"全天",local:"（你的本地時間）",expected:"預計 · ",more:n=>"還有 "+n+" 條",events:n=>n+" 條事件",expTag:"預計窗口",confTag:"日期已定",source:"官方來源",cats:{"财经":"財經","体育":"體育","娱乐":"娛樂"},nbaAll:"NBA 全集",title:"Lambda23 Calendar · 主題訂閱日曆",locale:"zh-TW"},es:{star:"Star",side:"Temas",close:"Cerrar",scan:"Escanea para suscribirte en el móvil",search:"Buscar eventos…",tagline:"Calendarios temáticos gratuitos",legend:"Gris = fecha prevista, se corrige al anunciarse",allSub:"Todos los temas",empty:"Sin temas seleccionados: marca temas a la izquierda",tlEmpty:"Sin eventos próximos: prueba otro tema",cal:"Calendario",tl:"Cronología",today:"Hoy",week:"Semana",month:"Mes",year:"Año",sub:"Suscribirse",apple:"Suscribirse en Apple Calendar",google:"Suscribirse en Google Calendar",outlook:"Suscribirse en Outlook",copy:"Copiar enlace de suscripción",copied:"Enlace copiado: pégalo en tu calendario",prompt:"Copia este enlace de suscripción en tu calendario:",allday:"Todo el día",local:" (tu hora local)",expected:"Previsto · ",more:n=>"+"+n+" más",events:n=>n+" eventos",expTag:"Fecha prevista",confTag:"Confirmado",source:"Fuente oficial",cats:{"财经":"Finanzas","体育":"Deportes","娱乐":"Entretenimiento"},nbaAll:"NBA Todo",title:"Lambda23 Calendar · Calendarios por tema",locale:"es-ES"}};
let LANG=(()=>{try{const v=localStorage.getItem("l23-lang");return["zh","tw","en","ja","es"].includes(v)?v:null}catch(e){return null}})()||(()=>{const l=(navigator.language||"en").toLowerCase();if(l.startsWith("zh-tw")||l.startsWith("zh-hk")||l.startsWith("zh-mo")||l.includes("hant"))return"tw";if(l.startsWith("zh"))return"zh";if(l.startsWith("ja"))return"ja";if(l.startsWith("es"))return"es";return"en"})();
const T=()=>STR[LANG];
const cName=c=>LANG==="zh"?c.name:(c["name_"+LANG]||c.name);
const eTitle=e=>LANG==="zh"?e.title:(e["title_"+LANG]||e.title);
const eNote=e=>LANG==="zh"?e.note:(e["note_"+LANG]||e.note);
const eBrief=e=>LANG==="zh"?e.brief:(e["brief_"+LANG]||e.brief);
function applyLang(){
 document.documentElement.lang=T().locale;document.title=T().title;
 $("#todayBtn").textContent=T().today;
 document.querySelectorAll(".views button").forEach(b=>b.textContent=T()[b.dataset.v]);
 document.querySelectorAll(".mode button").forEach(b=>{b.textContent=T()[b.dataset.m];b.classList.toggle("on",b.dataset.m===mode)});
 document.querySelector(".views").style.display=mode==="tl"?"none":"";document.querySelector(".nav").style.display=mode==="tl"?"none":"";
 document.querySelectorAll(".langrow button").forEach(b=>b.classList.toggle("on",b.dataset.lang===LANG));$("#starTxt").textContent=T().star;
 $("#search").placeholder=T().search;$("#sideBtn").setAttribute("aria-label",T().side);$("#sideBtn").title=T().side;$("#drawerClose").setAttribute("aria-label",T().close);$("#sidebar").setAttribute("aria-label",T().side);syncDrawerAria();renderChannels();render();if(lastDetail)showDetail(lastDetail);
}
document.querySelectorAll(".langrow button").forEach(b=>b.onclick=()=>{LANG=b.dataset.lang;try{localStorage.setItem("l23-lang",LANG)}catch(e){}applyLang()});
const $=s=>document.querySelector(s), pad=n=>String(n).padStart(2,"0");
const fmt=d=>d.getFullYear()+"-"+pad(d.getMonth()+1)+"-"+pad(d.getDate());
function evOn(day){const s=fmt(day);let out=[];DATA.forEach((c,i)=>{if(sel.has(i))c.events.forEach(e=>{const span=e.end?(new Date(e.end)-new Date(e.date))/864e5:0;const hit=span>7?s===e.date:(e.date<=s&&s<=(e.end||e.date));if(hit)out.push({...e,ci:i})})});const seen=new Set();return out.filter(e=>{const p=e.title.replace(" vs ","|").replace(" @ ","|").split("|");const k=(p.length===2&&e.dt)?e.dt+"|"+p.slice().sort().join("|"):e.title+"|"+e.date;if(seen.has(k))return false;seen.add(k);return true}).sort((a,b)=>a.date<b.date?-1:1)}
function timeStr(e){if(!e.dt)return T().allday;return new Date(e.dt).toLocaleString(T().locale,{month:"numeric",day:"numeric",hour:"2-digit",minute:"2-digit",hour12:false})+T().local}
let toastTimer;function toast(msg){const t=$("#toast");t.textContent=msg;t.className="show";clearTimeout(toastTimer);toastTimer=setTimeout(()=>t.className="",2600)}
function subMenu(b,slug,name){
  document.querySelectorAll(".submenu").forEach(m=>m.remove());
  const suf={zh:"",tw:".zh-TW",en:".en",ja:".ja",es:".es"}[LANG];const url=BASE+"/"+slug+suf+".ics",webcal=url.replace("https://","webcal://");
  const m=document.createElement("div");m.className="submenu";
  m.innerHTML=`<a href="${webcal}">${T().apple}</a>
   <a target="_blank" rel="noopener" href="https://calendar.google.com/calendar/render?cid=${encodeURIComponent(webcal)}">${T().google}</a>
   <a target="_blank" rel="noopener" href="https://outlook.live.com/calendar/0/addfromweb/?url=${encodeURIComponent(url)}&name=${encodeURIComponent("Lambda23 Calendar · "+name)}">${T().outlook}</a>
   <button type="button">${T().copy}</button>
   <div class="qrbox"><div id="qrimg"></div><span>${T().scan}</span></div>`;
  document.body.appendChild(m);
 try{const q=qrcode(0,"M");q.addData(url);q.make();m.querySelector("#qrimg").innerHTML=q.createSvgTag({cellSize:3,margin:6,scalable:true})}catch(e){}
  const r=b.getBoundingClientRect();
  m.style.left=Math.max(8,Math.min(r.left,innerWidth-230))+"px";const mh=m.offsetHeight;m.style.top=(r.bottom+6+mh>innerHeight?Math.max(8,r.top-mh-6):r.bottom+6)+"px";
  m.querySelector("button").onclick=async()=>{m.remove();
   try{await navigator.clipboard.writeText(url);toast(T().copied)}
   catch(e){prompt(T().prompt,url)}};
  setTimeout(()=>document.addEventListener("click",()=>m.remove(),{once:true}),0);
}
function chRow(c,i){
 return `<div class="ch ${sel.has(i)?'':'off'}" style="--c:${COLORS[i%COLORS.length][0]}">
 <label class="pick"><input type="checkbox" data-i="${i}" ${sel.has(i)?'checked':''}><b>${cName(c)}</b></label>
 <span class="acts"><button data-sub="${c.slug}" data-name="${cName(c)}">${T().sub}</button></span></div>`;
}
function renderChannels(){
 let html="",i=0;
 while(i<DATA.length){
  const c=DATA[i],cat=c.cat||"";
  const cs={"财经":"finance-all","体育":"sports-all","娱乐":"entertainment-all"}[cat];
  const open=catOpen[cat]!==false;
  html+=`<div class="catcard"><div class="cathead ${open?'':'closed'}" data-cat="${cat}" tabindex="0" role="button" aria-expanded="${open}"><span><span class="chev">▼</span>${T().cats[cat]||cat}</span><button data-sub="${cs}" data-name="${T().cats[cat]||cat}">${T().sub}</button></div>`;
  let j=i;const rows=[];
  while(j<DATA.length&&(DATA[j].cat||"")===cat){
   if(DATA[j].group){
    const kids=[];let k=j;
    while(k<DATA.length&&DATA[k].group===DATA[j].group){kids.push(k);k++}
    rows.push(`<div class="grp ${nbaOpen?'open':''}"><button class="tog" id="grpTog" aria-expanded="${nbaOpen}"><span class="chev">▶</span><b>${DATA[j].group}</b></button><span class="acts"><button data-sub="nba-all" data-name="${T().nbaAll}">${T().sub}</button></span></div>`+(nbaOpen?`<div class="kids">`+kids.map(x=>chRow(DATA[x],x)).join("")+"</div>":""));
    j=k;continue;
   }
   rows.push(chRow(DATA[j],j));j++;
  }
  if(open)html+=rows.join("");html+="</div>";
  i=j;
 }
 html+=`<div class="catcard"><div class="cathead all"><span>${T().allSub}</span><button data-sub="all" data-name="${T().allSub}">${T().sub}</button></div></div>`;
 $("#channels").innerHTML=html;
 document.querySelectorAll(".cathead[data-cat]").forEach(el=>{const tog=()=>{const c=el.dataset.cat;catOpen[c]=catOpen[c]===false?true:false;try{localStorage.setItem("l23-cats",JSON.stringify(catOpen))}catch(e){}renderChannels();const n=document.querySelector(`.cathead[data-cat="${c}"]`);if(n)n.focus()};
 el.onclick=ev=>{if(ev.target.closest("[data-sub]"))return;tog()};
 el.onkeydown=ev=>{if(ev.target.closest("[data-sub]"))return;if(ev.key==="Enter"||ev.key===" "){ev.preventDefault();tog()}}});
 const tog=$("#grpTog");if(tog)tog.onclick=()=>{nbaOpen=!nbaOpen;renderChannels()};
 document.querySelectorAll(".ch input").forEach(b=>b.onchange=()=>{b.checked?sel.add(+b.dataset.i):sel.delete(+b.dataset.i);try{localStorage.setItem("l23-sel",JSON.stringify([...sel]))}catch(e){}renderChannels();render()});
 document.querySelectorAll("[data-sub]").forEach(b=>b.onclick=ev=>{ev.stopPropagation();subMenu(b,b.dataset.sub,b.dataset.name)});
}
document.querySelectorAll(".views button").forEach(b=>b.onclick=()=>{view=b.dataset.v;try{localStorage.setItem("l23-view",view)}catch(e){}document.querySelectorAll(".views button").forEach(x=>x.classList.toggle("on",x===b));render()});
document.querySelectorAll(".mode button").forEach(b=>b.onclick=()=>{mode=b.dataset.m;try{localStorage.setItem("l23-mode",mode)}catch(e){}document.querySelectorAll(".mode button").forEach(x=>x.classList.toggle("on",x===b));document.querySelector(".views").style.display=mode==="tl"?"none":"";document.querySelector(".nav").style.display=mode==="tl"?"none":"";render()});
$("#prev").onclick=()=>move(-1);$("#next").onclick=()=>move(1);
$("#todayBtn").onclick=()=>{cur=new Date();if(cur.getFullYear()<2027)cur=new Date(2027,0,1);render()};
function move(n){if(view==="month")cur=new Date(cur.getFullYear(),cur.getMonth()+n,1);
 else if(view==="week")cur=new Date(cur.getFullYear(),cur.getMonth(),cur.getDate()+7*n);
 else cur=new Date(cur.getFullYear()+n,cur.getMonth(),1);render()}
function cellHTML(day,dim,limit){
 const evs=evOn(day),today=fmt(day)===fmt(new Date());
 let h=`<div class="cell ${dim?'dim':''} ${today?'today':''}"><div class="d">${day.getDate()}</div>`;
 evs.slice(0,limit).forEach(e=>{const c=COLORS[e.ci%COLORS.length];h+=`<button class="ev ${e.status==='expected'?'exp':''}" style="--fg:${c[0]};--bg2:${c[1]}" data-t="${encodeURIComponent(e.title)}" data-d="${e.date}" data-ci="${e.ci}">${e.status==='expected'?T().expected:''}${eTitle(e)}</button>`});
 if(evs.length>limit)h+=`<button class="more" data-day="${fmt(day)}">${T().more(evs.length-limit)}</button>`;
 return h+"</div>"}
let lastDetail=null;
function showDetail(e){lastDetail=e;const d=$("#detail");d.className="detail show";
 d.innerHTML=`<h3>${eTitle(e)}</h3><div class="meta">${e.date}${e.end&&e.end!==e.date?" – "+e.end:""} · ${timeStr(e)} <span class="tag ${e.status==='expected'?'exp':''}">${e.status==='expected'?T().expTag:T().confTag}</span></div><p>${eNote(e)}</p>${eBrief(e)?`<p>${eBrief(e)}</p>`:""}${e.src?`<p><a href="${e.src}" target="_blank" rel="noopener">${T().source}</a></p>`:""}`}
function showDay(ds){const day=new Date(ds+"T12:00:00"),evs=evOn(day),d=$("#detail");lastDetail=null;d.className="detail show";
 d.innerHTML=`<h3>${day.toLocaleDateString(T().locale,{month:"long",day:"numeric",weekday:"short"})}</h3>`+evs.map(e=>{const c=COLORS[e.ci%COLORS.length];return `<button class="ev ${e.status==='expected'?'exp':''}" style="--fg:${c[0]};--bg2:${c[1]};white-space:normal;font-size:13.5px" data-t="${encodeURIComponent(e.title)}" data-d="${e.date}" data-ci="${e.ci}">${e.status==='expected'?T().expected:''}${eTitle(e)}</button>`}).join("");
 bindEv();d.scrollIntoView({behavior:"smooth",block:"nearest"})}
function bindEv(){document.querySelectorAll(".more").forEach(b=>b.onclick=()=>showDay(b.dataset.day));
 document.querySelectorAll(".ev").forEach(b=>b.onclick=()=>{
 const e=DATA[+b.dataset.ci].events.find(x=>x.title===decodeURIComponent(b.dataset.t)&&x.date===b.dataset.d);if(!e)return;showDetail(e);
 $("#detail").scrollIntoView({behavior:"smooth",block:"nearest"})})}
function render(){
 const y=cur.getFullYear(),m=cur.getMonth(),cal=$("#cal");
 if(!sel.size){$("#title").textContent=T()[mode];cal.innerHTML=`<div class="empty">${T().empty}</div>`;return}
 if(mode==="tl"){
  $("#title").textContent=T().tl;
  const today=new Date();today.setHours(0,0,0,0);
  const start=today.getFullYear()<2027?new Date(2027,0,1):today;
  const byDay=new Map();
  for(let d=new Date(start);d<new Date(2028,0,1);d.setDate(d.getDate()+1)){
   const evs=evOn(d);if(evs.length)byDay.set(fmt(d),evs);
  }
  let h='<div class="tl">',lastM="";
  for(const [ds,evs] of byDay){
   const day=new Date(ds+"T12:00:00"),mk=ds.slice(0,7);
   if(mk!==lastM){lastM=mk;h+=`<h3>${day.toLocaleDateString(T().locale,{year:"numeric",month:"long"})}</h3>`}
   h+=`<div class="tlday ${ds===fmt(new Date())?'today':''}"><div class="dn">${day.getDate()}</div><div class="dw">${day.toLocaleDateString(T().locale,{month:"short",weekday:"short"})}</div><div class="its">`
    +evs.map(e=>{const c=COLORS[e.ci%COLORS.length];return `<button class="ev ${e.status==='expected'?'exp':''}" style="--fg:${c[0]}" data-t="${encodeURIComponent(e.title)}" data-d="${e.date}" data-ci="${e.ci}">${e.status==='expected'?T().expected:''}${eTitle(e)}</button>`}).join("")
    +"</div></div>";
  }
  cal.innerHTML=(byDay.size?h+`</div>`:`<div class="empty">${T().tlEmpty}</div>`)+`<p class="legend">${T().legend}</p>`;
  bindEv();return;
 }
 if(view==="month"){
  $("#title").textContent=new Date(y,m,1).toLocaleDateString(T().locale,{year:"numeric",month:"long"});
  const first=new Date(y,m,1),start=new Date(y,m,1-((first.getDay()+6)%7));
  let h='<div class="grid">'+[1,2,3,4,5,6,0].map(d=>`<div class="dow">${new Date(2027,0,3+d).toLocaleDateString(T().locale,{weekday:"short"})}</div>`).join("");
  for(let i=0;i<42;i++){const d=new Date(start.getFullYear(),start.getMonth(),start.getDate()+i);h+=cellHTML(d,d.getMonth()!==m,3)}
  cal.innerHTML=h+"</div>";
 }else if(view==="week"){
  const monday=new Date(y,m,cur.getDate()-((cur.getDay()+6)%7));
  const sunday=new Date(monday.getFullYear(),monday.getMonth(),monday.getDate()+6);
  const fd=d=>d.toLocaleDateString(T().locale,{month:"short",day:"numeric"});
  $("#title").textContent=fd(monday)+" – "+fd(sunday);
  let h='<div class="grid week">'+[1,2,3,4,5,6,0].map(d=>`<div class="dow">${new Date(2027,0,3+d).toLocaleDateString(T().locale,{weekday:"short"})}</div>`).join("");
  for(let i=0;i<7;i++){const d=new Date(monday.getFullYear(),monday.getMonth(),monday.getDate()+i);h+=cellHTML(d,false,99)}
  cal.innerHTML=h+"</div>";
 }else{
  $("#title").textContent=LANG==="en"||LANG==="es"?String(y):y+(LANG==="ja"?"年":" 年");
  let h='<div class="year">';
  for(let mm=0;mm<12;mm++){
   const first=new Date(y,mm,1),days=new Date(y,mm+1,0).getDate(),off=(first.getDay()+6)%7;
   const cnt=DATA.reduce((n,c,i)=>sel.has(i)?n+c.events.filter(e=>e.date.startsWith(y+"-"+pad(mm+1))).length:n,0);
   h+=`<div class="ym" data-m="${mm}"><h3>${new Date(y,mm,1).toLocaleDateString(T().locale,{month:"long"})}</h3><div class="mg">`+"<span></span>".repeat(off);
   for(let d=1;d<=days;d++){const day=new Date(y,mm,d),evs=evOn(day);
   const dots=[...new Set(evs.map(e=>e.ci))].slice(0,4).map(ci=>`<i style="background:${COLORS[ci%COLORS.length][0]}"></i>`).join("");
   h+=`<span class="md ${evs.length?'has':''}">${d}<span class="dots">${dots}</span></span>`}
   h+=`</div><div class="cnt">${T().events(cnt)}</div></div>`}
  cal.innerHTML=h+"</div>";
  document.querySelectorAll(".ym").forEach(el=>el.onclick=()=>{cur=new Date(y,+el.dataset.m,1);view="month";
   document.querySelectorAll(".views button").forEach(x=>x.classList.toggle("on",x.dataset.v==="month"));render()});
 }
 cal.innerHTML+=`<p class="legend">${T().legend}</p>`;
 bindEv();
}
const layoutEl=()=>document.querySelector(".layout");
function syncDrawerAria(){const open=layoutEl().classList.contains("chan-open"),sb=$("#sidebar");
 if(innerWidth<=860){$("#sideBtn").setAttribute("aria-expanded",String(open));sb.setAttribute("aria-hidden",String(!open));sb.inert=!open}
 else{$("#sideBtn").setAttribute("aria-expanded",String(!layoutEl().classList.contains("side-off")));sb.removeAttribute("aria-hidden");sb.inert=false}}
function setDrawer(open,focusBack){layoutEl().classList.toggle("chan-open",open);
 document.body.classList.toggle("drawer-lock",open&&innerWidth<=860);syncDrawerAria();
 if(open)$("#drawerClose").focus();else if(focusBack)$("#sideBtn").focus()}
$("#sideBtn").onclick=()=>{if(innerWidth<=860)setDrawer(!layoutEl().classList.contains("chan-open"));
 else{layoutEl().classList.toggle("side-off");syncDrawerAria()}};
$("#backdrop").onclick=()=>setDrawer(false,true);
$("#drawerClose").onclick=()=>setDrawer(false,true);
addEventListener("resize",()=>{if(innerWidth>860&&layoutEl().classList.contains("chan-open"))setDrawer(false);else syncDrawerAria()});
$("#search").addEventListener("input",ev=>{
 const q=ev.target.value.trim().toLowerCase(),box=$("#sres");
 if(q.length<1){box.style.display="none";return}
 const hits=[],seen=new Set();
 DATA.forEach((c,i)=>c.events.forEach(e=>{if(!eTitle(e).toLowerCase().includes(q))return;
  const p=e.title.replace(" vs ","|").replace(" @ ","|").split("|");
  const k=(p.length===2&&e.dt)?e.dt+"|"+p.slice().sort().join("|"):e.title+"|"+e.date;
  if(seen.has(k))return;seen.add(k);hits.push({...e,ci:i})}));
 hits.sort((a,b)=>a.date<b.date?-1:1);
 box.innerHTML=hits.slice(0,8).map(e=>`<button data-t="${encodeURIComponent(e.title)}" data-d="${e.date}" data-ci="${e.ci}"><span class="sd">${e.date}</span>${eTitle(e)}</button>`).join("");
 box.style.display=hits.length?"block":"none";
 box.querySelectorAll("button").forEach(b=>b.onclick=()=>{
  const e=DATA[+b.dataset.ci].events.find(x=>x.title===decodeURIComponent(b.dataset.t)&&x.date===b.dataset.d);
  box.style.display="none";if(!e)return;
  sel.add(+b.dataset.ci);try{localStorage.setItem("l23-sel",JSON.stringify([...sel]))}catch(err){}cur=new Date(e.date+"T12:00:00");view="month";mode="cal";try{localStorage.setItem("l23-mode","cal");localStorage.setItem("l23-view","month")}catch(err){}document.querySelectorAll(".mode button").forEach(x=>x.classList.toggle("on",x.dataset.m==="cal"));document.querySelector(".views").style.display="";document.querySelector(".nav").style.display="";
  document.querySelectorAll(".views button").forEach(x=>x.classList.toggle("on",x.dataset.v==="month"));
  renderChannels();render();showDetail(e);$("#detail").scrollIntoView({behavior:"smooth",block:"nearest"})});
});
document.addEventListener("click",ev=>{if(!ev.target.closest(".searchbox"))$("#sres").style.display="none";
 if(!ev.target.closest(".submenu")&&!ev.target.closest("[data-sub]"))document.querySelectorAll(".submenu").forEach(m=>m.remove())});
document.addEventListener("keydown",ev=>{if(ev.key==="Escape"){if(layoutEl().classList.contains("chan-open")){setDrawer(false,true);return}document.querySelectorAll(".submenu").forEach(m=>m.remove());$("#sres").style.display="none"}});
applyLang();
</script></body></html>
"""
