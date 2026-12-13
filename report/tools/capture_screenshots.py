"""Capture Kazakh-language screenshots of the local site (docker compose, demo accounts).

Run: .venv/bin/python report/tools/capture_screenshots.py  (ONLY=name1,name2 to re-shoot a subset)
"""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
import json, sys, urllib.request
from playwright.sync_api import sync_playwright
BASE="http://localhost:5173"; REPO=ROOT; ROOT=str(REPO/"screenshots/pages")
acc={}
for a in json.load(open(REPO/'.env.demo-credentials.json'))['accounts']:
    acc.setdefault(a['role'],a)
def login(role):
    a=acc[role]; r=urllib.request.Request(BASE+"/api/v1/auth/login",data=json.dumps({"email":a['email'],"password":a['password']}).encode(),headers={"Content-Type":"application/json"})
    return json.load(urllib.request.urlopen(r))["access_token"]
toks={r:login(r) for r in ("traveler","admin","vendor")}
tours=json.load(urllib.request.urlopen(BASE+"/api/v1/experiences?lang=kk&page_size=3"))["items"][:3]
DEP=json.load(urllib.request.urlopen(BASE+"/api/v1/experiences/almaty-lakes-and-canyons?lang=kk"))["departures"][0]["id"]
import os
ONLY=os.environ.get("ONLY","").split(",") if os.environ.get("ONLY") else None
BOOK="509d02c1-765f-4256-9a7a-ba62a7c3371b"; TRIP="almaty-lakes-and-canyons"
log=[]
def ctx_for(b, who, mobile=False, theme="light", compare=False):
    kw=dict(viewport={"width":390,"height":844},device_scale_factor=2,is_mobile=True,has_touch=True) if mobile else dict(viewport={"width":1440,"height":900})
    c=b.new_context(locale="kk-KZ", **kw)
    js=f"localStorage.setItem('sapar-language','kk');localStorage.setItem('sapar-theme','{theme}');"
    if who!="anon": js+=f"localStorage.setItem('sapar-token','{toks[who]}');"
    if compare: js+="localStorage.setItem('sapar-compare',"+json.dumps(json.dumps(tours))+");"
    c.add_init_script(js); return c
def shot(b, name, path, who="anon", scrolls=(0,), mobile=False, theme="light", compare=False, action=None, sel=None):
    if ONLY and name not in ONLY: return
    c=ctx_for(b,who,mobile,theme,compare); p=c.new_page(); errs=[]; bad=[]
    p.on("console", lambda m: errs.append(m.text[:200]) if m.type=="error" else None)
    p.on("response", lambda r: bad.append(f"{r.status} {r.url}") if r.status>=400 else None)
    p.goto(BASE+path, wait_until="networkidle"); p.wait_for_timeout(1800)
    if action: action(p); p.wait_for_timeout(1500)
    lang=p.evaluate("document.documentElement.lang")
    overflow=p.evaluate("""() => { const w=document.documentElement.clientWidth; const off=[];
      for (const el of document.querySelectorAll('body *')) { const r=el.getBoundingClientRect();
        if (r.width>0 && r.right>w+2 && getComputedStyle(el).position!=='fixed') off.push(el.tagName+'.'+(el.className||'').toString().slice(0,40)); }
      const clipped=[...document.querySelectorAll('h1,h2,h3,button,a,.tour-card *')].filter(e=>e.scrollWidth>e.clientWidth+2 && getComputedStyle(e).overflow!=='visible').map(e=>e.tagName+':'+(e.textContent||'').trim().slice(0,30));
      return {scroll_x: document.documentElement.scrollWidth-w, offscreen: off.slice(0,5), clipped: clipped.slice(0,5)}; }""")
    outs=[]
    for i,y in enumerate(scrolls):
        if isinstance(y,str):
            p.locator(y).first.scroll_into_view_if_needed(); p.evaluate("window.scrollBy(0,-110)")
        else: p.evaluate(f"window.scrollTo(0,{y})")
        p.wait_for_timeout(1200)
        fn=f"{ROOT}/{'mobile' if mobile else 'desktop'}/{name}{'' if len(scrolls)==1 else '-'+str(i+1)}.png"
        p.screenshot(path=fn); outs.append(fn.split('/pages/')[1])
    log.append({"name":name,"path":path,"who":who,"lang":lang,"files":outs,"console_errors":errs[:5],"overflow":overflow,"http_errors":bad[:5],"final_url":p.url.replace(BASE,'')})
    c.close()
def tab(label):
    return lambda p: p.get_by_role("button", name=label).first.click()
with sync_playwright() as pw:
    b=pw.chromium.launch(args=["--lang=kk-KZ"])
    shot(b,"01-bas-bet","/",scrolls=(0,900,1800))
    shot(b,"02-bas-bet-tomengi","/",scrolls=(99999,))
    shot(b,"03-turler-katalogy","/explore",scrolls=(0,700))
    shot(b,"04-tur-sipattamasy",f"/trips/{TRIP}",scrolls=(0,850,1700))
    shot(b,"05-ekspediciya-zhospary","/planner",scrolls=(0,800))
    shot(b,"06-zhi-tandauy","/assistant")
    shot(b,"07-usynystar","/recommendations")
    shot(b,"08-salystyru","/compare",compare=True)
    shot(b,"09-zhoba-turaly","/about")
    shot(b,"10-kupiyalylyk","/privacy")
    shot(b,"11-kiru","/login")
    shot(b,"12-tirkelu","/register")
    shot(b,"13-kupiya-sozdi-kalpyna-keltiru","/forgot-password")
    shot(b,"14-tolem-resimdeu",f"/checkout/{TRIP}?departure={DEP}&travelers=2",who="traveler",scrolls=(0,700))
    shot(b,"15-zheke-kabinet","/account",who="traveler")
    shot(b,"16-brondaularym","/bookings",who="traveler")
    shot(b,"17-bron-tolyk",f"/bookings/{BOOK}",who="traveler",scrolls=(0,800))
    shot(b,"18-tandaulylar","/favorites",who="traveler")
    shot(b,"19-habarlamalar","/notifications",who="traveler")
    shot(b,"20-koldau","/support",who="traveler")
    shot(b,"21-saktalgan-izdeuler","/saved-searches",who="traveler")
    shot(b,"22-admin-turler","/manage",who="admin")
    shot(b,"23-admin-analitika","/manage",who="admin",action=tab("Аналитика"))
    shot(b,"24-admin-tolemder","/manage",who="admin",action=tab("Төлемдер"))
    shot(b,"25-admin-pikirler-moderaciyasy","/manage",who="admin",action=tab("Пікірлер модерациясы"))
    shot(b,"26-admin-paidalanushylar","/manage",who="admin",action=tab("Пайдаланушылар"))
    shot(b,"27-zhetkizushi-kabineti","/manage",who="vendor")
    shot(b,"28-karangy-tema","/",theme="dark")
    shot(b,"29-404","/zhok-bet")
    for n,pth,who in [("m01-bas-bet","/","anon"),("m02-turler-katalogy","/explore","anon"),("m03-tur-sipattamasy",f"/trips/{TRIP}","anon"),("m04-brondaularym","/bookings","traveler")]:
        shot(b,n,pth,who=who,mobile=True)
    # language switcher persistence check (start in default language, switch via UI)
    c=b.new_context(viewport={"width":1440,"height":900}); p=c.new_page(); p.goto(BASE+"/",wait_until="networkidle")
    before=p.evaluate("document.documentElement.lang")
    sel=p.locator("select").filter(has=p.locator("option[value='kk']")).first; sel.select_option("kk"); p.wait_for_timeout(800)
    after=p.evaluate("document.documentElement.lang"); nav=p.inner_text("header")[:120]
    p.goto(BASE+"/explore",wait_until="networkidle"); nav2=p.evaluate("document.documentElement.lang")
    p.reload(wait_until="networkidle"); rel=p.evaluate("document.documentElement.lang"); stored=p.evaluate("localStorage.getItem('sapar-language')")
    log.append({"language_check":{"before":before,"after_switch":after,"after_navigation":nav2,"after_reload":rel,"localStorage":stored,"header_text":nav}})
    c.close(); b.close()
json.dump(log,open(ROOT+"/../shots-log"+("-partial" if ONLY else "")+".json","w"),ensure_ascii=False,indent=1)
