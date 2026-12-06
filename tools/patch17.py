# v17: registry moves to the end and folds behind an expand button; workshop lists fold too.
import sys, hashlib, re
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (a[:70], c)
    s = s.replace(a, b)

# lift the registry section out and park it at the end of <main>
i = s.index('<section class="ch" id="archive">'); j = s.index('</div></section>', i) + len('</div></section>')
reg = s[i:j]; s = s[:i] + s[j:].lstrip("\n")
reg = reg.replace('<b>05</b><span class="rule"></span><span>The registry</span>', '<b>07</b><span class="rule"></span><span>The registry</span>')
reg = reg.replace('<div class="reg-bar">', '<button class="expand rv" id="regT" aria-expanded="false" aria-controls="regBody"><span>Open the registry</span><small class="mono" id="regN"></small><i aria-hidden="true">+</i></button>\n<div id="regBody" hidden>\n<div class="reg-bar">')
reg = reg.replace('</tbody></table></div>\n</div></section>', '</tbody></table></div>\n</div>\n</div></section>')
assert reg.count('id="regBody"') == 1 and reg.endswith('</div>\n</div>\n</div></section>'), reg[-80:]
rep('<b>06</b><span class="rule"></span><span>The decoder</span>', '<b>05</b><span class="rule"></span><span>The decoder</span>')
rep('<b>07</b><span class="rule"></span><span>The workshop</span>', '<b>06</b><span class="rule"></span><span>The workshop</span>')
rep('<div class="shop" id="shop"></div>', '<button class="expand rv" id="shopT" aria-expanded="false" aria-controls="shopBody"><span>Show the work list</span><small class="mono" id="shopN"></small><i aria-hidden="true">+</i></button>\n<div id="shopBody" hidden><div class="shop" id="shop"></div></div>')
rep('</div></section>\n</main>', '</div></section>\n\n' + reg + '\n</main>')
rep('<a href="#archive">Registry</a><a href="#decoder">Decoder</a><a href="#workshop">Workshop</a>', '<a href="#decoder">Decoder</a><a href="#workshop">Workshop</a><a href="#archive">Registry</a>')
rep('<a href="#archive">Registry</a><a href="#decoder">Codes</a><a href="#workshop">Shop</a>', '<a href="#decoder">Codes</a><a href="#workshop">Shop</a><a href="#archive">Registry</a>')

CSS = r"""
/* Folded lists: registry and workshop open on request */
.expand{all:unset;box-sizing:border-box;cursor:pointer;display:flex;align-items:baseline;gap:18px;width:100%;padding:26px 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line);transition:border-color .3s}
.expand span{font-family:var(--serif);font-size:clamp(26px,2.4vw,38px);line-height:1;color:var(--bone)}
.expand small{color:var(--ash);flex:1}
.expand i{font-style:normal;font:300 30px/1 var(--sans);color:var(--sig);transition:transform .5s var(--ease)}
.expand[aria-expanded=true] i{transform:rotate(45deg)}
.expand:hover{border-color:rgba(237,234,228,.3)}
.expand:hover span{color:#fff}
.expand:focus-visible{outline:2px solid var(--focus);outline-offset:4px}
#regBody,#shopBody{animation:unfold .6s var(--ease)}
@keyframes unfold{from{opacity:0;transform:translateY(-8px)}to{opacity:1;transform:none}}
"""
rep("</style>", CSS + "</style>")

JS = r"""
// Folded lists
{const fold=(b,body,open,shut)=>{const t=$(b),bd=$(body);t.addEventListener("click",()=>{const on=bd.hidden;bd.hidden=!on;t.setAttribute("aria-expanded",on);t.querySelector("span").textContent=on?shut:open;if(on)bd.querySelectorAll(".rv").forEach(e=>e.classList.add("in"))})};
fold("regT","regBody","Open the registry","Close the registry");fold("shopT","shopBody","Show the work list","Hide the work list");
$("regN").textContent=`${D.length} cars, spares included`;$("shopN").textContent=`${$("shop").querySelectorAll("li").length} open items`;}
"""
rep("\n}\n</script>\n</body>", JS + "}\n</script>\n</body>")
open(p, "w", encoding="utf-8").write(s)
print("ok", hashlib.sha256(s.encode()).hexdigest()[:12])
