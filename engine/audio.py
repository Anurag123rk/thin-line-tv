import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
from ep import *
from ep import M,T,S,END
SR=48000; N=int(END*SR); mus=np.zeros((N+SR*3,2)); fx=np.zeros_like(mus); vo=np.zeros(N+SR*3)
rg=np.random.default_rng(7)
def put(b,x,t,g=1,p=0):
    i=int(t*SR); 
    if i<0 or i>=N: return
    n=min(len(x),len(b)-i); b[i:i+n,0]+=x[:n]*g*np.cos((p+1)*np.pi/4)*1.2; b[i:i+n,1]+=x[:n]*g*np.sin((p+1)*np.pi/4)*1.2
tt=lambda d:np.arange(int(d*SR))/SR
f=lambda m:440*2**((m-69)/12)
def bp(x,lo,hi): return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
def pluck(m,d=.5): # pizzicato
    t=tt(d); F=f(m); return sum(np.sin(2*np.pi*F*k*t)*np.exp(-t*(7+4.5*k))/k**1.1 for k in range(1,8))*np.minimum(1,t/.002)*.5
def bass(m,d=.4): t=tt(d); F=f(m); return (np.sin(2*np.pi*F*t)+.35*np.sin(4*np.pi*F*t)+.12*np.sin(6*np.pi*F*t))*np.exp(-t*6)*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.02)
def brass(m,d=.5):
    t=tt(d); F=f(m); return sum(np.sin(2*np.pi*F*k*t+.02*k*np.sin(2*np.pi*5*t))*np.exp(-t*k*.7)/k for k in range(1,12))*np.minimum(1,t/.015)*np.exp(-t*3)*.4
def kick(): t=tt(.3); return np.sin(2*np.pi*(48*t+ (150-48)*(1-np.exp(-t*30))/30))*np.exp(-t*13)
def shk(d=.05): t=tt(d); return bp(rg.normal(size=len(t)),5000,12000)*np.exp(-t*70)*.8
def snap(): t=tt(.12); return bp(rg.normal(size=len(t)),1200,4200)*np.exp(-t*45)
def whoosh(d=.42): t=tt(d); n=rg.normal(size=len(t)); e=np.sin(np.pi*t/d)**2; w=t/d; return (bp(n,300,1200)*(1-w)+bp(n,1200,5000)*w)*e*.9
def zap(d=.5):
    t=tt(d); n=bp(rg.normal(size=len(t)),2500,11000); g=np.repeat(rg.random(int(d*90)+1)**3,SR//90+1)[:len(t)]
    return (n*g*1.6+.12*np.sign(np.sin(2*np.pi*100*t))*g)*np.exp(-t*2.2)
def boom(): t=tt(.6); return np.sin(2*np.pi*(55*t+3*(1-np.exp(-t*25))))*np.exp(-t*7)+bp(rg.normal(size=len(t)),200,2500)*np.exp(-t*35)*.7
def pop(m=76): t=tt(.12); return np.sin(2*np.pi*f(m)*(t+1.2*t*t*4))*np.exp(-t*32)
def tick(): t=tt(.04); return bp(rg.normal(size=len(t)),1800,6000)*np.exp(-t*110)
def bell(d): t=tt(d); return (np.sin(2*np.pi*2100*t)+.6*np.sin(2*np.pi*3170*t))*(.5+.5*np.sign(np.sin(2*np.pi*22*t)))*np.minimum(1,(d-t)/.06)*.35
def rise(d): t=tt(d); return np.sin(2*np.pi*(180*t+260*t*t/d))*np.minimum(1,t/.05)*np.minimum(1,(d-t)/.05)*.25
def twang(): t=tt(.9); return sum(np.sin(2*np.pi*110*k*t*(1-.03*t))*np.exp(-t*(3+k))/k for k in range(1,14))*.5

import scenes
def boing(q): t=tt(.22); F=170+190*q; return np.sin(2*np.pi*(F*t+F*1.1*t*t*2.2))*np.exp(-t*16)*np.minimum(1,t/.003)+.25*np.sin(2*np.pi*3*F*t)*np.exp(-t*50)
for k in M:
    a,s=sf.read(f'vo/{k}.wav'); a=resample_poly(a,2,1); a=sosfilt(butter(2,85,'high',fs=SR,output='sos'),a); a/=np.sqrt((a[np.abs(a)>.02]**2).mean()); a=np.tanh(a*.17*1.5)/1.25
    i=int(T[k]*SR); vo[i:i+len(a)]+=a
put(fx,zap(.8),.05,.45); put(fx,rise(.8),.05,.5); put(fx,boom(),1.1,.5)
for i,x in enumerate((1.12,1.25,1.32,1.38,1.46)): put(fx,pop(60+i*4),x,.35,(i-2)*.3)
for m in(50,57,62,65): put(mus,brass(m,.5),1.58,.17)
for m in(50,58,62,67): put(mus,brass(m,.45),1.84,.15)
for m in(50,57,62,69,74): put(mus,brass(m,1.1),2.12,.17)
for x in(1.6,1.86,2.12): put(fx,boom(),x,.42)
for i,m in enumerate((74,77,81,86)): put(mus,pluck(m,.7),2.3+i*.11,.3,.3)
put(fx,zap(.5),2.1,.3)
b=60/116; t0=S['hook']; bars=int((S['end']-t0)/(4*b))+1
R=[(38,[62,65,69]),(38,[62,65,69]),(34,[62,65,70]),(33,[61,64,69])]
mel=[[74,None,72,None,69,None,65,67],[69,None,None,65,62,None,None,None],[70,None,69,None,65,None,62,65],[64,None,61,None,57,None,None,61]]
stop=scenes.MUTE+[(9e9,9e9)]
ok=lambda t:t<S['end']-.1 and not any(a<=t<z for a,z in stop)
for B in range(bars):
    r,ch=R[B%4]; o=t0+B*4*b
    for q in range(4):
        if ok(o+q*b): put(mus,bass(r if q%2==0 else r+7 if q==1 else r+12,.42),o+q*b,.42)
        if ok(o+(q+.5)*b): [put(mus,pluck(m,.22),o+(q+.5)*b,.13,-.3) for m in ch]; put(mus,shk(),o+(q+.5)*b,.16,.4)
        if q%2==0 and ok(o+q*b): put(mus,kick(),o+q*b,.4)
        if q%2==1 and ok(o+q*b): put(mus,snap(),o+q*b,.28,.1)
    if B%8>=4 or B%2==0:
        for i,m in enumerate(mel[B%4]):
            if m and ok(o+i*b/2): put(mus,pluck(m,.5),o+i*b/2,.24,.35)
for n in S:
    if n!='intro': put(fx,whoosh(),S[n]-.21,.5); put(fx,zap(.3),S[n]-.1,.14)
for w,a,z in scenes.SHOW:
    put(fx,whoosh(.25),a-.05,.22); [put(fx,pop(66+3*i),a+.25+i*.09,.22) for i in range(scenes.CARD[w][2])]
def chime(): x=np.zeros(int(1.6*SR)); [x.__setitem__(slice(int(i*.07*SR),int(i*.07*SR)+int(1.0*SR)),x[int(i*.07*SR):int(i*.07*SR)+int(1.0*SR)]+pluck(m,1.)) for i,m in enumerate((74,78,81,86,90))]; return x
def sad(): x=np.zeros(int(2*SR)); [x.__setitem__(slice(int(i*.2*SR),int(i*.2*SR)+len(y)),x[int(i*.2*SR):int(i*.2*SR)+len(y)]+y) for i,y in enumerate([brass(65,.3),brass(64,.3),brass(63,.3),brass(62,.8)])]; return x*.4
def horn(): return brass(62,.35)+brass(66,.35)
def motor(d): t=tt(d); return (np.sign(np.sin(2*np.pi*(70*t+18*t*t/d)))*.3+bp(rg.normal(size=len(t)),100,900)*.5)*np.minimum(1,t/.1)*np.minimum(1,(d-t)/.15)
KIT=dict(boom=boom,pop=pop,zap=lambda:zap(.4),whoosh=lambda:whoosh(.3),chime=chime,sad=sad,snap=snap,rise=lambda:rise(.5),twang=twang,boing=lambda:boing(.6),tick=tick,horn=horn,motor=lambda:motor(1.2),bell=lambda:bell(.8))
for q in scenes.SFX: put(fx,KIT[q[0]](),q[1],q[2],q[3] if len(q)>3 else 0)   # (name, time, volume, pan)
e=S['end']; put(fx,boom(),e+.08,.5); put(fx,boom(),e+.2,.4)
for m in(50,57,62,65): put(mus,brass(m,.4),e+.08,.16)
for m in(50,57,62,66,69,74): put(mus,brass(m,1.6),e+.34,.16)
for i,m in enumerate((74,78,81,86)): put(mus,pluck(m,1.),e+.5+i*.11,.3,.3)
# ---- mix with ducking
w=int(.03*SR); env=np.convolve(np.abs(vo),np.ones(w)/w,'same'); act=(env>.012).astype(float); L=int(.18*SR); act=np.convolve(act,np.hanning(L)/np.hanning(L).sum(),'same')
mix=mus*(1-.62*act)[:,None]*.75+fx*(1-.45*act)[:,None]*.7+vo[:,None]*1.0
mix=mix[:N]; fo=int(.35*SR); mix[-fo:]*=np.linspace(1,0,fo)[:,None]
sf.write('mix_raw.wav',np.tanh(mix*1.0),SR)
sf.write('vo_only.wav',vo[:N],SR)
print(END,np.abs(mix).max(), 'vo rms',np.sqrt((vo[:N][act[:N]>.9]**2).mean()),'bed rms under vo',np.sqrt(((mix-vo[:N,None])[act[:N]>.9]**2).mean()))
