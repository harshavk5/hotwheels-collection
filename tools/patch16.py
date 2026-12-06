# v16: new chapter 03 "The heritage" (1968 to today, little-known facts); later chapters renumber 04-07.
import sys, hashlib
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (a[:70], c)
    s = s.replace(a, b)

CSS = r"""
/* 03 The heritage */
.her-stats{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));margin-top:clamp(56px,7vw,110px);border-top:1px solid var(--line)}
.her-stats div{padding:clamp(22px,2.6vw,40px) clamp(12px,1.6vw,28px) clamp(22px,2.6vw,40px) 0;border-bottom:1px solid var(--line)}
.her-stats div+div{padding-left:clamp(14px,2vw,32px);border-left:1px solid var(--line)}
.her-stats b{display:block;font-family:var(--sans);font-stretch:62%;font-weight:600;font-size:clamp(48px,6vw,112px);line-height:.85;letter-spacing:-.03em;font-variant-numeric:tabular-nums}
.her-stats b i{font-style:normal}
.her-stats b small{font-size:.42em;letter-spacing:0;margin-left:.08em;color:var(--sig)}
.her-stats>div>span{display:block;margin-top:14px;color:var(--ash);line-height:1.5}
.tl{list-style:none;margin:clamp(64px,8vw,128px) 0 0;padding:0;position:relative}
.tl::before{content:"";position:absolute;left:calc(clamp(120px,15vw,250px) + 14px);top:10px;bottom:10px;width:1px;background:linear-gradient(var(--sig),var(--line) 18%,var(--line) 82%,var(--sig))}
.tl>li{display:grid;grid-template-columns:clamp(120px,15vw,250px) 29px minmax(0,1fr);align-items:start;padding-bottom:clamp(40px,5vw,76px)}
.tl .yr{font-family:var(--sans);font-stretch:62%;font-weight:700;font-size:clamp(44px,5.6vw,96px);line-height:.82;letter-spacing:-.03em;color:var(--bone);text-align:right;padding-right:8px}
.tl .yr small{display:block;font:500 11px var(--mono);letter-spacing:.08em;color:var(--ash);margin-top:10px;text-transform:uppercase}
.tl .dot{width:9px;height:9px;border-radius:50%;background:var(--ink);border:1px solid var(--sig);margin:12px 0 0 10px;position:relative;z-index:1}
.tl>li.key .dot{background:var(--sig);box-shadow:0 0 0 6px rgba(255,79,31,.14)}
.tl .ev{padding-left:clamp(10px,2vw,36px);max-width:68ch}
.tl h3{font-family:var(--serif);font-weight:400;font-size:clamp(26px,2.4vw,40px);line-height:1.08;letter-spacing:-.01em}
.tl p{color:#bdb9b2;margin-top:10px;font-size:16px}
.tl p b{color:var(--bone);font-weight:500}
.tl .tag{display:inline-block;margin-top:14px;padding:5px 10px;border:1px solid rgba(255,79,31,.5);color:var(--sig);border-radius:20px;font:500 10.5px var(--mono);letter-spacing:.08em;text-transform:uppercase}
.files{margin-top:clamp(40px,5vw,72px);border-top:1px solid var(--line)}
.files>h3{font-family:var(--serif);font-weight:400;font-size:clamp(36px,4vw,64px);line-height:1;margin:clamp(40px,5vw,72px) 0 8px}
.files>h3 em{color:var(--sig)}
.files>p.mono{color:var(--ash)}
.fgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:clamp(28px,3vw,44px)}
.file{position:relative;background:var(--carbon);border:1px solid var(--line);border-radius:6px;padding:28px clamp(20px,2vw,30px) 26px;overflow:hidden}
.file::after{content:attr(data-no);position:absolute;right:16px;top:12px;font:500 11px var(--mono);letter-spacing:.08em;color:#4a4845}
.file .stamp{display:inline-block;font:600 10.5px var(--mono);letter-spacing:.14em;text-transform:uppercase;color:var(--sig);border:1px solid var(--sig);padding:3px 8px;transform:rotate(-3deg);margin-bottom:18px}
.file h4{margin:0;font-family:var(--sans);font-stretch:62%;font-weight:600;text-transform:uppercase;letter-spacing:.1em;font-size:17px;line-height:1.25;color:var(--bone)}
.file p{color:#a9a59e;font-size:15px;margin-top:10px;line-height:1.6}
.her-foot{margin-top:clamp(36px,4vw,56px);color:var(--ash);font-size:13.5px;max-width:100ch}
.her-foot a{color:var(--bone)}
@media (max-width:1100px){.her-stats{grid-template-columns:repeat(2,minmax(0,1fr))}.her-stats div:nth-child(3){padding-left:0;border-left:0}.fgrid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:760px){.tl::before{left:4px}.tl>li{grid-template-columns:9px minmax(0,1fr);column-gap:18px}.tl .dot{margin:6px 0 0;grid-row:1;grid-column:1}.tl .yr{grid-column:2;text-align:left;padding:0;font-size:52px;margin-bottom:12px}.tl .ev{grid-column:2;padding-left:0}.fgrid{grid-template-columns:minmax(0,1fr)}.her-stats b{font-size:clamp(44px,13vw,64px)}}
@media (max-width:420px){.dock{gap:0;padding:5px}.dock a{font-size:9px;letter-spacing:.02em}}
"""
rep("</style>", CSS + "</style>")

def ev(year, sub, title, body, tag="", key=False):
    t = f'<span class="tag">{tag}</span>' if tag else ""
    sm = f"<small>{sub}</small>" if sub else ""
    return f'<li class="rv{" key" if key else ""}"><div class="yr">{year}{sm}</div><span class="dot"></span><div class="ev"><h3>{title}</h3><p>{body}</p>{t}</div></li>\n'

TL = "".join([
 ev("1967","The brief","Beat the British.","Matchbox ruled the toy-car aisle. Elliot Handler, co-founder of Mattel and husband of Barbie's creator Ruth Handler, wanted a die-cast car that would outrun it. Not stock Detroit sedans, but the wild customs coming out of California hot-rod shops.","Origin"),
 ev("1967","The engineering","Built by a missile engineer.","Mattel's head of research, Jack Ryan, had spent the post-war years at Raytheon on the <b>Hawk and Sparrow missile systems</b>. Engineer Harvey La Branche gave the cars flexible wire axles that sprung like real suspension, and canted the wheels on low-friction bushings so they barely touched the track. The first prototypes rolled on <b>guitar strings</b>, left over from a cancelled toy guitar.","Little-known"),
 ev("1968","18 May","The Sweet 16.","Sixteen cars launch, and the first off the line is a dark blue <b>Custom Camaro</b>. Most of the sixteen came from Harry Bentley Bradley, a former General Motors designer who had moonlighted on real custom cars, including the full-size Dodge Deora. The cars wear <b>Spectraflame</b> candy paint over polished metal and thin red stripes on the tyres. The tagline promised “the fastest metal cars in the world”. They cost 69 to 89 cents, and <b>16 million sold in the first year</b>.","The beginning",True),
 ev("1969","Prototype","The car that would not roll.","Among the prototypes is a Volkswagen bus with two surfboards loading through the back window. The boards make it tail-heavy and it fails the track test, so production moves them to the sides. <b>Two pink rear-loaders are known to exist.</b> One is now estimated at around $150,000, more than a full-size vintage VW bus.","Rarest of all"),
 ev("1969","to 1971","A cartoon too good to air.","ABC runs a Saturday-morning Hot Wheels cartoon. Rival toy makers complain to the US regulator that the show is really a half-hour advertisement, and ABC drops it in 1971.","Little-known"),
 ev("1977","End of an era","The red line disappears.","Spectraflame gives way to cheaper enamel around 1972. In 1977 the red tyre stripes go too, replaced by plain blackwalls. Everything made before is now called a <b>Redline</b>, and mint examples sell for thousands.","Collector's line"),
 ev("1995","The hunt begins","Treasure Hunts.","Mattel hides a dozen limited cars in the regular Mainline assortment. Collecting changes for good: from buying cars to hunting them. In 2007 the hunt splits into two tiers, and the <b>Super Treasure Hunt</b> arrives with Spectraflame paint, a direct nod to 1968, and Real Riders rubber tyres.","Collector's line",True),
 ev("1997","The twist","It bought the rival.","Hot Wheels was built to beat Matchbox. In 1997 Mattel bought Tyco Toys, Matchbox's owner, and both brands have lived under one roof ever since."),
 ev("2001","Full scale","The toy becomes a car.","The Twin Mill, an Ira Gilford design from 1969, is built as Mattel's first full-size Hot Wheels replica. Real cars had been shrunk to 1:64 for 33 years. This was the first time it went the other way."),
 ev("2011","29 May","332 feet through the air.","At the 100th-anniversary Indianapolis 500, Team Hot Wheels driver Tanner Foust jumps a truck <b>332 feet</b> ramp to ramp, a world record for a four-wheeled vehicle. The same year Hot Wheels enters the National Toy Hall of Fame."),
 ev("2015","Dearborn","The biggest loop.","Engineers at Ford's research centre build a 12.5-foot orange track loop, confirmed by Guinness as the largest ever. It started with one technician building a track for his son."),
 ev("2018","Fifty years","Legends.","The 50th anniversary launches the Hot Wheels Legends Tour, a travelling search for real custom cars. The winner is turned into a 1:64 casting, closing the loop that Harry Bradley started."),
 ev("2025","Today","The best-selling toy on Earth.","Industry tracker Circana names the Hot Wheels 1:64 single car the <b>world's top-selling toy</b> for 2023, 2024 and 2025. More than 6 billion have been made, and the basic car still costs about a dollar: less, after inflation, than it did in 1968.","Now",True),
])

FILES = [
 ("01","Price frozen in time","A 1968 car cost 69 to 89 cents, about $6 to $7.60 in today's money. A Mainline still costs roughly $1. Few toys have got cheaper for 58 years."),
 ("02","More than Detroit","The Strong National Museum of Play notes that Mattel has made more toy cars than the US Big Three carmakers have made real ones, combined."),
 ("03","Filled up with petrol","Early sales were helped by gas-station promotions, mostly at Shell: fill up with eight gallons and a Hot Wheels came free or for 69 cents."),
 ("04","The missile man","Jack Ryan, the Mattel research chief who helped create Hot Wheels, had also engineered Barbie's movable joints. Before Mattel, he worked on guided missiles at Raytheon."),
 ("05","The name, twice claimed","Legend says someone saw Bradley's customised El Camino in the Mattel car park and said “those are some hot wheels.” Mattel's naming specialist, Alexandra Laird, said she suggested it. Nobody has settled it."),
 ("06","Read the base","The © year moulded under your car is when the casting was designed, not when your car was made. The real production week is in the base code. The decoder chapter below shows how to read it."),
]
FG = "".join(f'<article class="file rv" data-no="File {n}"><span class="stamp">Declassified</span><h4>{h}</h4><p>{b}</p></article>\n' for n,h,b in FILES)

SEC = f"""<section class="ch" id="heritage"><div class="wrap">
<div class="chh mono rv"><b>03</b><span class="rule"></span><span>The heritage</span></div>
<div class="c3">
<h2 class="statement rv">Fifty-eight years.<br>Not a <em>hobby.</em></h2>
<p class="lede rv">Every car on the stand descends from sixteen castings drawn in 1967 by a former GM designer, engineered by a missile man, and built to outrun a British rival. This is how a pocket-money toy became the best-selling toy in the world, and why the people who collect it take it seriously.</p>
</div>
<div class="her-stats rv">
<div><b data-to="1968">1968</b><span class="mono">The year it began, with 16 cars</span></div>
<div><b><i data-to="6">6</i><small>bn+</small></b><span class="mono">Cars made since</span></div>
<div><b><i data-to="332">332</i><small>ft</small></b><span class="mono">World-record jump, 2011</span></div>
<div><b>№1</b><span class="mono">Best-selling toy on Earth, 2023 to 2025</span></div>
</div>
<ol class="tl">
{TL}</ol>
<div class="files">
<h3 class="rv">The <em>files.</em></h3>
<p class="mono rv">Six things most people who buy one have never heard</p>
<div class="fgrid">
{FG}</div>
</div>
<p class="her-foot rv">Sources: <a href="https://en.wikipedia.org/wiki/Hot_Wheels">Wikipedia</a>, <a href="https://www.hagerty.com/media/?p=44288">Hagerty</a>, <a href="https://www.museumofplay.org/toys/hot-wheels/">The Strong National Museum of Play</a>, <a href="https://www.mentalfloss.com/article/86634/11-collectible-facts-about-hot-wheels">Mental Floss</a>, <a href="https://hagerty.com/media/news/the-rarest-hot-wheels-is-worth-more-than-its-full-scale-counterpart">Hagerty on the Beach Bomb</a>, <a href="https://www.npr.org/2022/12/16/1143282569/why-hot-wheels-are-one-of-the-most-inflation-proof-toys-in-american-history">NPR</a>, <a href="https://en.wikipedia.org/wiki/Jack_Ryan_(designer)">Jack Ryan</a>, <a href="https://www.autoblog.com/2011/05/29/tanner-foust-completes-record-setting-team-hot-wheels-jump-at-in/">Autoblog</a> and <a href="https://www.circana.com/post/circana-announces-its-annual-global-toy-industry-performance-award-winners-2">Circana</a>. Production totals differ between sources; the 6 billion figure is Mattel's own, as reported in 2022. Values are published estimates, not appraisals.</p>
</div></section>

"""
rep('<section class="ch" id="exhibition"', SEC + '<section class="ch" id="exhibition"')
for old,new,name in [("03","04","The hall"),("04","05","The registry"),("05","06","The decoder"),("06","07","The workshop")]:
    rep(f'<b>{old}</b><span class="rule"></span><span>{name}</span>', f'<b>{new}</b><span class="rule"></span><span>{name}</span>')
rep('<a href="#why">The case</a><a href="#exhibition">The hall</a>', '<a href="#why">The case</a><a href="#heritage">Heritage</a><a href="#exhibition">The hall</a>')
rep('<a href="#why">Case</a><a href="#exhibition">Hall</a>', '<a href="#why">Case</a><a href="#heritage">Story</a><a href="#exhibition">Hall</a>')
rep('["museum","why","exhibition","archive","decoder","workshop"]', '["museum","why","heritage","exhibition","archive","decoder","workshop"]')
# the 1968 stat must count without a thousands separator; countUp already writes plain integers
open(p, "w", encoding="utf-8").write(s)
print("ok", hashlib.sha256(s.encode()).hexdigest()[:12])
