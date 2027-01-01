"""Builds index.html of bharatsetunews.com from index.src.html. The team and the map come from the app (repo Bharat-Setu-video, folder website), so a new reporter there also appears here.
usage: build.py [folder of the app]   without a folder the files are read from GitHub"""
import os,re,sys,urllib.request
SRC=sys.argv[1] if len(sys.argv)>1 else ''
def get(n):
    if SRC: return open(f'{SRC}/{n}','rb').read()
    return urllib.request.urlopen('https://raw.githubusercontent.com/gujaratbharatsetu-blip/Bharat-Setu-video/main/website/'+n,timeout=30).read()
def home_page(out,app,maps):
    """The channel's own website (index.html, from index.src.html): the map with a bridge from every reporter's district to the head office, and the team, both taken from TEAM in the app so that they never differ."""
    T=eval(re.search(r'TEAM=(\{.*?\});',app)[1]); hq=re.search(r"HQ='([^']+)'",app)[1]
    M=re.findall(r'\["([^"]+)", (\d+), (\d+), "([^"]+)"\]',maps); at={d:(int(x),int(y)) for d,x,y,_ in M}
    assert len(M)==34 and set(T)<=set(at)
    near={'અમરેલી':(0,48),'રાજકોટ':(-6,-24),'ભાવનગર':(16,-24),'ગીર સોમનાથ':(-14,52),'કચ્છ':(0,-22),'દાહોદ':(-14,-22)}; hx,hy=at[hq]; arcs=dots=''
    for i,d in enumerate(k for k in T if k!=hq):
        x,y=at[d]; w=((hx-x)**2+(hy-y)**2)**.5; a,b=near.get(d,(0,-22))
        arcs+=f'<path class="br" pathLength="1" style="animation-delay:{.3+i*.18:.2f}s" d="M{x} {y}Q{(x+hx)/2+(w*.12 if x>hx else 0):.0f} {min(y,hy)-w*.3+ (abs(y-hy)*.3):.0f} {hx} {hy}"/>'
        dots+=f'<circle cx="{x}" cy="{y}" r="9"/><text x="{x+a}" y="{y+b}">{d}</text>'
    svg=f'<svg class="map" viewBox="0 0 1000 780" role="img" aria-label="ગુજરાતનો નકશો: સુરતની હેડ ઓફિસ અને પત્રકારોવાળા જિલ્લા">'+''.join(f'<path class="d{" hq" if d==hq else " on" if d in T else ""}" d="{p}"/>' for d,_,_,p in M)+arcs+dots+f'<circle cx="{hx}" cy="{hy}" r="13"/><text class="hq" x="{hx-8}" y="{hy+58}">{hq}</text></svg>'
    ini=lambda n:f'<span class="ini" aria-hidden="true">{n[0]}</span>'
    b=T[hq][0]; team=f'<div class="boss">{ini(b[0])}<div><b>{b[0]}</b>{b[1]}, હેડ ઓફિસ {hq}</div></div><div class="ppl">'+''.join('<div>'+(f'<img src="team/{m[2]}" alt="" loading="lazy">' if m[2] else ini(m[0]))+f'<b>{m[0]}</b><span>{m[1]}, {d}</span></div>' for m,d in sorted(((m,d) for d,l in T.items() if d!=hq for m in l),key=lambda x:0 if 'જિલ્લા' in x[0][1] else 1 if 'સહયોગી' in x[0][1] else 2))+'</div>'
    s=open('index.src.html',encoding='utf-8').read()
    for k,v in (('MAP',svg),('TEAM',team)):
        assert f'<!--{k}--><!--/{k}-->' in s; s=s.replace(f'<!--{k}--><!--/{k}-->',v)
    open(out,'w',encoding='utf-8').write(s)
app=get('index.html').decode(); home_page('index.html',app,get('map.js').decode())
os.makedirs('team',exist_ok=True); want=set(re.findall(r'src="team/([\w.-]+)"',open('index.html',encoding='utf-8').read()))
for n in want: open('team/'+n,'wb').write(get('team/'+n))
for n in set(os.listdir('team'))-want: os.remove('team/'+n)
print(len(want),'photos')
