# Shared show engine for episodes 3 onwards: studio, cast blocking, intro, end card, captions, name cards, transitions.
# An episode's scenes.py fills in F, CAMS, SHAKES, SRC, SHOW, EXTRA and END_CARD.
from kit import *
import kit, ep
from ep import T,S,M,END,mouth,CH,cue,speaker
COL=dict(dash='FFC91F',dot='5FE3BE',tara='FF7DBB',jin='FFA04D',omar='9FD4FF',us='FFFDF6',cn='FFFDF6')
hit=lambda t,t0,amp=22,d=.35: amp*(1-(t-t0)/d)**2 if t0<=t<t0+d else 0
F={}; CAMS={}; SHAKES={}; SRC=[]; SHOW=[]; EXTRA=[lambda c,t:None]; END_CARD=['SOURCES','']; LOOKAT=[None]
def zoomto(t,keys):
    """keys: (time, zoom, x, y) with .22s snap punch-ins"""
    z=keys[0][1:]
    for k in keys[1:]:
        u=eio(pr(t,k[0]-.11,k[0]+.11)); z=tuple(lerp(a,b,u) for a,b in zip(z,k[1:]))
    return z
def CAM(n,t): return zoomto(t,CAMS[n]) if n in CAMS else (1,540,960)
def SHK(n,t): return sum(hit(t,a,b) for a,b in SHAKES.get(n,[]))
def apply(c,n,t):
    z,x,y=CAM(n,t); s=SHK(n,t); c.translate(540+math.sin(t*61)*s,960+math.cos(t*47)*s); c.scale(z,z); c.translate(-x,-y)
def scr(n,t,x,y):
    z,cx,cy=CAM(n,t); return 540+(x-cx)*z,960+(y-cy)*z

def moonface(c,r,k=1):
    c.save(); el(c,0,0,r); c.clip(); c.set_source_rgba(*hx('FFF1BF')[:3],k); c.paint()
    for x,y,q in((-.35,-.3,.26),(.3,-.1,.18),(-.05,.38,.3),(.5,.42,.13),(.12,-.62,.13),(-.66,.22,.12)): el(c,x*r,y*r,q*r); c.set_source_rgba(*hx('E3C987')[:3],k); c.fill()
    c.restore()
def sofa(c,front=False):
    if not front:
        el(c,540,1258,470,34); c.set_source_rgba(0,0,0,.25); c.fill()
        for x in(170,880): rr(c,x,1200,34,54,6); fs(c,hx('3A1E1A'),7)
        rr(c,150,880,780,300,70); fs(c,CORAL,10)
        rr(c,190,1060,352,108,30); fs(c,hx('FF7F68'),9); rr(c,538,1060,352,108,30); fs(c,hx('FF7F68'),9); rr(c,160,1140,760,74,20); fs(c,CORAL,9)
    else:
        for x in(92,866): rr(c,x,980,122,236,54); fs(c,hx('E2503F'),10); el(c,x+61,1034,30); fs(c,None,6)
SEAT=dict(tara=790,dash=540,dot=290); BACK=dict(omar=415,jin=665)
def notes(c):
    with at(c,-34,-14,1,-.12): rr(c,-44,-58,88,104,8); fs(c,PAPER,8); [ln(c,[(-26,y),(24,y)],6,hx('B9BCCB')) for y in(-30,-8,14)]
def tea(c):
    poly(c,[(-22,-46),(22,-46),(15,-4),(22,24),(-22,24),(-15,-4)]); fs(c,hx('C4622D'),7); 
def cans(c): rr(c,-20,-52,40,72,8); fs(c,hx('3FD0E8'),7); poly(c,[(4,-42),(-10,-14),(0,-14),(-5,8),(12,-20),(2,-20)]); fs(c,LINE,0)
def phone_(c): 
    with at(c,0,-22,1,.15): rr(c,-24,-42,48,84,9); fs(c,hx('22263F'),7); rr(c,-16,-32,32,60,4); fs(c,hx('6FC7E8'),0)
def studio(c,t,who={},enter=None,screen=None):
    bg(c,'studio'); c.save(); rr(c,204,344,672,312,14); c.clip(); screen and screen(c); c.restore(); rr(c,204,344,672,312,14); fs(c,None,7)
    tline(c,[(-160,720),(1240,720)],11); en=enter or (lambda w:1)
    base=dict(omar=dict(mood='smile',lh=(-88,-60),rh=(66,-150),held={'r':tea}),jin=dict(mood='smile',lh=(-90,-60),rh=(80,-150),held={'r':cans},brow=(0,.8)),
      dot=dict(mood='smile',lh=(-52,-52),rh=(60,-48),held={'r':notes}),tara=dict(mood='smirk',lh=(-60,-20),rh=(66,-120),held={'r':phone_}),dash=dict(mood='flat',lh=(-70,-20),rh=(70,-20)))
    for w,x in BACK.items():
        a=who.get(w,{}); y=lerp(1420,985,back(en(w),1.4)); person(c,x,y+(9*abs(math.sin(t*7)) if w=='jin' else 0),.8,t,w,mouth=mouth(w,t),legs=False,**{**base[w],**a})
    sofa(c)
    for w,x in SEAT.items():
        e=en(w); a=who.get(w,{}); X=x;Y=1085
        if w=='dash' and e<1: Y=lerp(-500,1085,e**3)
        if w=='dot' and e<1: X=lerp(-300,x,eo(e))
        if w=='tara' and e<1: X=lerp(1400,x,eo(e))
        person(c,X,Y,.84,t,w,mouth=mouth(w,t),sit=True,feet=((-46,160),(46,160)),**{**base[w],**a})
    sofa(c,True)
    ln(c,[(330,1290),(318,1370)],18); ln(c,[(730,1290),(744,1370)],18); rr(c,260,1262,560,36,16); fs(c,hx('F2C48D'),9)
def lookball(n,t,x,y,s=.84):
    p=LOOKAT[0](t) if LOOKAT[0] else None
    if not p: return (0,0)
    q=scr(n,t,x,y-300*s); dx,dy=p[0]-q[0],p[1]-q[1]; d=math.hypot(dx,dy)+1; return (cl(dx/max(d,160),-1,1),cl(dy/max(d,160),-1,1))
def allwatch(n,t):
    return {w:dict(look=lookball(n,t,x,1085 if w in SEAT else 985)) for w,x in {**SEAT,**BACK}.items()}

def sc_intro(c,t):
    c.set_source_rgba(*hx('10112A')); c.paint()
    P=[(-60,1160),(92,1160),(92,1010),(140,985),(200,1010),(200,930),(260,880),(820,880),(880,930),(880,1010),(940,985),(988,1010),(988,1160),(1140,1160)]
    seg=[math.dist(P[i],P[i+1]) for i in range(len(P)-1)]; r=eio(pr(t,.05,.8))*sum(seg); q=[P[0]]
    for i,s in enumerate(seg):
        if r>=s: q.append(P[i+1]); r-=s
        else: q.append((lerp(P[i][0],P[i+1][0],r/s),lerp(P[i][1],P[i+1][1],r/s))); break
    c.save(); s=hit(t,1.1,16)+hit(t,1.6,26)+hit(t,1.85,20); c.translate(540+math.sin(t*61)*s,960+math.cos(t*47)*s); z=1+.02*t; c.scale(z,z); c.translate(-540,-960)
    if t<.88:
        if len(q)>1: poly(c,q,False); fs(c,None,44,LINE[:3]+(.25,)); poly(c,q,False); fs(c,None,15,LINE)
        for i in range(4): sparks(c,*q[-1],(t*4+i*.25)%1*.3,int(t*12)+i,6,700,.3,1500)
        star(c,*q[-1],46,4,t*20,.3); c.set_source_rgba(1,1,1,1); c.fill()
    else:
        en={'dash':pr(t,.82,1.1),'dot':pr(t,.95,1.3),'tara':pr(t,1.0,1.35),'omar':pr(t,1.12,1.42),'jin':pr(t,1.2,1.5)}
        studio(c,t,dict(dash=dict(mood='smirk',zap=1 if t>1.55 else 0,squash=.16*max(0,1-abs(t-1.16)/.09),look=(0,-.5 if t>1.6 else 0)),dot=dict(look=(.2,-.6)),tara=dict(look=(0,0)),omar=dict(look=(.1,-.6)),jin=dict(look=(-.2,-.7),mouth_=0)) if 0 else dict(dash=dict(mood='smirk',zap=1 if t>1.55 else 0,squash=.16*max(0,1-abs(t-1.16)/.09)),jin=dict(look=(-.2,-.6)),dot=dict(look=(.2,-.5)),omar=dict(look=(0,-.4))),en.get)
    c.restore()
    if .8<t<1.02: c.set_source_rgba(1,1,1,1-pr(t,.82,1.02)); c.paint()
    if t>1.5:
        with at(c,540,452,1.0+.015*(t-1.6),-.03): logo(c,0,0,1,pr(t,1.52,1.66),pr(t,1.72,1.86),pr(t,2.05,2.3),pr(t,1.62,1.95),edge=True)
        sparks(c,540,340,t-1.64,5,26,1500,.6); sparks(c,430,560,t-1.85,6,26,1500,.6); sparks(c,800,570,t-2.12,7,18,1100,.5)
def scrlogo(c): c.set_source_rgba(*hx('34387C')); c.paint(); logo(c,540,482,.5)

def set_study(c):
    grad(c,0,1200,'8C4A3A','6B3230')
    for x0 in(-130,): 
        for r in range(6):
            y=250+r*160; ln(c,[(-OX,y),(130,y)],18,hx('3E1D1C')); x=-OX
            for i in range(9):
                w=22+rnd(r,i)*18; h=90+rnd(r,i,2)*40; 
                if x+w<120: c.rectangle(x,y-h-9,w,h); fs(c,hx(['EF6A3A','46C7A4','FFC91F','C6327E','5FA0E8'][int(rnd(r,i,3)*5)]),6)
                x+=w+3
    rr(c,170,330,790,480,16); fs(c,hx('B97A45'),10); rr(c,200,360,730,420,8); fs(c,hx('1E4D43'),8)
    c.rectangle(-OX,1130,W+2*OX,70); fs(c,hx('4A2322'),8); floor(c,1200,'A9683F','6B3B27'); el(c,540,1370,520,110); fs(c,hx('17616B'),9)
    ln(c,[(985,1210),(985,820)],13); el(c,985,1214,56,16); fs(c,INK,3); poly(c,[(910,840),(1060,840),(1026,730),(944,730)]); fs(c,hx('FFE08A'),9)
def sc_end(c,t):
    u=t-S['end']; c.set_source_rgba(*hx('10112A')); c.paint()
    for i in range(16):
        a=i*2*math.pi/16+t*.12; poly(c,[(540,560)]+[(540+math.cos(a+d)*1900,560+math.sin(a+d)*1900) for d in(0,.2)]); c.set_source_rgba(*hx('2B2D63')[:3],.5); c.fill()
    with at(c,540,490,1.08,-.035): logo(c,0,0,1,pr(u,.02,.16),pr(u,.12,.26),pr(u,.3,.5),pr(u,.05,.3),edge=True)
    sparks(c,540,490,u-.15,71,30,1500,.6)
    for i,w in enumerate(('omar','dot','dash','tara','jin')):
        k=back(pr(u,.2+i*.06,.45+i*.06)); person(c,140+i*200,lerp(1700,1115,k),.66,t,w,look=(0,-.2),mood={'dash':'flat','tara':'smirk'}.get(w,'smile'),legs=False,lh=(-80,-40),rh=(80,-40))
    c.rectangle(-60,1085,1200,900); fs(c,hx('10112A'),0); tline(c,[(-60,1088),(1140,1088)],14)
    k=back(pr(u,.45,.7)); 
    with at(c,540,1188,k*(1+.03*math.sin(u*7))): rr(c,-240,-60,480,120,60); fs(c,LINE,11); txt(c,'FOLLOW',0,0,68)
    k=eo(pr(u,.5,.8))
    with at(c,540,1390+(1-k)*500): rr(c,-400,-105,800,210,28); fs(c,PAPER,10); txt(c,END_CARD[0],0,-46,fit(c,END_CARD[0],740,48,'TLCaption'),INK,'TLCaption'); txt(c,END_CARD[1],0,34,fit(c,END_CARD[1],720,40,'TLCaption'),INK,'TLCaption')

CARD=dict(tara=('TARA','Professional eye-roller',5),jin=('JIN','Breaking news. Six coffees in.',1),dot=('DOT','Fact-checker. Has receipts.',2),omar=('OMAR','Explains everything. Dad jokes.',3),dash=('DASH','Host. Dead inside, on time.',4))
def namecard(c,x,y,w,k=1,t=9,s=1):
    n,role,sar=CARD[w]
    with at(c,x,y,s):
        rr(c,-360,-80,720,160,20); fs(c,INK,8); rr(c,-360,-80,24,160,10); fs(c,hx(COL[w]),0)
        a=txt(c,n,-316,-34,62,hx(COL[w]),al='l'); txt(c,role,-316,34,fit(c,role,370,40,'TLCaption'),PAPER,'TLCaption',al='l')
        txt(c,'SARCASM',215,-44,32,PAPER)
        for i in range(5):
            on=i<sar and t>.25+i*.09; rr(c,92+i*50,-14,42,62,8); fs(c,hx(['5FE3BE','B9F23A','FFC91F','FF8A2B','EF3E36'][i]) if on else hx('3A3D66'),5)
def overlay(c,t):
    if t<S['hook'] or t>=S['end']: return
    k=eo(pr(t,S['hook']+.2,S['hook']+.5))
    with at(c,60-(1-k)*600,232):
        rr(c,0,-34,368,68,14); fs(c,INK,6); w=txt(c,'THE THIN LINE',18,0,32,PAPER,al='l'); rr(c,w+30,-23,60,46,9); fs(c,RED,0); txt(c,'TV',w+60,0,29,PAPER); ln(c,[(0,42),(368,42)],8,LINE)
    cur=[s for s in SRC if s[0]<=t]
    if cur and cur[-1][1]:
        t0,n,d=cur[-1]; k=back(pr(t,t0,t0+.25),1.2); s=f'SOURCE: {n}'+(f', {d}' if d else '')
        w=tw(c,s,34,'TLCaption')+44
        with at(c,1020-w/2,232,max(.001,k)): rr(c,-w/2,-30,w,60,30); fs(c,PAPER,6); txt(c,s,0,1,34,INK,'TLCaption')
    for w,a,b in SHOW:
        if a<=t<b: namecard(c,540-(1-back(pr(t,a,a+.25),1.1))*1000-ei(pr(t,b-.15,b))*1000,1300,w,1,t-a)
    EXTRA[0](c,t)
    for a,b,r,who in CH:
        if a<=t<b:
            full=' '.join(w for w,_ in r); size=fit(c,full,880,92,'TLCaption'); sp=tw(c,'n n',size,'TLCaption')-2*tw(c,'n',size,'TLCaption')
            W_=[tw(c,w,size,'TLCaption') for w,_ in r]; x=-(sum(W_)+sp*(len(r)-1))/2
            with at(c,540,1465,lerp(.8,1,back(pr(t,a,a+.13)))):
                for ps in(0,1):
                    X=x
                    for (w,tt),q in zip(r,W_): txt(c,w,X,0,size,INK if not ps else hx(COL[who]) if t>=tt-.03 else PAPER,'TLCaption',al='l',ol=0 if ps else 16); X+=q+sp
            break
_n=np.random.default_rng(4).normal(0,1,(H//2,W//2)).astype('f4'); _n=cv2.resize(cv2.GaussianBlur(_n,(0,0),1.1),(W,H)); TEX=cv2.merge([np.clip(248+_n*9,0,255).astype(np.uint8)]*3)
def raw(n,t):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(s); c.save(); F[n](c,t); c.restore(); return s
def arr(s): return np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)
TR=.13
def frame(t):
    i=max(j for j,s in enumerate(ep.SC) if s[1]<=t+1e-6); n,a,b=ep.SC[i]; u=None
    if n!='intro' and t<a+TR: u=1-(t-a)/TR; d=1
    elif i+1<len(ep.SC) and t>b-TR: u=1-(b-t)/TR; d=-1
    s=raw(n,t)
    if u is not None and u>.02:
        im=arr(s); im=cv2.warpAffine(im,np.float32([[1,0,d*W*.75*u**2],[0,1,0]]),(W,H),borderMode=cv2.BORDER_REFLECT); im=cv2.blur(im,(int(8+260*u)|1,1))
        s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); arr(s)[:]=im; s.mark_dirty(); c=cairo.Context(s)
        L=(-40,W*u*1.1) if d<0 else (W*(1-u),W+40); tline(c,[(L[0],760),(L[1],760)],20); sparks(c,L[1] if d<0 else L[0],760,.12,int(t*30),16,1300,.4)
    c=cairo.Context(s); overlay(c,t); s.flush()
    return cv2.multiply(cv2.cvtColor(arr(s),cv2.COLOR_BGRA2RGB),TEX,scale=1/250)

def ready(g):
    """call at the end of an episode's scenes.py with globals()"""
    F.setdefault('intro',sc_intro); F.setdefault('end',sc_end)
    for d in(globals(),g): kit.__dict__.update({k:v for k,v in d.items() if k.startswith('set_')})
def cards(*L): SHOW[:]=[(w,a,b) for w,a,b in L]
def stick_mic(c): rr(c,-9,-20,18,64,6); fs(c,INK,4); el(c,0,-38,22,26); fs(c,LINE,8)
def noise(c,words,x0,y0,x1,y1,cell,seed=1,cols=('4F3E9C','44348A','5E4BB0'),keep=lambda x,y:True):
    j=0; ny=max(1,int((y1-y0)/cell*1.35)); nx=max(1,int((x1-x0)/cell/1.75))
    for r in range(ny):
        for q in range(nx+1):
            x=x0+(q+.5*(r%2))*(x1-x0)/nx+(rnd(seed,r,q)-.5)*cell*.35; y=y0+(r+.5)*(y1-y0)/ny+(rnd(seed,q,r,2)-.5)*cell*.25
            if not keep(x,y): continue
            s=words[j%len(words)]; j+=1; z=cell*(.27+.1*rnd(seed,r,q,3))
            with at(c,x,y,1,(rnd(seed,r,q,4)-.5)*.5):
                w=tw(c,s,z)+z*1.2; col=hx(cols[int(rnd(seed,r,q,5)*3)]); sd=1 if rnd(seed,r,q,6)>.5 else -1
                poly(c,[(sd*w*.12,z*.7),(sd*w*.32,z*1.65),(sd*w*.36,z*.6)]); fs(c,col,cell*.045,hx('241A56')); rr(c,-w/2,-z*.95,w,z*1.9,z*.7); fs(c,col,cell*.045,hx('241A56'))
                poly(c,[(sd*w*.13,z*.6),(sd*w*.31,z*1.4),(sd*w*.35,z*.5)]); fs(c,col,0); txt(c,s,0,0,z,hx('241A56'))

def popin(c,t,t0,x,y,s,who,**k): u=back(pr(t,t0-.12,t0+.12),1.2); person(c,x,lerp(2080,y,u),s,t,who,mouth=mouth(who,t),legs=False,**k)
def plate(c,s,x,y,z,fill=PAPER,col=INK,k=1,rot=0):
    if k<=0: return
    with at(c,x,y,back(k),rot): w=tw(c,s,z)+z*1.1; rr(c,-w/2,-z*.85,w,z*1.7,z*.3); fs(c,fill,9); txt(c,s,0,z*.03,z,col)
def minicar(c,x,y,s,col,t,bolt=False,drv=None):
    with at(c,x,y,s):
        c.move_to(-175,40);c.curve_to(-185,-20,-130,-28,-98,-32);c.curve_to(-60,-100,50,-104,92,-34);c.curve_to(150,-26,180,-8,174,40);c.close_path(); fs(c,hx(col),10)
        for p in([(-72,-34),(-48,-78),(-4,-80),(-4,-34)],[(12,-34),(12,-80),(48,-74),(68,-34)]): poly(c,p); fs(c,hx('CDEFFB'),7)
        for q in(-100,100):
            el(c,q,44,37); fs(c,INK,6); el(c,q,44,17); fs(c,hx('C9CEDD'),5); a=t*14; ln(c,[(q-13*math.cos(a),44-13*math.sin(a)),(q+13*math.cos(a),44+13*math.sin(a))],5)
        if bolt: poly(c,[(8,-22),(-16,10),(0,10),(-8,34),(18,0),(2,0)]); fs(c,LINE,5)
def bus(c,x,y,s,t,omar=False):
    with at(c,x,y,s):
        rr(c,-300,-170,600,210,34); fs(c,hx('FFC91F'),10); rr(c,-300,-30,600,24,0); fs(c,RED,0)
        for i in range(5): rr(c,-270+i*96,-140,80,86,10); fs(c,hx('CDEFFB'),7)
        rr(c,214,-140,68,150,10); fs(c,hx('CDEFFB'),7)
        if omar:
            c.save(); rr(c,-174,-140,80,86,10); c.clip(); person(c,-134,60,.46,t,'omar',legs=False,mood='smile'); c.restore(); rr(c,-174,-140,80,86,10); fs(c,None,7)
        for q in(-190,190): el(c,q,44,44); fs(c,INK,6); el(c,q,44,20); fs(c,hx('C9CEDD'),5)
