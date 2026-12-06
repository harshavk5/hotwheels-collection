# v15: chapter 05 "The decoder" (card + base codes); workshop becomes 06.
import sys, hashlib
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (a[:60], c)
    s = s.replace(a, b)

CSS = r"""
/* 05 The decoder */
.dec{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:clamp(40px,6vw,120px);margin-top:clamp(48px,6vw,96px);align-items:start}
.dec h3.sub{font-family:var(--serif);font-weight:400;font-size:clamp(30px,2.6vw,42px);line-height:1.05;margin-bottom:8px}
.dec .src{color:var(--ash);margin-bottom:24px}
.plates{list-style:none;margin:0;padding:0;border-top:1px solid var(--line);counter-reset:pl}
.plates>li{display:grid;grid-template-columns:3.2em minmax(0,1fr);gap:4px 18px;padding:24px 0;border-bottom:1px solid var(--line)}
.plates>li::before{counter-increment:pl;content:counter(pl,decimal-leading-zero);font-family:var(--mono);font-size:12px;color:var(--sig);padding-top:2px;grid-row:1/4}
.plates>li>*{grid-column:2}
.plates h4{margin:0;font-family:var(--sans);font-stretch:62%;font-weight:600;text-transform:uppercase;letter-spacing:.14em;font-size:14px}
.plates p{color:#bdb9b2;font-size:15.5px;line-height:1.65}
.plates code,.dec code{font-family:var(--mono);font-size:.92em;color:var(--bone);background:var(--steel);padding:1px 6px;border-radius:3px;letter-spacing:.02em}
.keys{display:flex;flex-wrap:wrap;gap:10px 22px;margin-top:12px}
.keys span{display:flex;align-items:center;gap:10px;font-family:var(--mono);font-size:11.5px;letter-spacing:.06em;text-transform:uppercase;color:var(--bone)}
.keys i{width:22px;height:22px;border-radius:50%;flex:none;border:2px solid var(--c);box-shadow:inset 0 0 0 4px var(--ink),inset 0 0 0 11px var(--c)}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin-top:12px}
.chips b{display:grid;place-items:center;width:34px;height:34px;border:1px solid var(--line);border-radius:4px;font:500 13px var(--mono);color:var(--bone)}
.chips b.x{color:#55534f;border-style:dashed;text-decoration:line-through}
.dag{color:var(--sig);font-style:normal}
.bplate{position:sticky;top:96px;background:var(--carbon);border:1px solid var(--line);border-radius:8px;padding:clamp(22px,2.6vw,36px)}
.bplate .find{max-width:none;margin:18px 0 0;display:block}
.bplate .find input{font:500 clamp(30px,3vw,44px)/1.2 var(--mono);letter-spacing:.12em;text-transform:uppercase;min-height:64px}
.bplate .find span{display:block;color:var(--ash);margin-bottom:4px}
.out{margin:22px 0 0;display:grid;grid-template-columns:auto minmax(0,1fr);gap:0;border-top:1px solid var(--line)}
.out dt,.out dd{margin:0;padding:12px 0;border-bottom:1px solid var(--line)}
.out dt{color:var(--ash);padding-right:18px}
.out dd{color:var(--bone);font-size:15.5px}
.out dd small{display:block;color:var(--ash);font-size:13px;margin-top:2px}
.out .bad{grid-column:1/-1;color:#d8b4a6}
.yrs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:4px;margin-top:22px}
.yrs button{all:unset;cursor:pointer;text-align:center;padding:8px 0;border:1px solid var(--line);border-radius:4px;font:500 12px var(--mono);color:var(--ash);transition:color .2s,border-color .2s}
.yrs button b{display:block;font-size:16px;color:var(--bone);font-weight:500}
.yrs button:hover,.yrs button[aria-pressed=true]{border-color:var(--sig);color:var(--bone)}
.yrs button:focus-visible{outline:2px solid var(--focus);outline-offset:2px}
.bplate .cr{margin-top:22px;padding-top:18px;border-top:1px solid var(--line);color:#a5a19a;font-size:14.5px}
.bplate .cr b{color:var(--bone);font-weight:500}
.dec-foot{margin-top:clamp(36px,4vw,56px);color:var(--ash);font-size:13.5px;max-width:90ch}
.dec-foot a{color:var(--bone)}
@media (max-width:1100px){.dec{grid-template-columns:minmax(0,1fr)}.bplate{position:static}}
"""
rep("</style>", CSS + "</style>")

SEC = r"""<section class="ch" id="decoder" style="padding-top:0"><div class="wrap">
<div class="chh mono rv"><b>05</b><span class="rule"></span><span>The decoder</span></div>
<div class="c3">
<h2 class="statement rv">Read the<br><em>fine print.</em></h2>
<p class="lede rv">Every card and every base carries a code. Most people tear the blister open and never read it. Here is how a collector does: what the card says about the release, and what the base says about the day the car was made.</p>
</div>
<div class="dec">
<div class="rv">
<h3 class="sub">The card</h3>
<p class="src mono">Front to back, in the order you would turn it over</p>
<ol class="plates">
<li><h4>Collector number</h4><p>The <code>123/250</code> in the corner numbers the year's line-up of castings, not every card. A colour change or a repaint keeps its number, so far more cards reach the pegs each year than the second figure suggests.</p></li>
<li><h4>The badge behind the car</h4><p>A small circle-and-flame logo marks a hunt. Silver is a regular Treasure Hunt. Gold is a Super Treasure Hunt, which also gets Spectraflame paint and Real Riders rubber tyres, and usually a small TH logo on the car. A yellow frame on the card marks a new casting in its first year.<em class="dag">†</em></p>
<div class="keys" aria-hidden="true"><span><i style="--c:#E8C23A"></i>New model<em class="dag">†</em></span><span><i style="--c:#C9CCD0"></i>Treasure Hunt</span><span><i style="--c:#D4A63A"></i>Super Treasure Hunt</span></div></li>
<li><h4>Toy code and batch suffix</h4><p>On the back, a five-character code such as <code>HKL22</code> identifies this particular release. On US long cards a suffix follows the dash, for example <code>HKL22-N9C0K</code>. Its last letter names the case the car first shipped in. International and short cards leave the suffix off.</p></li>
<li><h4>Case letter</h4><p>Mainline cars ship in 15 cases a year, 72 cars to a case, lettered A to Q. I and O are skipped so nobody mistakes them for 1 and 0.</p>
<div class="chips" aria-label="Case letters: A B C D E F G H J K L M N P Q">
<b>A</b><b>B</b><b>C</b><b>D</b><b>E</b><b>F</b><b>G</b><b>H</b><b class="x" title="Skipped">I</b><b>J</b><b>K</b><b>L</b><b>M</b><b>N</b><b class="x" title="Skipped">O</b><b>P</b><b>Q</b></div></li>
<li><h4>Assortment number</h4><p>The assortment printed with the barcode tells you which card you hold. <code>L2593</code> is the US long card, <code>C4982</code> the international card, and <code>5785</code> the short card.</p></li>
<li><h4>Indian cards</h4><p>Cards sold in India add their own panel: the importer, Mattel Toys (India), with its address, a customer care number, and the MRP. Since January 2021 they also carry the BIS <b>ISI mark</b>, which India's Toys (Quality Control) Order made compulsory for toys sold there.</p></li>
</ol>
</div>
<aside class="bplate rv" aria-labelledby="bTitle">
<h3 class="sub" id="bTitle">The base</h3>
<p class="mono" style="color:var(--ash)">Type the code moulded under the car</p>
<label class="find"><span class="mono">Base code</span><input id="bc" type="text" value="U38N" maxlength="6" spellcheck="false" autocomplete="off" autocapitalize="characters" aria-describedby="bOut"></label>
<dl class="out" id="bOut" aria-live="polite"></dl>
<div class="yrs" id="yrs" role="group" aria-label="Year letters"></div>
<p class="cr"><b>The copyright year is not the production year.</b> The © date on the base is when the casting was designed, so a car made last month can carry a date from twenty years ago.</p>
</aside>
</div>
<p class="dec-foot rv"><em class="dag">†</em> Reported by collectors and not confirmed by Mattel: the yellow new-model frame and the factory letters (I Indonesia, A Thailand, N Malaysia). Year letters, case letters and assortment numbers follow <a href="https://164custom.com/hot-wheels-date-codes_HW.html">164custom</a>, <a href="https://www.hwtreasure.com/how-to-identify-hot-wheels-mainline-cases/">HW Treasure</a> and the <a href="https://hotwheels.fandom.com/wiki/2026_Treasure_Hunts_Series">Hot Wheels Wiki</a>. Base codes are not yet recorded for the cars in this collection.</p>
</div></section>

"""
rep('<section class="ch" id="workshop"', SEC + '<section class="ch" id="workshop"')
rep('<b>05</b><span class="rule"></span><span>The workshop</span>', '<b>06</b><span class="rule"></span><span>The workshop</span>')
rep('<a href="#archive">Registry</a><a href="#workshop">Workshop</a>', '<a href="#archive">Registry</a><a href="#decoder">Decoder</a><a href="#workshop">Workshop</a>')
rep('<a href="#archive">Registry</a><a href="#workshop">Shop</a>', '<a href="#archive">Registry</a><a href="#decoder">Codes</a><a href="#workshop">Shop</a>')
rep('["museum","why","exhibition","archive","workshop"]', '["museum","why","exhibition","archive","decoder","workshop"]')

JS = r"""
// 05 The decoder: base date codes. Year letter (A = 2008; I, O, Q unused), two-digit week, optional factory letter.
{const YL="ABCDEFGHJKLMNPRSTUVWXYZ",FAC={I:"Indonesia",A:"Thailand",N:"Malaysia"},MO=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"];
const bc=$("bc"),out=$("bOut"),yrs=$("yrs");
const wk=(y,w)=>{const j=new Date(Date.UTC(y,0,4)),m=new Date(j);m.setUTCDate(4-((j.getUTCDay()+6)%7)+(w-1)*7);const e=new Date(m);e.setUTCDate(m.getUTCDate()+6);const f=d=>d.getUTCDate()+" "+MO[d.getUTCMonth()];return f(m)+" to "+f(e)+" "+e.getUTCFullYear()};
const row=(k,v,sm)=>`<dt class="mono">${k}</dt><dd>${v}${sm?`<small>${sm}</small>`:""}</dd>`;
function dec(){const v=bc.value.toUpperCase().replace(/[^A-Z0-9]/g,"");let h="";const m=v.match(/^([A-Z])(\d{1,2})([A-Z]?)$/);
if(!v)h=`<dd class="bad">Type a code such as U38N.</dd>`;
else if(!m||!YL.includes(m[1]))h=`<dd class="bad">That doesn't read as a modern base code: one year letter (not I, O or Q), then the week, then an optional factory letter. Codes from before 2008 used other formats.</dd>`;
else{const y=2008+YL.indexOf(m[1]),w=+m[2];
if(w<1||w>53)h=`<dd class="bad">Week ${w} doesn't exist. Weeks run from 01 to 52, occasionally 53.</dd>`;
else h=row("Year",y,`Letter ${m[1]}`)+row("Week",w,"Made around "+wk(y,w))+row("Factory",m[3]?(FAC[m[3]]||`Letter ${m[3]}, not yet known`):"Not marked",m[3]&&FAC[m[3]]?"Collector reading, not confirmed by Mattel":"");}
out.innerHTML=h;const y=m&&YL.includes(m[1])?m[1]:"";yrs.querySelectorAll("button").forEach(b=>b.setAttribute("aria-pressed",b.dataset.l===y))}
yrs.innerHTML=[..."HJKLMNPRSTUV"].map(l=>`<button type="button" data-l="${l}" aria-pressed="false"><b>${l}</b>${2008+YL.indexOf(l)}</button>`).join("");
yrs.addEventListener("click",e=>{const b=e.target.closest("button");if(!b)return;const m=bc.value.toUpperCase().match(/^[A-Z](\d{1,2})([A-Z]?)$/);bc.value=b.dataset.l+(m?m[1].padStart(2,"0")+m[2]:"38");dec()});
bc.addEventListener("input",dec);dec()}
"""
rep("\n}\n</script>\n</body>", JS + "}\n</script>\n</body>")
open(p, "w", encoding="utf-8").write(s)
print("ok", hashlib.sha256(s.encode()).hexdigest()[:12])
