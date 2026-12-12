import re, os, sys
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
SRC=os.path.join(ROOT,'themes','omarchy','')
OUT=os.path.join(ROOT,'themes','editor','')
os.makedirs(OUT, exist_ok=True)
ROLES=['bg','bgd','s1','brd','fg','mut','acc','sec','red','grn']
DARK=dict(zip(ROLES,'2E3440 222730 3B4252 434C5E D8DEE9 667080 81A1C1 D5967A BF616A A3BE8C'.split()))
LIGHT=dict(zip(ROLES,'EFF1F5 E3E4E8 DCE0E8 CCD0DA 4C4F69 9CA0B0 1E66F5 D84E2B D20F39 40A02B'.split()))
def tpl(fn, m):
    t=open(SRC+fn,encoding='utf-8-sig').read()
    found=set(re.findall(r'#[0-9A-F]{2}([0-9A-F]{6})',t))
    assert found==set(m.values()), (fn, found-set(m.values()))
    for r,h in m.items(): t=re.sub(r'(#[0-9A-F]{2})'+h, lambda mm: mm.group(1)+'{'+r+'}', t)
    return t.split('\n',5)
TD=tpl('Omarchy Nord.xaml',DARK); TL=tpl('Omarchy Catppuccin Latte.xaml',LIGHT)
T=[l.split()for l in open(sys.argv[1]) if l.strip() and not l.startswith('#')]
for row in open(sys.argv[1]):
    if not row.strip() or row.startswith('#'): continue
    name, kind, cols, src = [x.strip() for x in row.split('|')]
    c=dict(zip(ROLES,cols.split())); assert len(c)==10, name
    for v in c.values(): assert re.fullmatch('[0-9A-F]{6}',v),(name,v)
    lines = TD if kind=='dark' else TL
    body='\n'.join(lines[:4])+'\n    <!-- %s: palette from %s -->\n'%(name,src)+lines[5]
    body=body.format(**c) if False else re.sub(r'\{(\w+)\}',lambda m:c[m.group(1)],body)
    open(OUT+name+'.xaml','w',encoding='utf-8-sig').write(body)
    print('wrote',name)
