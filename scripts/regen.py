"""Regenerate README list sections and index.html data from apps.json.
Run from the repo root.  `python regen.py --check` only reports whether README would change."""
import json,re,sys,collections
d=json.load(open('apps.json',encoding='utf-8'))
ORDER=["Tools & Utilities","Communication","Cloud Storage","Database","Development","Finance","Notes & Writing","Office","Productivity","Reading & Research","Input Methods","Graphics & Design","Video & Audio","Games","AI & Machine Learning"]
SUBS=["Terminals & SSH","Network & Proxy","API & Traffic Debugging","System Monitors & Disk Tools","Download Managers","Git, DevOps & Code Search","Code Editors & IDEs","Browsers & Link Routing","Launchers, Docks & Clipboard","Input, Remote & Device Control","File, Media & Document Tools","Command-Line Utilities","Notes, Tasks & Mail","Security & Encryption","Privacy & Misc"]
assert set(a['cat'] for a in d)<=set(ORDER), set(a['cat'] for a in d)-set(ORDER)
assert set(a.get('sub') for a in d if a['cat']=='Tools & Utilities')<=set(SUBS)
def anchor(g): return re.sub(r'[^a-z0-9 -]','',g.lower()).replace(' ','-')
def line(a):
    s=f"- [{a['name']}]({a['url']}) - {a['desc']} `{' · '.join(a['platforms'])}`"
    return s+(f" _({a['note']})_" if a['note'] else '')
key=lambda a:a['name'].lower()
total=len(d); cnt=collections.Counter(a['cat'] for a in d)
r=open('README.md',encoding='utf-8').read()
s=r.index('## Contents'); e=r.index('## Contributing')
head=re.sub(r'<!--count-->\d+<!--/count-->',f'<!--count-->{total}<!--/count-->',r[:s])
out='## Contents\n\n'+'\n'.join(f"- [{c}](#{anchor(c)}) ({cnt[c]})" for c in ORDER)+'\n'
for c in ORDER:
    items=sorted([a for a in d if a['cat']==c],key=key)
    out+=f'\n## {c}\n\n'
    if c=='Tools & Utilities':
        sc=collections.Counter(a['sub'] for a in items)
        out+='\n'.join(f"- [{g}](#{anchor(g)}) ({sc[g]})" for g in SUBS)+'\n'
        for g in SUBS:
            out+=f'\n### {g}\n\n'+'\n'.join(line(a) for a in items if a['sub']==g)+'\n'
    else:
        out+='\n'.join(line(a) for a in items)+'\n'
new=head+out+'\n'+r[e:]
if '--check' in sys.argv:
    print('README identical' if new==r else 'README differs');
    if new!=r:
        import difflib
        for l in list(difflib.unified_diff(r.split('\n'),new.split('\n'),lineterm='',n=0))[:30]: print(l[:150])
    sys.exit()
open('README.md','w',encoding='utf-8',newline='\n').write(new)
h=open('index.html',encoding='utf-8').read()
h=re.sub(r'const APPS=\[.*?\];\n',lambda m:'const APPS='+json.dumps(d,ensure_ascii=False)+';\n',h,count=1,flags=re.S)
h=re.sub(r'\b\d+(?= open-source Rust desktop apps)',str(total),h)
h=re.sub(r'(<span id="total">)\d+',rf'\g<1>{total}',h)
chips='<div class="chips"><button class="chip on" data-cat="">All <span>%d</span></button>'%total+''.join(
    f'<button class="chip" data-cat="{c.replace("&","&amp;")}">{c.replace("&","&amp;")} <span>{cnt[c]}</span></button>' for c in ORDER)+'</div>'
h=re.sub(r'<div class="chips"><button class="chip on" data-cat="">.*?</div>',lambda m:chips,h,count=1)
h=re.sub(r'const SUBS=\[.*?\];',lambda m:'const SUBS='+json.dumps(SUBS,ensure_ascii=False)+';',h,count=1)
h=re.sub(r'const ORDER=\[.*?\];',lambda m:'const ORDER='+json.dumps(ORDER,ensure_ascii=False)+';',h,count=1)
open('index.html','w',encoding='utf-8',newline='\n').write(h)
print('regenerated',total)
