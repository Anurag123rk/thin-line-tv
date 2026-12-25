# Timeline engine: reads script.py + vo/. Edit script.py, not this.
import json,os,soundfile as sf,numpy as np
from script import SCENES
V=dict(dash='am_michael',dot='af_heart',tara='bf_emma',jin='am_puck',omar='bm_george')
M=json.load(open('vo/m.json')) if os.path.exists('vo/m.json') else {}
LINES={'intro':('dash','This is The Thin Line.','',1.0,0)}; T={}; SC=[]; t=3.35
for n,ls,tail in SCENES:
    for l in ls: LINES[l[0]]=l[1:]
if M:
    T['intro']=1.55; SC.append(['intro',0,None])
    for n,ls,tail in SCENES:
        SC.append([n,t,None]); t+=.13
        for l in ls: T[l[0]]=t; t+=M[l[0]]['dur']+l[5]
        t+=tail
    SC.append(['end',t,None]); END=t+2.6
    for i in range(len(SC)): SC[i][2]=SC[i+1][1] if i+1<len(SC) else END
S={n:a for n,a,b in SC}; WHO={k:v[0] for k,v in LINES.items()}; ENV={}
for k in M:
    a,sr=sf.read(f'vo/{k}.wav'); w=int(sr/30); ENV[k]=np.array([np.sqrt((a[i:i+w]**2).mean()) for i in range(0,len(a),w)])/.22
def mouth(who,t):
    for k,m in M.items():
        if WHO[k]==who and T[k]<=t<T[k]+m['dur']: return min(1,float(ENV[k][min(len(ENV[k])-1,int((t-T[k])*30))]))
    return 0
def speaker(t):
    for k,m in M.items():
        if T[k]-.05<=t<T[k]+m['dur']+.1: return WHO[k]
CAP={k:v[2] for k,v in LINES.items() if v[2]}
WT=json.load(open('vo/words.json')) if os.path.exists('vo/words.json') else {}
CH=[]
if M:
    for k,s in CAP.items():
        ch=[c.split() for c in s.split(' / ')]; n=sum(map(len,ch)); it=iter(WT.get(k) or [i/n*M[k]['dur'] for i in range(n)])
        rows=[[(w,T[k]+next(it)) for w in c] for c in ch]
        for i,r in enumerate(rows): CH.append((r[0][1],rows[i+1][0][1] if i+1<len(rows) else T[k]+M[k]['dur']+.12,r,WHO[k]))
    CH.sort(key=lambda r:r[0])
def cue(word,k,nth=0):
    """time (s) at which a caption word starting with `word` is spoken in line k"""
    return [t for a,b,r,w_ in CH for w,t in r if w.startswith(word) and T[k]-.01<=t<=T[k]+M[k]['dur']][nth]
if __name__=='__main__':
    for s in SC: print(s[0],round(s[1],2),round(s[2]-s[1],2))
    print('total',END)
