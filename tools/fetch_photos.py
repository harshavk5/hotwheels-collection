#!/usr/bin/env python3
import json, os, sys, time, urllib.parse, urllib.request
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
API = "https://hotwheels.fandom.com/api.php"
UA = {"User-Agent": "personal-collection-catalog/1.0"}
EXT = {"image/jpeg": ".jpg", "image/jpg": ".jpg", "image/png": ".png", "image/webp": ".webp", "image/gif": ".gif"}
T = {1:"Combat Jet Striker",2:"Track Dwagon",3:"Dimachinni Veloce",4:"Volkswagen T3 Custom",5:"Speed Bump",6:"Mo-Stash",
7:"'87 Audi Quattro",8:"Kick Kart",9:"Custom '53 Chevy",10:"Honda S800 Racing",11:"Loopster",12:"Bumblebee Camaro",13:"Hi-Roller II",
14:"Ghoul Mobile",15:"Retro-Active",16:"'83 Chevy Silverado",17:"'92 Jeep Wrangler Sahara",18:"Batman Arkham Knight Batmobile",
20:"'98 Subaru Impreza 22B-STi Version",21:"Pontiac Aztek Custom",22:"Side Burn",23:"Hako Type D",24:"Lil Roar",25:"Dragtor",
26:"Party Wagon",27:"Alfa Romeo GTV6 3.0",28:"'91 Mazda MX-5 Miata",29:"Dodge Van",30:"Kobra",31:"Drift 'n Break",32:"'62 Corvette Gasser",
35:"Rink Racer",36:"Ravenger S/T",37:"Maserati Shamal",38:"Ferrari SF90 Stradale",39:"'71 Lamborghini Miura SV",
40:"Gordon Murray Automotive T.50s",41:"Porsche 911 Carrera Club",42:"Czinger 21C",44:"Megane Trophy",45:"Bullet Proof",
46:"Nissan Silvia (S15)",47:"2018 COPO Camaro",48:"Nissan 300ZX Twin Turbo",49:"The Vanster",50:"Honda Motocompo",
51:"Batman & Robin Batmobile",52:"'67 Austin Mini Van",53:"'95 Mazda RX-7",54:"Steamboat Willie",55:"1978 Dodge Li'l Red Express Truck",
56:"Shelby Cobra Daytona Coupe",57:"'17 Ford GT",58:"2008 Mercedes-Benz CLK 63 AMG Black Series",59:"'98 Toyota Altezza",
60:"'71 Porsche 911",61:"HW Tour Bus",62:"2024 Toyota Tacoma TRD Pro",63:"Maserati MC20",64:"Cruise Bruiser",65:"Hot Wheengs",
66:"Slide-Burn",68:"Alfa Romeo Giulia TI Super",69:"Mid Mill",70:"Terra-Tracktyl",71:"Flippin' Fast",72:"'68 Lotus Type 49",
73:"Renault Espace F1",74:"'70 Plymouth Superbird",75:"Futurismo",76:"Monteracer",77:"Toyota GR86 Cup",78:"Mazda RX-3",
79:"Porsche 911 Carrera Cup",81:"Kowloon'd Hypervan",82:"'17 Ford F-150 Raptor",84:"Dune It Up",85:"Crescendo",86:"Speed Driver",
89:"Vespa 90 SS Super Sprint",90:"Twin Dorado",91:"Bugatti Bolide",92:"Aston Martin DB4GT High-Speed Edition",
93:"LB-Silhouette Works GT Nissan 35GT-RR Ver.2",94:"Ford Mustang Dark Horse",96:"Sand Burner",97:"Street Wiener",
98:"Custom '18 Ford Mustang GT",99:"Porsche 904 Carrera GTS",100:"Buns of Steel",101:"King Kuda",102:"Dodge Charger Drift",
103:"Deora III",104:"Ford Escort RS1600",105:"Arrow Dynamic",106:"Drift-Ender",107:"Monster Dairy Delivery",108:"Long Bloc",
109:"Gotta Go",110:"'90 Honda Civic EF",111:"Stockar",112:"Mercedes-Benz 500 E",113:"BMW 2002",114:"2021 BMW M5",
115:"Nissan 240SX (S14)",116:"Back to the Future Time Machine 1955",117:"2016 Ford GT Race",118:"2021 Toyota GR Supra",
119:"1970 Plymouth Road Runner",120:"'65 Ford Mustang 2+2 Fastback",121:"'84 Mustang SVO",122:"'18 Ford Mustang RTR Spec 5",
123:"'69 Ford Mustang Boss 302",124:"'71 Mustang Mach 1",125:"Custom '68 Camaro",126:"Shelby Cobra 427 S/C",127:"Mod Speeder",
129:"Jaguar XJC V12 Coupe",130:"2013 SRT Viper",131:"Lamborghini Huracan Sterrato",132:"'89 Mercedes-Benz 560 SEC AMG",
135:"Porsche 911 Turbo Cabriolet",136:"'96 Dodge Viper GTS",137:"Rodger Dodger 2.0",138:"Ford GT",139:"Skull Shaker",
140:"El Segundo Rallye",141:"'20 Dodge Charger Hellcat",143:"BMW 635 CSi",144:"'67 Shelby GT500",145:"Rrroadster",
146:"Ford Mustang GTD",147:"Limited Grip",149:"Volvo 240 Drift Wagon",150:"Ferrari 365 GTB4 Competizione",
151:"'73 Honda Civic Custom",154:"'67 Porsche 911 R",155:"Quadra Turbo-R V-Tech",156:"'59 Chevy Impala",157:"Classic '55 Nomad",
158:"2017 Camaro ZL1",159:"Muscle and Blown",160:"'33 Ford Lo Boy",161:"Batmobile",162:"Cockney Cab II",163:"Time Attaxi",
164:"Drift Rod",165:"Rip Rod",167:"1972 Datsun Sunny Coupe",168:"Lotus Cortina",169:"El Segundo Coupe",170:"Lucid Air"}
SAME = {19:18,33:32,34:32,88:32,43:4,67:66,80:79,83:37,87:71,95:35,128:78,133:129,134:42,142:38,148:73,152:2,153:144,166:68,171:136}
def get(params):
    q = API + "?" + urllib.parse.urlencode({**params, "format": "json"})
    for i in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(q, headers=UA), timeout=30) as r: return json.load(r)
        except Exception as e: err = e; time.sleep(3 * (i + 1))
    raise err
def fetch(url):
    for i in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                return r.read(), (r.headers.get("Content-Type") or "").split(";")[0].strip().lower()
        except Exception as e: err = e; time.sleep(3 * (i + 1))
    raise err
# resume: keep entries that already succeeded in an earlier run
MP = os.path.join(OUT, "manifest.json")
old = {int(k): v for k, v in json.load(open(MP)).items()} if os.path.exists(MP) else {}
man = {s: v for s, v in old.items() if v.get("ok") and os.path.exists(os.path.join(OUT, v.get("file", "")))}
for s, term in T.items():
    if s in man: continue
    try:
        hits = get({"action": "query", "list": "search", "srsearch": term, "srlimit": 5, "srnamespace": 0})["query"]["search"]
        title = None; img = None
        for h in hits:
            pg = get({"action": "query", "titles": h["title"], "prop": "pageimages", "piprop": "thumbnail|name", "pithumbsize": 800, "redirects": 1})
            p = next(iter(pg["query"]["pages"].values()))
            if p.get("thumbnail"): title, img = p["title"], p["thumbnail"]["source"]; break
        if not img: man[s] = {"term": term, "ok": False}; print(s, "NO IMAGE", term); continue
        # fallbacks if the 800px thumbnail 503s: 600px thumbnail, then the original file
        urls = [img, img.replace("scale-to-width-down/800", "scale-to-width-down/600"), img.replace("/scale-to-width-down/800", "")]
        for u in dict.fromkeys(urls):
            try: data, ctype = fetch(u); break
            except Exception as e: last = e
        else: raise last
        fname = f"{s:03d}{EXT.get(ctype, '.jpg')}"
        open(os.path.join(OUT, fname), "wb").write(data)
        rank = next((i for i, h in enumerate(hits) if h["title"] == title), None)
        man[s] = {"term": term, "page": title, "img": img.split("?")[0], "file": fname, "type": ctype, "ok": True, "rank": rank}
        print(s, "->", title, fname, len(data))
    except Exception as e:
        man[s] = {"term": term, "ok": False, "err": str(e)[:200]}; print(s, "ERR", e)
    time.sleep(1.0)
for s, base in SAME.items(): man[s] = {"same": base}
man = dict(sorted(man.items()))
json.dump(man, open(os.path.join(OUT, "manifest.json"), "w"), indent=1)
photos = {}
for n in range(1, 172):
    e = man.get(n)
    if e and "same" in e: e = man.get(e["same"])
    if e and e.get("ok"): photos[str(n)] = {"file": e["file"], "page": e["page"]}
with open(os.path.join(OUT, "photos.js"), "w") as f:
    f.write("window.PHOTOS = " + json.dumps(photos, indent=1, ensure_ascii=False) + ";\n")
print("done", sum(1 for v in man.values() if v.get("ok")), "photos;", len(photos), "exhibits mapped")
