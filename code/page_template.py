PAGE_TEMPLATE = r"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Lambda23 Calendar · 主题订阅日历</title>
<meta name="description" content="把你关心的事，提前约进日历。宏观重磅、全球央行、中国数据、美国数据主题订阅，官方日程核对。">
<style>
:root{--bg:#f7f8fa;--panel:#fff;--ink:#14181f;--mut:#7c8594;--line:#e6e9ee;--acc:#2f6bff;--accsoft:#eaf1ff}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font-family:-apple-system,"SF Pro Text","PingFang SC","Microsoft YaHei",sans-serif;-webkit-font-smoothing:antialiased}
a{color:var(--acc);text-decoration:none}button{font:inherit;cursor:pointer;background:none;border:0;color:inherit}
.layout{display:flex;min-height:100vh;max-width:1440px;margin:0 auto}
aside{width:288px;flex:none;padding:44px 30px;border-right:1px solid var(--line);position:sticky;top:0;height:100vh;overflow:auto}
.brandrow{display:flex;align-items:center;gap:11px;font-size:15px;font-weight:700;letter-spacing:.02em}.brandrow img{width:38px;height:38px;border-radius:50%;border:1px solid var(--line)}
h1{font-size:29px;line-height:1.28;font-weight:700;letter-spacing:-.01em;margin:14px 0 10px}
.sub{color:var(--mut);font-size:13.5px;line-height:1.75;margin:0 0 34px}
.lbl{font-size:11px;font-weight:700;letter-spacing:.18em;color:var(--mut);margin:0 0 8px}
.ch{display:flex;align-items:baseline;gap:10px;width:100%;text-align:left;padding:11px 12px;margin:2px -12px;border-radius:10px;transition:background .15s}
.ch:hover{background:#eef1f6}.ch.on{background:var(--accsoft)}
.ch .dot{width:8px;height:8px;border-radius:50%;background:#d8cfc0;flex:none;transform:translateY(-1px)}
.ch.on .dot{background:var(--acc)}
.ch b{font-size:15px;font-weight:600}.ch.on b{color:#1d4fd1}
.ch .n{margin-left:auto;color:var(--mut);font-size:12px;font-variant-numeric:tabular-nums}
.ch p{display:none}
.desc{color:var(--mut);font-size:13px;line-height:1.75;margin:20px 0 0;min-height:44px}
.subrow{display:flex;gap:8px;margin-top:18px}
.btn{flex:1;text-align:center;background:var(--ink);color:#fff;padding:12px;border-radius:999px;font-weight:600;font-size:14px;transition:background .15s}
.btn:hover{background:#1d4fd1}
.ghost{border:1px solid var(--line);background:var(--panel);padding:12px 16px;border-radius:999px;font-size:14px;color:#4b5563}
.note{color:#9aa3b2;font-size:12px;line-height:1.85;margin-top:30px}
main{flex:1;padding:44px 44px 70px;min-width:0}
.bar{display:flex;align-items:center;gap:18px;flex-wrap:wrap;margin-bottom:26px}
.bar h2{font-size:30px;font-weight:700;letter-spacing:-.01em;margin:0}
.nav{display:flex;gap:2px}.nav button{width:34px;height:34px;border-radius:50%;color:#4b5563;font-size:16px}
.nav button:hover{background:#eef1f6}.nav #todayBtn{width:auto;padding:0 14px;border-radius:999px;font-size:13.5px;border:1px solid var(--line);background:var(--panel)}
.views{margin-left:auto;display:flex;background:#eceff4;border-radius:999px;padding:3px}
.views button{padding:7px 20px;border-radius:999px;color:var(--mut);font-weight:600;font-size:14px;transition:.15s}
.views button.on{background:var(--panel);color:var(--ink);box-shadow:0 1px 4px rgba(20,35,70,.12)}
.grid{display:grid;grid-template-columns:repeat(7,1fr);border-top:1px solid var(--line);border-left:1px solid var(--line);border-radius:4px;overflow:hidden;background:var(--panel)}
.dow{color:var(--mut);font-size:11.5px;font-weight:600;letter-spacing:.1em;text-align:left;padding:10px 12px;border-right:1px solid var(--line);border-bottom:1px solid var(--line)}
.cell{min-height:118px;padding:9px 10px;border-right:1px solid var(--line);border-bottom:1px solid var(--line);overflow:hidden}
.cell.dim{background:#fbfaf7}.cell.dim .d{color:#c3cad4}
.cell .d{display:inline-flex;align-items:center;justify-content:center;width:25px;height:25px;font-size:13px;font-weight:600;color:#4b5563;border-radius:50%;margin-bottom:4px;font-variant-numeric:tabular-nums}
.cell.today .d{background:var(--acc);color:#fff}
.ev{display:block;width:100%;text-align:left;background:var(--accsoft);color:#1d4fd1;border-radius:6px;padding:3.5px 8px;margin:3px 0;font-size:12px;line-height:1.45;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;transition:background .12s}
.ev:hover{background:#d8e5ff}
.ev.exp{background:transparent;border:1px dashed #b9cdf5;color:#4a74c9;padding:2.5px 7px}
.more{color:#9aa3b2;font-size:11px;padding:2px 8px}
.week .cell{min-height:340px}.week .ev{white-space:normal}
.year{display:grid;grid-template-columns:repeat(auto-fill,minmax(252px,1fr));gap:22px}
.ym{background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:20px;cursor:pointer;transition:border-color .15s,transform .15s}
.ym:hover{border-color:#c9d6f2;transform:translateY(-2px)}
.ym h3{margin:0 0 13px;font-size:16px;font-weight:700}
.ym .mg{display:grid;grid-template-columns:repeat(7,1fr);gap:2px;text-align:center}
.ym .md{font-size:11.5px;color:#aeb7c4;padding:3.5px 0;border-radius:6px;font-variant-numeric:tabular-nums}
.ym .md.has{color:#1d4fd1;font-weight:700;background:var(--accsoft)}
.ym .cnt{color:var(--mut);font-size:12px;margin-top:13px}
.detail{background:var(--panel);border:1px solid var(--line);border-radius:18px;padding:26px 30px;margin-top:24px;display:none}
.detail.show{display:block;animation:up .25s ease}
@keyframes up{from{opacity:0;transform:translateY(6px)}to{opacity:1}}
.detail h3{margin:0 0 8px;font-size:20px;font-weight:700}
.detail .meta{color:var(--mut);font-size:13px;margin-bottom:12px}
.detail p{line-height:1.85;color:#333c48;white-space:pre-wrap;margin:8px 0;font-size:14.5px}
.tag{display:inline-block;background:var(--accsoft);color:#1d4fd1;border-radius:999px;padding:2px 11px;font-size:12px;font-weight:600;margin-left:8px}
.tag.exp{background:transparent;border:1px dashed #b9cdf5;color:#4a74c9}
@media(max-width:860px){.layout{flex-direction:column}aside{width:auto;height:auto;position:static;border-right:0;border-bottom:1px solid var(--line);padding:30px 22px}main{padding:26px 16px 50px}.cell{min-height:82px;padding:6px}.ev{font-size:10.5px;padding:2.5px 5px}.bar h2{font-size:24px}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
</style></head><body>
<div class="layout">
<aside>
<div class="brandrow"><img src="avatar.png" alt="Lambda23"><span>Lambda23 Calendar</span></div>
<h1>把你关心的事，<br>提前约进日历</h1>
<p class="sub">每个主题一条订阅链接，订进你自己的日历 App。日期按官方日程核对，预计窗口明确标注，官宣后自动更新。</p>
<p class="lbl">主题</p><div id="channels"></div><p class="desc" id="chDesc"></p>
<div class="subrow"><a class="btn" id="subBtn" href="#">订阅到日历</a><button class="ghost" id="copyBtn">复制链接</button></div>
<p class="note">Google 日历刷新订阅较慢且忽略自带提醒；Apple 日历可自设刷新频率。预计事件不带提醒，确定后自动升级。<br><br>数据来源：各国央行、国家统计局、BLS、BEA 等官方日程，逐条附来源。<br><a href="https://github.com/lambda23kimi/calendar">GitHub 仓库</a> · 想要新主题欢迎提 Issue</p>
</aside>
<main>
<div class="bar">
<h2 id="title"></h2>
<div class="nav"><button id="prev">‹</button> <button id="todayBtn">今天</button> <button id="next">›</button></div>
<div class="views"><button data-v="week">周</button><button data-v="month" class="on">月</button><button data-v="year">年</button></div>
</div>
<div id="cal"></div>
<div class="detail" id="detail"></div>
</main></div>
<script>
const DATA=__DATA__, BASE="__BASE__";
let ch=0, view="month", cur=new Date(2027,0,1);
const $=s=>document.querySelector(s), pad=n=>String(n).padStart(2,"0");
const fmt=d=>d.getFullYear()+"-"+pad(d.getMonth()+1)+"-"+pad(d.getDate());
const parse=s=>{const[a,b,c]=s.split("-").map(Number);return new Date(a,b-1,c)};
function evOn(day){const s=fmt(day);return DATA[ch].events.filter(e=>e.date<=s&&s<=(e.end||e.date))}
function timeStr(e){if(!e.dt)return"全天";const d=new Date(e.dt);return pad(d.getHours())+":"+pad(d.getMinutes())+"（北京时间）"}
function renderChannels(){
 $("#channels").innerHTML=DATA.map((c,i)=>`<button class="ch ${i===ch?'on':''}" data-i="${i}"><span class="dot"></span><b>${c.name}</b></button>`).join("");
 document.querySelectorAll(".ch").forEach(b=>b.onclick=()=>{ch=+b.dataset.i;renderChannels();render()});
 $("#chDesc").textContent=DATA[ch].desc;$("#subBtn").href="webcal://"+BASE.replace("https://","")+"/"+DATA[ch].slug+".ics";
}
$("#copyBtn").onclick=()=>{navigator.clipboard.writeText(BASE+"/"+DATA[ch].slug+".ics");$("#copyBtn").textContent="已复制";setTimeout(()=>$("#copyBtn").textContent="复制链接",1500)};
document.querySelectorAll(".views button").forEach(b=>b.onclick=()=>{view=b.dataset.v;document.querySelectorAll(".views button").forEach(x=>x.classList.toggle("on",x===b));render()});
$("#prev").onclick=()=>move(-1);$("#next").onclick=()=>move(1);
$("#todayBtn").onclick=()=>{cur=new Date();if(cur.getFullYear()<2027)cur=new Date(2027,0,1);render()};
function move(n){if(view==="month")cur=new Date(cur.getFullYear(),cur.getMonth()+n,1);
 else if(view==="week")cur=new Date(cur.getFullYear(),cur.getMonth(),cur.getDate()+7*n);
 else cur=new Date(cur.getFullYear()+n,cur.getMonth(),1);render()}
function cellHTML(day,dim,limit){
 const evs=evOn(day),today=fmt(day)===fmt(new Date());
 let h=`<div class="cell ${dim?'dim':''} ${today?'today':''}"><div class="d">${day.getDate()}</div>`;
 evs.slice(0,limit).forEach(e=>{h+=`<button class="ev ${e.status==='expected'?'exp':''}" data-t="${encodeURIComponent(e.title)}" data-d="${e.date}">${e.status==='expected'?'预计 · ':''}${e.title}</button>`});
 if(evs.length>limit)h+=`<div class="more">还有 ${evs.length-limit} 条</div>`;
 return h+"</div>"}
function bindEv(){document.querySelectorAll(".ev").forEach(b=>b.onclick=()=>{
 const e=DATA[ch].events.find(x=>x.title===decodeURIComponent(b.dataset.t)&&x.date===b.dataset.d);if(!e)return;
 const d=$("#detail");d.className="detail show";
 d.innerHTML=`<h3>${e.title}</h3><div class="meta">${e.date}${e.end&&e.end!==e.date?" – "+e.end:""} · ${timeStr(e)} <span class="tag ${e.status==='expected'?'exp':''}">${e.status==='expected'?'预计窗口':'日期已定'}</span></div><p>${e.note}</p>${e.brief?`<p>${e.brief}</p>`:""}${e.src?`<p><a href="${e.src}" target="_blank" rel="noopener">官方来源</a></p>`:""}`;
 d.scrollIntoView({behavior:"smooth",block:"nearest"})})}
function render(){
 const y=cur.getFullYear(),m=cur.getMonth(),cal=$("#cal");
 if(view==="month"){
  $("#title").textContent=y+" 年 "+(m+1)+" 月";
  const first=new Date(y,m,1),start=new Date(y,m,1-((first.getDay()+6)%7));
  let h='<div class="grid">'+["一","二","三","四","五","六","日"].map(d=>`<div class="dow">周${d}</div>`).join("");
  for(let i=0;i<42;i++){const d=new Date(start.getFullYear(),start.getMonth(),start.getDate()+i);h+=cellHTML(d,d.getMonth()!==m,3)}
  cal.innerHTML=h+"</div>";
 }else if(view==="week"){
  const monday=new Date(y,m,cur.getDate()-((cur.getDay()+6)%7));
  const sunday=new Date(monday.getFullYear(),monday.getMonth(),monday.getDate()+6);
  $("#title").textContent=(monday.getMonth()+1)+"月"+monday.getDate()+"日 – "+(sunday.getMonth()+1)+"月"+sunday.getDate()+"日";
  let h='<div class="grid week">'+["一","二","三","四","五","六","日"].map(d=>`<div class="dow">周${d}</div>`).join("");
  for(let i=0;i<7;i++){const d=new Date(monday.getFullYear(),monday.getMonth(),monday.getDate()+i);h+=cellHTML(d,false,99)}
  cal.innerHTML=h+"</div>";
 }else{
  $("#title").textContent=y+" 年";
  let h='<div class="year">';
  for(let mm=0;mm<12;mm++){
   const first=new Date(y,mm,1),days=new Date(y,mm+1,0).getDate(),off=(first.getDay()+6)%7;
   const cnt=DATA[ch].events.filter(e=>e.date.startsWith(y+"-"+pad(mm+1))).length;
   h+=`<div class="ym" data-m="${mm}"><h3>${mm+1} 月</h3><div class="mg">`+"<span></span>".repeat(off);
   for(let d=1;d<=days;d++){const day=new Date(y,mm,d);h+=`<span class="md ${evOn(day).length?'has':''}">${d}</span>`}
   h+=`</div><div class="cnt">${cnt} 条事件</div></div>`}
  cal.innerHTML=h+"</div>";
  document.querySelectorAll(".ym").forEach(el=>el.onclick=()=>{cur=new Date(y,+el.dataset.m,1);view="month";
   document.querySelectorAll(".views button").forEach(x=>x.classList.toggle("on",x.dataset.v==="month"));render()});
 }
 bindEv();
}
renderChannels();render();
</script></body></html>
"""
