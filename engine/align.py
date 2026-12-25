# Times each caption word to the recorded voice.
import json,difflib,soundfile as sf,re
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
import ep
m=WhisperModel('small.en',compute_type='int8'); n=lambda x:re.sub(r'[^a-z0-9%]','',x.lower()); out={}
for k,s in ep.CAP.items():
    a,sr=sf.read(f'vo/{k}.wav'); a=resample_poly(a,2,3).astype('f4')
    W=[(float(w.start),w.word.strip()) for q in m.transcribe(a,word_timestamps=True,initial_prompt=ep.M[k]['text'])[0] for w in q.words]
    def fix(t):
        for p,q in ep.M[k]['pauses']:
            if p-.12<=t<q: return q-.02
        return t
    cap=s.replace(' / ',' ').split(); T=[None]*len(cap); est=[]
    for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,[n(x) for x in cap],[n(x) for _,x in W],autojunk=False).get_opcodes():
        for i in range(i1,i2):
            if op=='equal': T[i]=fix(W[j1+i-i1][0])
            elif j2>j1: T[i]=fix(W[j1+int((i-i1)/(i2-i1)*(j2-j1))][0]); est.append(cap[i])
            else: T[i]=None; est.append(cap[i])
    T[0]=.02
    for i in range(1,len(T)):
        if T[i] is None: T[i]=T[i-1]+.2
        T[i]=max(T[i],T[i-1]+.05)
    out[k]=[round(t,3) for t in T]; print(k,'|',' '.join(w for _,w in W),'| check these:',[(c,out[k][cap.index(c)]) for c in est])
json.dump(out,open('vo/words.json','w'))
