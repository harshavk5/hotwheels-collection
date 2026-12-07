# v19: the Hall becomes a garage showroom. One hero car on a lit, turning platform,
# a selector strip of the collection below. Motion engine (power steering, coast, magnet, sound) untouched.
import sys, hashlib
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (a[:70], c)
    s = s.replace(a, b)

rep('.slot{position:absolute;left:50%;top:var(--top);width:var(--w);margin-left:calc(var(--w) / -2);will-change:transform;cursor:pointer;transform-origin:50% 50%}', '.slot{cursor:pointer}')
rep('<div class="beam"></div><div class="base" id="base"></div><div id="ring"></div>',
    '<div class="sr-wall"></div><div class="sr-floor"></div><div class="beam"></div>'
    '<div class="sr-plat"><div class="sr-spin"><div class="base" id="base"></div></div></div>'
    '<div id="ring"><div class="sr-lane" id="lane"></div><div class="sr-strip" id="strip"></div></div>'
    '<div class="sr-hud mono"><span id="hudN"></span><span id="hudT"></span></div>')
rep('<p class="hint"><b>Drag, swipe, or scroll sideways (Shift + wheel on a mouse) to spin the stand. It never runs out.</b>',
    '<p class="hint"><b>Drag, swipe, or scroll sideways (Shift + wheel on a mouse) to turn the platform. Tap any car in the line-up to roll it out.</b>')

# --- engine: new stage geometry and render, same motion
a = s.index("// Turntable: an endless rotating display stand"); b = s.index("function plaque(){")
NEW = r"""// Showroom: one hero car on a turning platform, the line-up below. Same endless index p as before.
const STEP=22.5,H=6,S=2*H+1,stage=$("stage"),ring=$("ring"),base=$("base"),lane=$("lane"),strip=$("strip");
const mq=matchMedia("(max-width:760px)");let mob=mq.matches;
const HN=5,TN=17,TH=8;
const mk=(cls,inner,host)=>{const e=document.createElement("div");e.className="slot "+cls;e.innerHTML=inner;host.appendChild(e);return{e,c:e.firstChild,i:null,s:null,on:false}};
const HS=[...Array(HN)].map(()=>mk("sr-h",'<span class="sr-car"></span>',lane)),TS=[...Array(TN)].map(()=>mk("sr-t",'<span class="sr-tile"></span>',strip)),slots=[...HS,...TS];
let SL=[],p=0,q=0,v=0,snap=null,wheeling=false,moved=false,drag=null,raf=0,lastT=0,lastR=0,plS=null,W=260,R=700,HW=600,TW=100,auto=false,userTurn=false,idleT=0,wT=0,vis=false;
const at=i=>SL[((i%SL.length)+SL.length)%SL.length];
function size(){const sw=stage.clientWidth,sh=stage.clientHeight;if(!sw||!sh)return;
W=mob?Math.round(Math.min(300,sw*.54)):Math.round(Math.max(150,Math.min(300,sw*.22)));
TW=mob?60:Math.round(Math.max(84,Math.min(118,sw*.072)));const stripH=Math.round(TW*.75+40);
HW=Math.round(Math.min(mob?sw*.9:Math.min(sw*.46,760),(sh-stripH-110)*1.6));const HH=Math.round(HW*.56),pw=Math.round(HW*(mob?1.02:.96));
const cy=Math.round((sh-stripH)*(mob?.66:.74));
const set=(k,v)=>stage.style.setProperty(k,v+"px");set("--hw",HW);set("--hh",HH);set("--cy",cy);set("--pw",pw);set("--tw",TW);set("--sh",stripH);render()}
const gloss=c=>has(c)&&!NOCUT.has(c.s)?`<span class="sr-gloss" style="--m:url('img/cut/${encodeURI(PH[c.s].file)}')"></span>`:"";
function fill(o,i,c,hero){if(o.i===i&&o.s===c.s)return;o.i=i;o.s=c.s;o.e.dataset.i=i;o.e.title=`Exhibit ${no(c.s)} · ${c.n}`;
o.c.innerHTML=hero?img(c)+gloss(c):img(c,1)+`<span class="sr-no">${no(c.s)}</span>`}
function render(){const L=SL.length;ring.hidden=!L;if(!L)return;
const r=Math.round(p);slots.forEach(o=>o.on=false);
const hh=Math.min(2,Math.floor((L-1)/2));
for(let k=-hh;k<=hh;k++){const i=r+k,o=HS[((i%HN)+HN)%HN],c=at(i);o.on=true;fill(o,i,c,true);
const d=i-p,ad=Math.abs(d),st=o.e.style,m=Math.min(ad,1);
st.transform=`translate3d(${(d*HW*(mob?.95:1.1)).toFixed(1)}px,0,${(-m*240).toFixed(1)}px) rotateY(${(-Math.max(-1,Math.min(1,d))*24).toFixed(2)}deg) scale(${(1-m*.16).toFixed(3)})`;
st.opacity=Math.max(0,1-ad*1.25).toFixed(3);st.zIndex=50-Math.round(ad*10);st.visibility=ad>1.3?"hidden":"visible";o.e.classList.toggle("mid",ad<.5)}
const th=Math.min(TH,Math.floor((L-1)/2)),gap=mob?8:12;
for(let k=-th;k<=th;k++){const i=r+k,o=TS[((i%TN)+TN)%TN],c=at(i);o.on=true;fill(o,i,c,false);
const d=i-p,ad=Math.abs(d),st=o.e.style;st.transform=`translate3d(${(d*(TW+gap)).toFixed(1)}px,0,0) scale(${(1+.14*Math.max(0,1-ad)).toFixed(3)})`;
st.opacity=Math.max(.12,1-ad*.14).toFixed(3);st.visibility="visible";o.e.classList.toggle("mid",ad<.5)}
slots.forEach(o=>{if(!o.on){o.e.style.visibility="hidden";o.i=null}});
base.style.transform=`rotate(${(p*STEP*.8).toFixed(2)}deg)`}
"""
s = s[:a] + NEW + s[b:]
rep('''function plaque(){const c=SL.length?at(Math.round(p)):null;if(!c){$("pNo").textContent="";''',
    '''function plaque(){const c=SL.length?at(Math.round(p)):null;if(c){const L=SL.length,ix=((Math.round(p)%L)+L)%L;$("hudN").innerHTML=`<b>${String(ix+1).padStart(3,"0")}</b> / ${String(L).padStart(3,"0")}`;$("hudT").textContent=TIER[c.t]}if(!c){$("pNo").textContent="";''')

CSS = r"""
/* v19 Showroom: a garage bay, one car on a turning platform, the line-up beneath */
.stage{height:clamp(540px,76svh,800px);perspective:1400px;perspective-origin:50% 40%;background:#08090a}
.sr-wall{position:absolute;left:0;right:0;top:0;height:calc(var(--cy) - var(--pw) * .16);pointer-events:none;background:repeating-linear-gradient(90deg,rgba(255,255,255,.028) 0 1px,transparent 1px 140px),linear-gradient(#070708,#121418 70%,#16191d)}
.sr-wall::after{content:"";position:absolute;left:50%;top:0;width:min(520px,46%);height:6px;transform:translateX(-50%);border-radius:0 0 6px 6px;background:linear-gradient(90deg,transparent,rgba(255,250,240,.9) 20%,rgba(255,250,240,.9) 80%,transparent);box-shadow:0 0 40px 10px rgba(255,244,228,.25)}
.sr-floor{position:absolute;left:0;right:0;bottom:0;top:calc(var(--cy) - var(--pw) * .16);pointer-events:none;background:radial-gradient(ellipse 60% 90% at 50% 0%,#24282d 0%,#14161a 45%,#08090a 85%);border-top:1px solid rgba(255,255,255,.06)}
.stage .beam{display:block;left:50%;top:0;width:min(900px,80%);height:var(--cy);transform:translateX(-50%);clip-path:polygon(36% 0,64% 0,92% 100%,8% 100%);background:linear-gradient(rgba(255,246,232,.17),rgba(255,246,232,.06) 70%,rgba(255,246,232,.02))}
.sr-plat{position:absolute;left:50%;top:var(--cy);width:var(--pw);height:var(--pw);margin:calc(var(--pw) / -2) 0 0 calc(var(--pw) / -2);transform:scaleY(.2);pointer-events:none}
.sr-plat::before{content:"";position:absolute;inset:-35%;border-radius:50%;background:radial-gradient(closest-side,rgba(255,244,228,.20),rgba(255,244,228,.05) 60%,transparent)}
.sr-spin{position:absolute;inset:0;animation:srspin 80s linear infinite}
@keyframes srspin{to{transform:rotate(360deg)}}
.stage .base{display:block;position:absolute;inset:0;width:auto;height:auto;border-radius:50%;background:repeating-conic-gradient(rgba(255,255,255,.08) 0 .6deg,transparent .6deg 7.5deg),radial-gradient(closest-side,#3b3f45 0%,#202327 58%,#131416 95%,transparent 96%);box-shadow:0 0 0 3px rgba(255,79,31,.75),0 0 46px 8px rgba(255,79,31,.32),inset 0 0 120px rgba(0,0,0,.75)}
.sr-lane{position:absolute;inset:0}
.sr-h{position:absolute;left:50%;top:calc(var(--cy) - var(--hh) + var(--pw) * .02);width:var(--hw);height:var(--hh);margin-left:calc(var(--hw) / -2);transform-origin:50% 100%;will-change:transform,opacity}
.sr-car{position:absolute;inset:0;display:block;-webkit-box-reflect:below -2px linear-gradient(transparent 72%,rgba(255,255,255,.16))}
.sr-car img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;object-position:50% 100%;pointer-events:none}
.sr-car img:not(.cut){inset:8% 14% 0;width:72%;height:92%;border-radius:4px;background:#fff}
.sr-car img.cut{filter:drop-shadow(0 22px 18px rgba(0,0,0,.7)) drop-shadow(0 3px 4px rgba(0,0,0,.6))}
.sr-car .pend{position:absolute;inset:10% 20% 4%;border:1px dashed rgba(237,234,228,.18);border-radius:6px}
.sr-gloss{position:absolute;inset:0;pointer-events:none;opacity:0;-webkit-mask:var(--m) 50% 100%/contain no-repeat;mask:var(--m) 50% 100%/contain no-repeat;background:linear-gradient(105deg,transparent 42%,rgba(255,255,255,.38) 50%,transparent 58%);background-size:260% 100%;mix-blend-mode:screen}
.sr-h.mid .sr-gloss{opacity:1;animation:srgloss 6s cubic-bezier(.45,0,.2,1) infinite}
@keyframes srgloss{0%,55%{background-position:130% 0}100%{background-position:-30% 0}}
.sr-strip{position:absolute;left:0;right:0;bottom:0;height:var(--sh);border-top:1px solid rgba(255,255,255,.07);background:linear-gradient(rgba(10,10,11,.4),#0a0a0b);-webkit-mask:linear-gradient(90deg,transparent,#000 14%,#000 86%,transparent);mask:linear-gradient(90deg,transparent,#000 14%,#000 86%,transparent)}
.sr-t{position:absolute;left:50%;top:14px;width:var(--tw);margin-left:calc(var(--tw) / -2);will-change:transform}
.sr-tile{position:relative;display:block;aspect-ratio:4/3;border:1px solid rgba(255,255,255,.09);border-radius:4px;background:radial-gradient(ellipse 70% 60% at 50% 60%,rgba(255,255,255,.07),transparent 75%);transition:border-color .3s,background .3s}
.sr-tile img{position:absolute;inset:10%;width:80%;height:80%;object-fit:contain;filter:saturate(.7) brightness(.85);transition:filter .3s}
.sr-tile img:not(.cut){border-radius:2px}
.sr-tile .pend{font-size:0}.sr-tile .pend b{font-size:16px;margin:0}
.sr-no{position:absolute;left:0;right:0;top:calc(100% + 5px);text-align:center;font:500 9.5px var(--mono);letter-spacing:.08em;color:#6c6965}
.sr-t.mid .sr-tile{border-color:var(--sig);background:radial-gradient(ellipse 70% 60% at 50% 60%,rgba(255,79,31,.16),transparent 75%)}
.sr-t.mid .sr-tile img{filter:none}
.sr-t.mid .sr-no{color:var(--bone)}
.sr-t:hover .sr-tile{border-color:rgba(255,255,255,.3)}
.sr-hud{position:absolute;top:22px;left:var(--pad);right:var(--pad);display:flex;justify-content:space-between;color:var(--ash);pointer-events:none;z-index:60}
.sr-hud b{color:var(--bone);font-weight:500;font-size:15px}
.stand .plaque{margin-top:28px}
@media (max-width:760px){.stand .plaque{margin-top:20px}.stage{height:500px;perspective:900px}.sr-wall::after{width:60%}.sr-hud{top:14px}.stage .beam{width:100%}}
"""
rep("</style>", CSS + "</style>")
open(p, "w", encoding="utf-8").write(s)
print("ok", hashlib.sha256(s.encode()).hexdigest()[:12])
