"""Audit every image file in the repository and the images served for tours.

Run: python3 report/tools/image_audit.py  (needs Pillow and the local site on :5173)
"""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
import os, hashlib, json, re, subprocess, urllib.request, glob
from PIL import Image
R=str(ROOT); os.chdir(R)
skip=("./node_modules","./frontend/node_modules","./.venv","./.git","./screenshots","./frontend/dist")
exts=(".png",".jpg",".jpeg",".svg",".webp",".gif",".ico",".avif")
files=[]
for d,ds,fs in os.walk("."):
    if d.startswith(skip): continue
    for f in fs:
        if f.lower().endswith(exts): files.append(os.path.join(d,f)[2:])
code=""
for g in ["frontend/src/**/*","frontend/index.html","backend/app/**/*.py","docs/**/*.md","README.md","scripts/**/*.py"]:
    for p in glob.glob(g,recursive=True):
        if os.path.isfile(p):
            try: code+=open(p,encoding="utf-8",errors="ignore").read()
            except: pass
srcs=json.load(open("frontend/public/photos/sources.json"))
rows=[]; hashes={}
for f in sorted(files):
    r={"file":f,"bytes":os.path.getsize(f)}
    h=hashlib.md5(open(f,'rb').read()).hexdigest(); hashes.setdefault(h,[]).append(f); r["md5"]=h
    ext=f.lower().rsplit('.',1)[1]
    if ext=="svg":
        txt=open(f,errors="ignore").read(2000); r.update(ok="<svg" in txt, format="SVG")
    else:
        try:
            im=Image.open(f); im.verify(); im=Image.open(f); im.load()
            fmt=im.format; r.update(ok=True,format=fmt,w=im.width,h=im.height,ratio=round(im.width/im.height,3))
            r["ext_match"]= (fmt=="JPEG" and ext in("jpg","jpeg")) or fmt.lower()==ext
        except Exception as e: r.update(ok=False,error=str(e))
    base=os.path.basename(f); stem=base.rsplit('.',1)[0]
    r["referenced"]= base in code or stem in code
    r["product"]=f.startswith("frontend/public/")
    if r["product"]:
        try: r["http"]=urllib.request.urlopen("http://localhost:5173/"+f[len("frontend/public/"):]).status
        except Exception as e: r["http"]=str(e)
        log=subprocess.run(["git","log","--format=%h %ad %an","--date=short","--",f],capture_output=True,text=True).stdout.strip().splitlines()
        r["git_history"]=log
    rows.append(r)
dups=[v for v in hashes.values() if len(v)>1]
# DB/tour image urls actually served
api=json.load(urllib.request.urlopen("http://localhost:5173/api/v1/experiences?lang=kk&page_size=50"))["items"]
urls=sorted({i["image_url"] for i in api})
def resolve(u):
    m=re.search(r"(photo-[0-9a-f-]+)",u); return m.group(1) if m else None
cache=re.findall(r'"(photo-[0-9a-f-]+)":',open("frontend/src/photoCache.js").read())
missing_local=[u for u in urls if resolve(u) not in cache]
json.dump({"files":rows,"duplicates":dups,"tour_image_urls":urls,"tour_urls_without_local_copy":missing_local,"sources_count":len(srcs) if isinstance(srcs,list) else len(srcs.get('photos',srcs))},open(str(ROOT/"report/data/image_audit.json"),"w"),ensure_ascii=False,indent=1)
print(len(rows),"files;", sum(not r.get("ok") for r in rows),"broken;", sum(r.get("ext_match") is False for r in rows),"ext mismatch; dups",dups)
print("product:",sum(r["product"] for r in rows),"http!=200:",[ (r['file'],r['http']) for r in rows if r['product'] and r.get('http')!=200])
print("unreferenced:",[r['file'] for r in rows if not r['referenced']])
print("tour urls",len(urls),"no local copy",missing_local)
print("product sizes",sorted({(r.get('w'),r.get('h')) for r in rows if r['product'] and r.get('w')}))
print("git hist sample",[ (r['file'][-20:],r['git_history']) for r in rows if r['product']][:3])
