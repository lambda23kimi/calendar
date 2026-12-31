PAGE_TEMPLATE = r"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Lambda23 Calendar · 主题订阅日历</title>
<meta name="description" content="Lambda23 Calendar: free subscription calendars for finance, sports and entertainment — NBA, F1, Champions League, central bank decisions and economic data. English / 繁體中文 / 简体中文 / 日本語 / Español.">
<link rel="icon" href="avatar.png"><link rel="canonical" href="https://lambda23kimi.github.io/calendar/">
<meta property="og:type" content="website"><meta property="og:title" content="Lambda23 Calendar · Topic Calendars">
<meta property="og:description" content="Free subscription calendars: central banks, macro data, NBA, F1, Champions League, game releases. Subscribe once, dates update automatically. 5 languages.">
<meta property="og:image" content="https://lambda23kimi.github.io/calendar/avatar.png"><meta property="og:url" content="https://lambda23kimi.github.io/calendar/">
<meta name="twitter:card" content="summary">
<style>
:root{--bg:#f8fafc;--panel:#fff;--ink:#0f172a;--mut:#475569;--mut2:#64748b;--faint:#94a3b8;--line:#e2e8f0;--acc:#2563eb;--accsoft:#eff6ff;--hover:#eef2f7}
@media(prefers-color-scheme:dark){:root{--bg:#0f172a;--panel:#1e293b;--ink:#f8fafc;--mut:#cbd5e1;--mut2:#94a3b8;--faint:#64748b;--line:#334155;--acc:#60a5fa;--accsoft:#1e3a5f;--hover:#273549}}
:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
@media(prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font-family:-apple-system,"SF Pro Text","PingFang SC","Microsoft YaHei",sans-serif;-webkit-font-smoothing:antialiased}
a{color:var(--acc);text-decoration:none}button{font:inherit;cursor:pointer;background:none;border:0;color:inherit}
.layout{display:flex;min-height:100vh;max-width:1440px;margin:0 auto}
aside{width:296px;flex:none;padding:26px 20px;border-right:1px solid var(--line);position:sticky;top:0;height:100vh;overflow:auto}
.brandrow{display:flex;color:var(--ink);align-items:center;gap:11px;font-size:15px;font-weight:700;letter-spacing:.02em}.brandrow img{width:30px;height:30px;border-radius:50%;border:1px solid var(--line)}
h1{font-size:29px;line-height:1.28;font-weight:700;letter-spacing:-.01em;margin:14px 0 10px}
.sub{color:var(--mut);font-size:13.5px;line-height:1.75;margin:0 0 34px}
.lbl{font-size:11px;font-weight:700;letter-spacing:.18em;color:var(--mut);margin:0 0 8px}
.ch{display:flex;align-items:center;gap:8px;text-align:left;padding:7px 8px;margin:1px -8px;border-radius:10px;transition:background .15s}
.ch:hover{background:var(--hover)}


.ch b{font-size:14.5px;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ch .n{margin-left:auto;color:var(--mut);font-size:12px;font-variant-numeric:tabular-nums}
.ch .pick{display:flex;align-items:center;gap:9px;cursor:pointer;flex:1;min-width:0;padding:2px 0}.ch input{appearance:none;width:20px;height:20px;margin:0;flex:none;border:1.5px solid var(--faint);border-radius:6px;background:var(--panel);cursor:pointer;position:relative;transition:background-color .12s,border-color .12s}
.ch input:checked{background:var(--c);border-color:var(--c)}
.ch input:checked{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 12 12'%3E%3Cpath d='M2.5 6.5l2.5 2.5 4.5-5.5' fill='none' stroke='white' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E");background-size:12px;background-position:center;background-repeat:no-repeat}
.ch input:focus-visible{outline:2px solid var(--c);outline-offset:2px}
.ch .acts{margin-left:auto;display:flex}
.ch .acts a,.ch .acts button{font-size:12px;color:var(--mut);padding:6px 11px;white-space:nowrap;border-radius:999px;border:1px solid var(--line);background:var(--panel)}
.ch .acts a:hover,.ch .acts button:hover{background:var(--hover);color:var(--ink)}
.ch.off b{color:var(--faint)}
.desc{color:var(--mut);font-size:13px;line-height:1.75;margin:20px 0 0;min-height:44px}
.subrow{display:flex;gap:8px;margin-top:18px}
.btn{flex:1;text-align:center;background:var(--ink);color:#fff;padding:12px;border-radius:999px;font-weight:600;font-size:14px;transition:background .15s}
.btn:hover{background:#1d4fd1}
.ghost{border:1px solid var(--line);background:var(--panel);padding:12px 16px;border-radius:999px;font-size:14px;color:var(--mut)}
.note{color:var(--mut2);font-size:12px;line-height:1.85;margin-top:30px}
main{flex:1;padding:24px 28px 40px;min-width:0}
#sideBtn{width:38px;height:38px;border-radius:9px;border:1px solid var(--line);background:var(--panel);color:var(--mut);font-size:16px}
#sideBtn:hover{background:var(--hover)}
aside{transition:margin-left .25s ease,opacity .2s ease}
.layout.side-off aside{margin-left:-296px;opacity:0;pointer-events:none}
.bar{display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin-bottom:14px}
.bar h2{font-size:22px;font-weight:700;letter-spacing:-.01em;margin:0}
.nav{display:flex;gap:2px}.nav button{width:38px;height:38px;border-radius:50%;color:var(--mut);font-size:16px}
.nav button:hover{background:var(--hover)}.nav #todayBtn{width:auto;padding:0 14px;border-radius:999px;font-size:13.5px;border:1px solid var(--line);background:var(--panel)}
.views{margin-left:auto;display:flex;gap:2px;border:1px solid var(--line);border-radius:9px;padding:3px;background:var(--panel)}
.views button{padding:8px 18px;border-radius:6px;color:var(--mut);font-weight:600;font-size:14px;transition:background-color .15s,color .15s}
.views button.on{background:var(--ink);color:var(--bg)}
.grid{display:grid;grid-template-columns:repeat(7,1fr);border-top:1px solid var(--line);border-left:1px solid var(--line);border-radius:4px;overflow:hidden;background:var(--panel)}
.dow{color:var(--mut);font-size:12px;font-weight:600;text-align:left;padding:10px 12px;border-right:1px solid var(--line);border-bottom:1px solid var(--line)}
.cell{min-height:92px;padding:6px 7px;border-right:1px solid var(--line);border-bottom:1px solid var(--line);overflow:hidden}
.cell.dim{background:var(--bg)}.cell.dim .d{color:var(--faint)}
.cell .d{display:inline-flex;align-items:center;justify-content:center;width:25px;height:25px;font-size:13px;font-weight:600;color:var(--mut);border-radius:50%;margin-bottom:4px;font-variant-numeric:tabular-nums}
.cell.today .d{background:var(--acc);color:#fff}
.ev{display:block;width:100%;text-align:left;background:transparent;color:var(--ink);border-left:3px solid var(--fg);border-radius:0 5px 5px 0;padding:4px 8px;margin:2px 0;font-size:12px;line-height:1.45;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;transition:background .12s}
.ev:hover{background:var(--bg2)}
.ev.exp{border-left-style:dashed;color:var(--mut2)}
.more{color:var(--acc);font-size:11px;padding:2px 8px;display:block;text-align:left}.tagline{color:var(--mut);font-size:12px;line-height:1.6;margin:12px 2px 0}.legend{color:var(--mut2);font-size:11.5px;margin:6px 2px 0}.cathead{display:flex;align-items:center}.cathead button{margin-left:auto;font-size:12px;color:var(--mut);padding:5px 11px;border-radius:999px;border:1px solid var(--line);background:var(--panel);letter-spacing:0}.empty{padding:60px 20px;text-align:center;color:var(--mut)}
.week .cell{min-height:260px}.week .ev{white-space:normal}
.year{display:grid;grid-template-columns:repeat(auto-fill,minmax(252px,1fr));gap:22px}
.ym{background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:20px;cursor:pointer;transition:border-color .15s,background-color .15s}
.ym:hover{border-color:var(--acc);background:var(--hover)}
.ym h3{margin:0 0 13px;font-size:16px;font-weight:700}
.ym .mg{display:grid;grid-template-columns:repeat(7,1fr);gap:2px;text-align:center}
.ym .md{font-size:11.5px;color:#aeb7c4;padding:3px 0 2px;border-radius:6px;font-variant-numeric:tabular-nums}
.ym .md.has{color:var(--ink);font-weight:700}.ym .dots{display:flex;gap:2px;justify-content:center;height:5px;margin-top:1px}.ym .dots i{width:5px;height:5px;border-radius:50%}
.ym .cnt{color:var(--mut);font-size:12px;margin-top:13px}
.detail{background:var(--panel);border:1px solid var(--line);border-radius:18px;padding:26px 30px;margin-top:24px;display:none}
.detail.show{display:block;animation:up .25s ease}
#toast{position:fixed;left:50%;bottom:34px;transform:translate(-50%,16px);background:#14181f;color:#fff;padding:12px 22px;border-radius:999px;font-size:14px;opacity:0;pointer-events:none;transition:.25s;z-index:99;box-shadow:0 12px 32px rgba(20,24,31,.25);max-width:90vw;text-align:center}
#toast.show{opacity:1;transform:translate(-50%,0)}
.langrow{display:flex;gap:2px;border:1px solid var(--line);border-radius:9px;padding:3px;background:var(--panel);margin-top:16px;width:100%}
.langrow button{flex:1;padding:6px 2px;border-radius:6px;color:var(--mut);font-weight:600;font-size:12.5px;white-space:nowrap;text-align:center}
.langrow button.on{background:var(--ink);color:var(--bg)}
.grp{display:flex;align-items:center;gap:8px;padding:7px 8px;margin:1px -8px;border-radius:10px}
.grp:hover{background:var(--hover)}
.grp .tog{display:flex;align-items:center;gap:6px;flex:1;text-align:left;padding:2px 0}
.grp .tog b{font-size:15px;font-weight:700}
.grp .chev{color:var(--mut);font-size:11px;transition:transform .15s;display:inline-block}
.grp.open .chev{transform:rotate(90deg)}
.grp .acts{margin-left:auto;display:flex}
.grp .acts button{font-size:12px;color:var(--mut);padding:6px 11px;white-space:nowrap;border-radius:999px;border:1px solid var(--line);background:var(--panel)}
.grp .acts button:hover{background:var(--hover);color:var(--ink)}
.kids{margin-left:14px;border-left:1px solid var(--line);padding-left:8px}
.cathead{font-size:12px;font-weight:700;color:var(--mut2);letter-spacing:.12em;margin:20px 6px 6px}
.submenu{position:fixed;z-index:100;background:var(--panel);border:1px solid var(--line);border-radius:14px;box-shadow:0 16px 40px rgba(20,24,31,.16);padding:6px;min-width:210px}
.submenu a,.submenu button{display:block;width:100%;text-align:left;padding:10px 14px;border:0;background:none;font-size:14px;color:var(--ink);border-radius:9px;cursor:pointer;text-decoration:none;box-sizing:border-box}
.submenu a:hover,.submenu button:hover{background:var(--hover)}
@keyframes up{from{opacity:0;transform:translateY(6px)}to{opacity:1}}
.detail h3{margin:0 0 8px;font-size:20px;font-weight:700}
.detail .meta{color:var(--mut);font-size:13px;margin-bottom:12px}
.detail p{line-height:1.85;color:var(--mut);white-space:pre-wrap;margin:8px 0;font-size:14.5px}
.tag{display:inline-block;background:var(--accsoft);color:var(--acc);border-radius:999px;padding:2px 11px;font-size:12px;font-weight:600;margin-left:8px}
.tag.exp{background:transparent;border:1px dashed #b9cdf5;color:#4a74c9}
@media(max-width:860px){
.layout{flex-direction:column}
aside{width:auto;height:auto;position:static;border-right:0;border-bottom:1px solid var(--line);padding:18px 16px 12px}
.brandrow img{width:32px;height:32px}
#channels{display:none;grid-template-columns:1fr;gap:0;margin-top:10px}.layout.chan-open #channels{display:grid}.layout.side-off aside{margin-left:0;opacity:1;pointer-events:auto}
.ch{margin:0;padding:8px 6px}.ch .acts{margin-left:auto}
.ch .acts a,.ch .acts button{padding:5px 10px;border:1px solid var(--line)}
.note{margin-top:10px}
main{padding:18px 12px 44px}
.bar{gap:10px;margin-bottom:14px}.bar h2{font-size:22px;width:100%}
.views{margin-left:0}
.cell{min-height:76px;padding:5px 4px}
.cell .d{width:21px;height:21px;font-size:12px}
.ev{font-size:10px;padding:2px 4px;border-left-width:2px}
.dow{padding:7px 5px}
.week .cell{min-height:200px}
.year{grid-template-columns:1fr 1fr;gap:12px}
.ym{padding:13px}
.detail{padding:18px}
}
</style></head><body>
<div class="layout">
<aside>
<a class="brandrow" href="https://github.com/lambda23kimi/calendar" title="GitHub 仓库"><img src="__AVATAR__" alt="Lambda23"><span>Lambda23 Calendar</span></a>
<div class="langrow" role="group" aria-label="Language"><button data-lang="zh">简体</button><button data-lang="tw">繁體</button><button data-lang="en">EN</button><button data-lang="ja">日本語</button><button data-lang="es">ES</button></div>
<p class="tagline" id="tagline"></p><p class="legend" id="legend"></p><div id="channels" style="margin-top:14px"></div>

</aside>
<main>
<div class="bar"><button id="sideBtn" aria-label="收起侧边栏" title="收起/展开侧边栏">☰</button>
<h2 id="title"></h2>
<div class="nav"><button id="prev" aria-label="上一个">‹</button> <button id="todayBtn">今天</button> <button id="next" aria-label="下一个">›</button></div>
<div class="views" role="tablist" aria-label="视图"><button data-v="week">周</button><button data-v="month" class="on">月</button><button data-v="year">年</button></div>
</div>
<div id="cal"></div>
<div class="detail" id="detail"></div>
</main></div><div id="toast" role="status"></div>
<script>
const DATA=__DATA__, BASE="__BASE__";
const COLORS=[["#1d4ed8","#e3ecfd"],["#9333ea","#f3e8fd"],["#dc2626","#fde8e8"],["#059669","#e0f5ec"],["#ea580c","#fdeee3"],["#0891b2","#e0f4f9"],["#db2777","#fce7f3"],["#65a30d","#ecfccb"],["#7c3aed","#ede9fe"],["#b45309","#fef3c7"],["#0f766e","#ccfbf1"],["#be123c","#ffe4e6"],["#4d7c0f","#f7fee7"],["#1e40af","#dbeafe"]];
let sel=new Set([0]), view="month", cur=new Date(2027,0,1), nbaOpen=false;
try{const sv=JSON.parse(localStorage.getItem("l23-sel"));if(Array.isArray(sv))sel=new Set(sv.filter(i=>i>=0&&i<DATA.length));
const vv=localStorage.getItem("l23-view");if(["week","month","year"].includes(vv)){view=vv;document.querySelectorAll(".views button").forEach(x=>x.classList.toggle("on",x.dataset.v===view))}}catch(e){}
const STR={
zh:{tagline:"免费主题日历 · 订阅一次，日期变动自动更新",legend:"虚线 = 预计日期，官宣后自动修正",allSub:"全部主题",empty:"没有选中任何主题，勾选左侧主题即可预览",today:"今天",week:"周",month:"月",year:"年",sub:"订阅",apple:"Apple 日历订阅",google:"Google 日历订阅",outlook:"Outlook 订阅",copy:"复制订阅链接",copied:"订阅链接已复制，去粘贴到你的日历里面去",prompt:"复制这个订阅链接，粘贴到你的日历里：",allday:"全天",local:"（你的本地时间）",expected:"预计 · ",more:n=>"还有 "+n+" 条",events:n=>n+" 条事件",expTag:"预计窗口",confTag:"日期已定",source:"官方来源",cats:{"财经":"财经","体育":"体育","娱乐":"娱乐"},nbaAll:"NBA 全集",title:"Lambda23 Calendar · 主题订阅日历",locale:"zh-CN"},
en:{tagline:"Free topic calendars · Subscribe once, dates update automatically",legend:"Dashed = expected date, corrected when announced",allSub:"All Topics",empty:"No topics selected — tick topics on the left to preview",today:"Today",week:"Week",month:"Month",year:"Year",sub:"Subscribe",apple:"Subscribe in Apple Calendar",google:"Subscribe in Google Calendar",outlook:"Subscribe in Outlook",copy:"Copy subscription link",copied:"Link copied — paste it into your calendar app",prompt:"Copy this subscription link into your calendar:",allday:"All day",local:" (your local time)",expected:"Expected · ",more:n=>"+"+n+" more",events:n=>n+" events",expTag:"Expected window",confTag:"Confirmed",source:"Official source",cats:{"财经":"Finance","体育":"Sports","娱乐":"Entertainment"},nbaAll:"NBA All",title:"Lambda23 Calendar · Topic Calendars",locale:"en-US"},
ja:{tagline:"無料テーマカレンダー · 一度購読すれば日程変更も自動更新",legend:"破線 = 予定日、正式発表後に自動修正",allSub:"全テーマ",empty:"テーマが選択されていません。左で選んでください",today:"今日",week:"週",month:"月",year:"年",sub:"購読",apple:"Appleカレンダーで購読",google:"Googleカレンダーで購読",outlook:"Outlookで購読",copy:"購読リンクをコピー",copied:"リンクをコピーしました。カレンダーに貼り付けてください",prompt:"この購読リンクをカレンダーに貼り付けてください：",allday:"終日",local:"（あなたの現地時間）",expected:"予定 · ",more:n=>"他 "+n+" 件",events:n=>n+" 件",expTag:"予定",confTag:"確定",source:"公式ソース",cats:{"财经":"金融","体育":"スポーツ","娱乐":"エンタメ"},nbaAll:"NBA 全試合",title:"Lambda23 Calendar · テーマ別カレンダー",locale:"ja-JP"},
tw:{tagline:"免費主題日曆 · 訂閱一次，日期變動自動更新",legend:"虛線 = 預計日期，官宣後自動修正",allSub:"全部主題",empty:"沒有選中任何主題，勾選左側主題即可預覽",today:"今天",week:"週",month:"月",year:"年",sub:"訂閱",apple:"Apple 行事曆訂閱",google:"Google 日曆訂閱",outlook:"Outlook 訂閱",copy:"複製訂閱連結",copied:"訂閱連結已複製，去貼到你的行事曆裡面去",prompt:"複製這個訂閱連結，貼到你的行事曆裡：",allday:"全天",local:"（你的本地時間）",expected:"預計 · ",more:n=>"還有 "+n+" 條",events:n=>n+" 條事件",expTag:"預計窗口",confTag:"日期已定",source:"官方來源",cats:{"财经":"財經","体育":"體育","娱乐":"娛樂"},nbaAll:"NBA 全集",title:"Lambda23 Calendar · 主題訂閱日曆",locale:"zh-TW"},es:{tagline:"Calendarios temáticos gratuitos · Suscríbete una vez y las fechas se actualizan solas",legend:"Discontinua = fecha prevista, se corrige al anunciarse",allSub:"Todos los temas",empty:"Sin temas seleccionados: marca temas a la izquierda",today:"Hoy",week:"Semana",month:"Mes",year:"Año",sub:"Suscribirse",apple:"Suscribirse en Apple Calendar",google:"Suscribirse en Google Calendar",outlook:"Suscribirse en Outlook",copy:"Copiar enlace de suscripción",copied:"Enlace copiado: pégalo en tu calendario",prompt:"Copia este enlace de suscripción en tu calendario:",allday:"Todo el día",local:" (tu hora local)",expected:"Previsto · ",more:n=>"+"+n+" más",events:n=>n+" eventos",expTag:"Fecha prevista",confTag:"Confirmado",source:"Fuente oficial",cats:{"财经":"Finanzas","体育":"Deportes","娱乐":"Entretenimiento"},nbaAll:"NBA Todo",title:"Lambda23 Calendar · Calendarios por tema",locale:"es-ES"}};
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
 document.querySelectorAll(".langrow button").forEach(b=>b.classList.toggle("on",b.dataset.lang===LANG));
 $("#tagline").textContent=T().tagline;$("#legend").textContent=T().legend;renderChannels();render();if(lastDetail)showDetail(lastDetail);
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
   <button type="button">${T().copy}</button>`;
  document.body.appendChild(m);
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
 let lastCat="",html="",i=0;
 while(i<DATA.length){
  const c=DATA[i];
  if(c.cat&&c.cat!==lastCat){lastCat=c.cat;const cs={"财经":"finance-all","体育":"sports-all","娱乐":"entertainment-all"}[c.cat];html+=`<div class="cathead">${T().cats[c.cat]||c.cat}<button data-sub="${cs}" data-name="${T().cats[c.cat]}">${T().sub}</button></div>`}
  if(c.group){
   const kids=[];let j=i;
   while(j<DATA.length&&DATA[j].group===c.group){kids.push(j);j++}
   html+=`<div class="grp ${nbaOpen?'open':''}"><button class="tog" id="grpTog" aria-expanded="${nbaOpen}"><span class="chev">▶</span><b>${c.group}</b></button>
   <span class="acts"><button data-sub="nba-all" data-name="${T().nbaAll}">${T().sub}</button></span></div>`;
   if(nbaOpen)html+=`<div class="kids">`+kids.map(k=>chRow(DATA[k],k)).join("")+`</div>`;
   i=j;continue;
  }
  html+=chRow(c,i);i++;
 }
 html+=`<div class="cathead">${T().allSub}<button data-sub="all" data-name="${T().allSub}">${T().sub}</button></div>`;
 $("#channels").innerHTML=html;
 const tog=$("#grpTog");if(tog)tog.onclick=()=>{nbaOpen=!nbaOpen;renderChannels()};
 document.querySelectorAll(".ch input").forEach(b=>b.onchange=()=>{b.checked?sel.add(+b.dataset.i):sel.delete(+b.dataset.i);try{localStorage.setItem("l23-sel",JSON.stringify([...sel]))}catch(e){}renderChannels();render()});
 document.querySelectorAll("[data-sub]").forEach(b=>b.onclick=ev=>{ev.stopPropagation();subMenu(b,b.dataset.sub,b.dataset.name)});
}
document.querySelectorAll(".views button").forEach(b=>b.onclick=()=>{view=b.dataset.v;try{localStorage.setItem("l23-view",view)}catch(e){}document.querySelectorAll(".views button").forEach(x=>x.classList.toggle("on",x===b));render()});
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
 if(!sel.size){cal.innerHTML=`<div class="empty">${T().empty}</div>`;return}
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
 bindEv();
}
$("#sideBtn").onclick=()=>{const L=document.querySelector(".layout");if(innerWidth<=860)L.classList.toggle("chan-open");else L.classList.toggle("side-off")};
applyLang();
</script></body></html>
"""
