# Records every line in script.py with that anchor's voice.
import kokoro_onnx,soundfile as sf,numpy as np,json,os
from ep import LINES,V
r='../../models/'; os.makedirs('vo',exist_ok=True)
k=kokoro_onnx.Kokoro(r+"kokoro-v1.0.onnx",r+"voices-v1.0.bin"); m={}
for i,(who,t,cap,s,g) in LINES.items():
    v=V[who]; a,sr=k.create(t,voice=v,speed=s,lang="en-gb" if v[0]=="b" else "en-us")
    n=np.where(np.abs(a)>0.012)[0]; a=a[max(0,n[0]-600):n[-1]+1800]; a=a/np.abs(a).max()*.85; sf.write(f"vo/{i}.wav",a,sr)
    w=int(sr*.02); q=np.array([np.abs(a[j:j+w]).max() for j in range(0,len(a),w)])<.03; ps=[];st=None
    for j,b in enumerate(list(q)+[False]):
        if b and st is None: st=j
        if not b and st is not None:
            if j-st>=6: ps.append((round(st*.02,2),round(j*.02,2)))
            st=None
    m[i]=dict(text=t,voice=v,dur=len(a)/sr,pauses=ps)
json.dump(m,open("vo/m.json","w")); print('lines',len(m),'speech',round(sum(x['dur'] for x in m.values()),1),'s')
