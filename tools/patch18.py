# v18: cut-out cars on a dark stage. Uses img/cut/NNN.webp (transparent, made by tools/cutout.py);
# sketches and box art keep their white plate.
import sys, hashlib
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (a[:70], c)
    s = s.replace(a, b)

rep('''const img=(c,lazy)=>has(c)?`<img src="img/${encodeURI(PH[c.s].file)}" alt="${esc(c.n)}" ${lazy?'loading="lazy"':""} decoding="async">`''',
'''const NOCUT=new Set([13,16,22,36,66,81,90,110]);// sketches, box art, failed cut-outs keep the white plate
const img=(c,lazy)=>has(c)?`<img ${NOCUT.has(c.s)?"":'class="cut" '}src="img/${NOCUT.has(c.s)?"":"cut/"}${encodeURI(PH[c.s].file)}" alt="${esc(c.n)}" ${lazy?'loading="lazy"':""} decoding="async">`''')

CSS = r"""
/* v18 cut-out cars: no plates, each car floats in its own pool of light on the dark stage */
img.cut{mix-blend-mode:normal!important;filter:drop-shadow(0 16px 18px rgba(0,0,0,.6)) drop-shadow(0 2px 3px rgba(0,0,0,.5));z-index:1}
.pool:has(img.cut){background:radial-gradient(ellipse 62% 50% at 50% 60%,rgba(255,246,232,.16) 0%,rgba(255,246,232,.05) 52%,transparent 74%);box-shadow:none;border-radius:0}
.pool:has(img.cut)::after{content:"";position:absolute;left:20%;right:20%;bottom:13%;height:8%;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.9),transparent);filter:blur(6px)}
.h-stage .pool:has(img.cut){background:radial-gradient(ellipse 58% 52% at 50% 62%,rgba(255,244,226,.24) 0%,rgba(255,244,226,.07) 50%,transparent 74%);box-shadow:none}
.h-stage .pool:has(img.cut) img{filter:drop-shadow(0 40px 34px rgba(0,0,0,.75)) drop-shadow(0 4px 6px rgba(0,0,0,.5))}
.card:hover .pool:has(img.cut){background:radial-gradient(ellipse 62% 50% at 50% 60%,rgba(255,246,232,.24) 0%,rgba(255,246,232,.07) 52%,transparent 74%)}
.case:has(img.cut){background:radial-gradient(ellipse 64% 54% at 50% 60%,rgba(255,244,228,.14) 0%,rgba(255,244,228,.04) 55%,transparent 76%);box-shadow:none;overflow:visible;-webkit-box-reflect:below -6px linear-gradient(transparent 62%,rgba(255,255,255,.12))}
.slot.mid .case:has(img.cut){box-shadow:none;background:radial-gradient(ellipse 64% 54% at 50% 60%,rgba(255,244,228,.30) 0%,rgba(255,244,228,.08) 55%,transparent 76%)}
.mstage:has(img.cut){background:radial-gradient(ellipse 55% 48% at 50% 58%,rgba(255,244,228,.16) 0%,rgba(255,244,228,.04) 55%,transparent 78%),var(--ink)}
.mcar:has(img.cut){mix-blend-mode:normal}
.pool:has(.pend),.case:has(.pend),.mstage:has(.pend){background:radial-gradient(ellipse 62% 50% at 50% 58%,rgba(255,246,232,.07),transparent 72%);box-shadow:none}
.case:has(.pend){outline:1px dashed rgba(237,234,228,.14);outline-offset:-1px}
.pend{color:#6f6c67}.pend b{color:#8c8984}
.case:has(img.cut) .shade{display:none}
.case img.cut{filter:brightness(calc(1 - var(--dim,0))) drop-shadow(0 16px 18px rgba(0,0,0,.6))}
.mcar:has(.pend){mix-blend-mode:normal}
.mcar img.cut{filter:drop-shadow(0 40px 40px rgba(0,0,0,.7)) drop-shadow(0 4px 6px rgba(0,0,0,.5))}
"""
rep("</style>", CSS + "</style>")
open(p, "w", encoding="utf-8").write(s)
print("ok", hashlib.sha256(s.encode()).hexdigest()[:12])
