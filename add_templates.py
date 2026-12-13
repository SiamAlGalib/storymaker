import json, os, glob, shutil
os.makedirs("templates", exist_ok=True)

def is_tpl(f):
    try:
        with open(f, encoding="utf-8") as h:
            return json.load(h).get("app") == "storymaker"
    except Exception:
        return False

for f in glob.glob("*.json"):
    if is_tpl(f):
        shutil.move(f, os.path.join("templates", f))

names = sorted(os.path.basename(f) for f in glob.glob("templates/*.json") if is_tpl(f))
with open("templates/index.json", "w", encoding="utf-8") as h:
    json.dump(names, h)
print("Templates listed:", len(names), names)

def patch(page, mark, before, code):
    with open(page, encoding="utf-8") as h:
        s = h.read()
    if mark in s:
        return
    i = s.rfind(before)
    if i < 0:
        print("PROBLEM in", page)
        return
    with open(page, "w", encoding="utf-8") as h:
        h.write(s[:i] + code + s[i:])
    print("Connected", page)

patch("index.html", 'id="my-tpl"', "</body>", '''<script id="my-tpl">
(async function(){
  const grid=document.getElementById('grid'); if(!grid) return;
  const get=f=>fetch('templates/'+encodeURIComponent(f),{cache:'no-store'}).then(r=>r.json());
  const list=await get('index.json').catch(()=>[]);
  if(!list.length) return;
  const box=document.createElement('div');
  box.style.cssText='display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:16px;margin:0 0 24px';
  (document.getElementById('tfilter')||grid).before(box);
  for(const f of list){
    const t=await get(f).catch(()=>null); if(!t) continue;
    const a=document.createElement('a'), img=document.createElement('img'), n=document.createElement('div');
    a.href='editor.html?t='+encodeURIComponent(f);
    a.style.cssText='text-decoration:none;color:#1e293b';
    img.src=t.thumb; img.alt=t.name;
    img.style.cssText='width:100%;aspect-ratio:9/16;object-fit:cover;border-radius:16px;border:1px solid #e2e8f0';
    n.textContent=t.name+(t.type==='video'?' \\u25B6':'');
    n.style.cssText='font-weight:600;font-size:14px;margin-top:8px';
    a.append(img,n); box.append(a);
  }
})();
</script>
''')

patch("editor.html", "/* open-from-link */", "</script>", '''/* open-from-link */
const q=new URLSearchParams(location.search).get('t');
if(q&&!q.includes('/'))fetch('templates/'+encodeURIComponent(q),{cache:'no-store'}).then(r=>r.json()).then(loadTpl).catch(()=>toast('Template not found'));
''')
