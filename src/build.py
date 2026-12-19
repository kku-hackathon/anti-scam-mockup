"""รวมฟอนต์และไอคอน Phosphor เข้า index.html ไฟล์เดียว: python3 src/build.py <โฟลเดอร์ assets ของ @phosphor-icons/core>"""
import base64,json,re,sys,urllib.request
from pathlib import Path
here=Path(__file__).parent; A=Path(sys.argv[1]); t=(here/"index.html").read_text()
names=set(re.findall(r'data-i="([\w-]+)"',t))|set(re.findall(r"'([a-z]+(?:-[a-z]+)*)'",t))
ic={}
for n in names:
    w=n.rsplit("-",1)[-1]; p=A/(w if w in("fill","bold") else "regular")/f"{n}.svg"
    if p.exists(): ic[n]=p.read_text().replace("<svg ",'<svg aria-hidden="true" ',1)
miss=[n for n in re.findall(r'data-i="([\w-]+)"',t)+re.findall(r"ico\('([\w-]+)'\)",t) if n not in ic]; assert not miss,miss
UA={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64; rv:140.0) Gecko/20100101 Firefox/140.0"}
get=lambda u:urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30).read()
css=get("https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Thai:wght@400;500;600;700").decode(); out=[]
for sub,b in re.findall(r"/\* ([\w-]+) \*/\s*(@font-face \{.*?\})",css,re.S):
    if sub in("thai","latin"):
        u=re.search(r"url\((.*?)\)",b)[1]; out.append(b.replace(u,"data:font/woff2;base64,"+base64.b64encode(get(u)).decode()).replace("'IBM Plex Sans Thai'",'"Plex Thai"'))
assert len(out)==8,len(out)
(here.parent/"index.html").write_text(t.replace("/*FONTS*/","\n".join(out)).replace("/*ICONS*/{}",json.dumps(ic)))
print(len(ic),"icons",(here.parent/"index.html").stat().st_size//1024,"KB")
