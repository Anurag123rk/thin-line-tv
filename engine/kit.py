# THE THIN LINE TV - reusable drawing kit (characters, sets, props, captions)
try: import cairo
except ImportError: import cairocffi as cairo
import numpy as np, math, random, cv2
W,H=1080,1920
import os,glob
_R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')); os.environ['PATH']=os.path.join(_R,'bin')+os.pathsep+os.environ['PATH']
if os.name=='nt': # make the show's fonts visible to this program only
    import ctypes
    for _f in glob.glob(os.path.join(_R,'fonts','*.ttf')): ctypes.windll.gdi32.AddFontResourceExW(_f,0x10,0)
def _fonts():
    c=cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24,10,10)); w=[]
    for f in('TLDisplay','TLCaption','TLHand','surely-no-such-font'): c.select_font_face(f); c.set_font_size(100); w.append(round(c.text_extents('THIN line 14%')[4]))
    if w[3] in w[:3]: raise SystemExit('The fonts in fonts/ are not available, so the lettering would be wrong. Install them (select all, right-click, Install) and run again.')
_fonts()
def hx(s,a=1): s=s.lstrip('#'); return tuple(int(s[i:i+2],16)/255 for i in(0,2,4))+(a,)
INK=hx('14142B'); PAPER=hx('FFFDF6'); LINE=hx('FFC91F'); RED=hx('EF3E36'); BLUE=hx('2F5FD0'); CORAL=hx('F0604D')
PETROL=hx('17616B'); WHITE=(1,1,1,1)
cl=lambda x,a=0.,b=1.:max(a,min(b,x))
def pr(t,a,b): return cl((t-a)/(b-a)) if b>a else float(t>=a)
def eo(x): return 1-(1-x)**3
def ei(x): return x**3
def eio(x): return x*x*(3-2*x)
def back(x,s=1.9): x=cl(x); return 1+(s+1)*(x-1)**3+s*(x-1)**2
def lerp(a,b,u): return a+(b-a)*u
def rnd(*k): return random.Random(hash(k)&0xffffffff).random()
class at:
    def __init__(s,c,x=0,y=0,sc=1,rot=0,sy=None): s.c=c;s.a=(x,y,sc,rot,sc if sy is None else sy)
    def __enter__(s):
        c=s.c;c.save();x,y,k,r,sy=s.a;c.translate(x,y);c.rotate(r);c.scale(k if abs(k)>1e-3 else 1e-3,sy if abs(sy)>1e-3 else 1e-3);return c
    def __exit__(s,*a): s.c.restore()
def fs(c,fill,lw=8,ink=INK):
    if fill: c.set_source_rgba(*fill); (c.fill_preserve if lw else c.fill)()
    if lw: c.set_source_rgba(*ink); c.set_line_width(lw); c.set_line_join(1); c.set_line_cap(1); c.stroke()
    c.new_path()
def rr(c,x,y,w,h,r):
    r=min(r,w/2,h/2); c.new_sub_path()
    for cx,cy,a in((x+w-r,y+r,-90),(x+w-r,y+h-r,0),(x+r,y+h-r,90),(x+r,y+r,180)): c.arc(cx,cy,r,math.radians(a),math.radians(a+90))
    c.close_path()
def el(c,x,y,rx,ry=None):
    ry=rx if ry is None else ry; c.save();c.translate(x,y);c.scale(max(rx,.01),max(ry,.01));c.new_sub_path();c.arc(0,0,1,0,7);c.restore()
def poly(c,p,close=True):
    c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]
    if close:c.close_path()
def ln(c,p,w,col=INK):
    poly(c,p,False); fs(c,None,w,col)
def smooth(c,p,close=False):
    n=len(p); g=(lambda i:p[i%n]) if close else (lambda i:p[max(0,min(n-1,i))])
    c.move_to(*p[0])
    for i in range(n if close else n-1):
        a,b,d,e=g(i-1),g(i),g(i+1),g(i+2)
        c.curve_to(b[0]+(d[0]-a[0])/6,b[1]+(d[1]-a[1])/6,d[0]-(e[0]-b[0])/6,d[1]-(e[1]-b[1])/6,*d)
    if close:c.close_path()
def tw(c,s,size,font='TLDisplay'):
    c.select_font_face(font); c.set_font_size(size); return c.text_extents(s)[4]
def txt(c,s,x,y,size,col=INK,font='TLDisplay',al='c',ol=0,olc=INK):
    """y = vertical middle of capitals"""
    w=tw(c,s,size,font); cap=-c.text_extents('H')[1]
    c.move_to(x-(w/2 if al=='c' else w if al=='r' else 0),y+cap/2); c.text_path(s)
    if ol: c.set_source_rgba(*olc); c.set_line_width(ol*2); c.set_line_join(1); c.stroke_preserve()
    c.set_source_rgba(*col); c.fill(); return w
def fit(c,s,maxw,size,font='TLDisplay'):
    w=tw(c,s,size,font); return size*min(1,maxw/w)
def tline(c,p,w=13,sm=False):
    for ww,col in((w+13,INK),(w,LINE)):
        (smooth(c,p) if sm else poly(c,p,False)); fs(c,None,ww,col)
def sparks(c,x,y,age,seed=0,n=16,pw=900,life=.55,g=1700,spread=math.pi*2,dr=-math.pi/2,w=8):
    if age<0 or age>life: return
    for i in range(n):
        a=dr+(rnd(seed,i,1)-.5)*spread; v=pw*(.35+.65*rnd(seed,i,2)); L=life*(.5+.5*rnd(seed,i,3))
        if age>L: continue
        f=lambda q:(x+math.cos(a)*v*q,y+math.sin(a)*v*q+.5*g*q*q)
        p,q=f(age),f(max(0,age-.05)); k=1-age/L
        c.move_to(*q);c.line_to(*p); fs(c,None,w*k+2,LINE if i%3 else WHITE)
def star(c,x,y,r,n=9,rot=0,inner=.55):
    poly(c,[(x+math.cos(rot+i*math.pi/n)*(r if i%2==0 else r*inner),y+math.sin(rot+i*math.pi/n)*(r if i%2==0 else r*inner)) for i in range(2*n)])

# ---------- cast ----------
def limb(c,a,b,L,bend,w=15):
    dx,dy=b[0]-a[0],b[1]-a[1]; d=math.hypot(dx,dy) or 1
    h=math.sqrt(max(0,L*L-(d/2)**2)); mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2
    ex,ey=mx-dy/d*h*bend,my+dx/d*h*bend
    qx,qy=2*ex-mx,2*ey-my; k=.8; qx,qy=lerp(mx,qx,k),lerp(my,qy,k)
    c.move_to(*a); c.curve_to(lerp(a[0],qx,.67),lerp(a[1],qy,.67),lerp(b[0],qx,.67),lerp(b[1],qy,.67),*b); fs(c,None,w)
def headpath(c,t,seed,R=100):
    k=int(t*7); p=[]
    for i in range(14):
        a=i*2*math.pi/14; r=R*(1+.012*(rnd(seed,k,i)-.5)*2); p.append((math.cos(a)*r*1.04,math.sin(a)*r*.97))
    smooth(c,p,True)
def face(c,t,seed,look=(0,0),mouth=0,mood='flat',brow=(0,0),blink=None,skin=PAPER,lid=0,es=1,who=''):
    lx,ly=look[0]*20,look[1]*14
    bl=blink if blink is not None else (1 if (t*1.0+seed*1.37)%3.1<.11 else 0)
    for s in(-1,1):
        ex,ey=lx+s*35,-6+ly
        if bl: ln(c,[(ex-13,ey+4),(ex+13,ey+4)],8)
        else:
            el(c,ex,ey,11*es,18*es); c.set_source_rgba(*INK); c.fill(); el(c,ex-3,ey-(7 if not lid else -2)*es,3.6*es); c.set_source_rgba(*WHITE); c.fill()
            if lid: c.rectangle(ex-18,ey-24,36,24-18+36*lid); c.set_source_rgba(*skin); c.fill(); ln(c,[(ex-17,ey-18+36*lid),(ex+17,ey-18+36*lid)],8)
        by=-40+ly-brow[1]*16-(15 if who=='tara' and s==1 else 0)-(5 if es>1 else 0); ln(c,[(ex-s*17,by+brow[0]*11),(ex+s*17,by-brow[0]*11)],15 if who=='omar' else 9,hx('E9EAF0') if who=='omar' and False else INK)
    mx,my=lx*1.1,42+ly*.7
    if mouth>.12:
        el(c,mx,my+3,17+7*mouth,5+19*mouth); fs(c,hx('7A1F2B'),7)
    elif mood=='smile': c.move_to(mx-25,my-5);c.curve_to(mx-12,my+13,mx+12,my+13,mx+25,my-5);fs(c,None,8)
    elif mood=='sad': c.move_to(mx-22,my+8);c.curve_to(mx-10,my-7,mx+10,my-7,mx+22,my+8);fs(c,None,8)
    elif mood=='smirk': c.move_to(mx-20,my+3);c.curve_to(mx-5,my+8,mx+12,my+4,mx+24,my-9);fs(c,None,8)
    else: ln(c,[(mx-19,my),(mx+19,my)],8)
def hair_back(c,kind):
    if kind=='dot':
        P=[(4+math.cos(a)*44,-128+math.sin(a)*34,27) for a in [i*2*math.pi/8 for i in range(8)]]
        for x,y,r in P: el(c,x,y,r); fs(c,hx('6B2D73'),16)
        for x,y,r in P+[(4,-128,46)]: el(c,x,y,r); fs(c,hx('6B2D73'),0)
    if kind=='tara':
        c.move_to(-40,-104);c.curve_to(-150,-96,-134,30,-132,120);c.curve_to(-100,146,-70,138,-52,120);c.line_to(52,120);c.curve_to(70,138,100,146,132,120);c.curve_to(134,30,150,-96,40,-104);c.close_path(); fs(c,hx('33203F'),9)
    if kind=='jin':
        P=[(-104,-10),(-138,-46),(-104,-58),(-120,-104),(-74,-92),(-66,-150),(-22,-104),(8,-164),(34,-104),(82,-146),(80,-88),(128,-92),(104,-46),(136,-22),(104,-4)]
        poly(c,P); fs(c,hx('2A2340'),9)
        for a,b,d in((2,4,3),(4,6,5),(6,8,7),(8,10,9)):
            (x1,y1),(x2,y2),(x0,y0)=P[a],P[b],P[d]; poly(c,[(lerp(x0,x1,.42),lerp(y0,y1,.42)),(x0,y0+3),(lerp(x0,x2,.42),lerp(y0,y2,.42))]); fs(c,hx('3FD0E8'),5)
    if kind=='omar': el(c,0,-14,115,104); fs(c,hx('DDE1EA'),9)
def hair(c,kind,t,seed,zap=0):
    if kind=='dash':
        s=math.sin(t*3.1)*8+zap*rnd(int(t*20),3)*16
        p=[(0,-96),(10,-128),(-16+s*.5,-152),(-6+s,-186)]
        smooth(c,p); fs(c,None,12)
        el(c,-6+s,-190,13); fs(c,LINE,7)
        if zap>0:
            for i in range(6):
                a=rnd(int(t*15),i)*6.28; r=30+34*rnd(int(t*15),i,2)
                ln(c,[(-6+s+math.cos(a)*22,-190+math.sin(a)*22),(-6+s+math.cos(a)*r,-190+math.sin(a)*r)],7,LINE)
    else:
        col={'dot':'6B2D73','us':'7B4A2D','cn':'2A2A3C','tara':'33203F','jin':'2A2340','omar':'DDE1EA'}[kind]
        c.save(); headpath(c,t,seed); c.clip()
        if kind=='dot': c.move_to(-130,-130);c.line_to(130,-130);c.line_to(130,-8);c.curve_to(78,-26,40,-62,14,-70);c.curve_to(-30,-62,-84,-34,-130,6)
        elif kind=='tara': c.move_to(-130,-130);c.line_to(130,-130);c.line_to(130,60);c.curve_to(98,10,84,-46,-30,-84);c.curve_to(-60,-60,-92,-30,-92,60);c.line_to(-130,60)
        elif kind=='jin': c.move_to(-130,-130);c.line_to(130,-130);c.line_to(130,-16);[c.line_to(*p) for p in((92,-40),(70,-66),(48,-44),(22,-70),(-4,-46),(-30,-72),(-54,-44),(-80,-62),(-130,-10))]
        elif kind=='omar': c.move_to(-130,-130);c.line_to(130,-130);c.line_to(130,20);c.curve_to(92,-20,96,-66,40,-74);c.curve_to(-10,-62,-70,-90,-88,-40);c.line_to(-130,20)
        elif kind=='us': c.move_to(-130,-130);c.line_to(130,-130);c.line_to(130,-20);c.curve_to(96,-52,70,-62,44,-60);c.curve_to(-10,-50,-70,-64,-130,-14)
        else: c.move_to(-130,-130);c.line_to(130,-130);c.line_to(130,-14);c.curve_to(70,-64,10,-50,-44,-60);c.curve_to(-70,-62,-96,-52,-130,-20)
        c.close_path(); fs(c,hx(col),8); c.restore(); headpath(c,t,seed); fs(c,None,9)
def flagpin(c,k,x,y):
    if k=='us': flag_us(c,x-21,y-14,42,28,3)
    if k=='cn': flag_cn(c,x-21,y-14,42,28,3)
LOOKS={'dash':dict(suit='233A7A',tie='FFC91F',skin='F8DCC2',seed=1),
'dot':dict(suit='46C7A4',tie=None,skin='A9714A',seed=2),
'tara':dict(suit='C6327E',tie=None,skin='D2A06F',seed=5,lid=.42),
'jin':dict(suit='FF8A2B',tie=None,skin='F4D0A0',seed=6,eye=1.28),
'omar':dict(suit='7D5B45',tie=None,skin='DFAE7C',seed=7),
'us':dict(suit='2F5FD0',tie='FFFFFF',skin='FFFDF6',seed=3),'cn':dict(suit='D9342B',tie='FFC91F',skin='FFFDF6',seed=4)}
def person(c,x,y,s,t,who,look=(0,0),mouth=0,mood='flat',brow=(0,0),lh=(-85,-60),rh=(85,-60),feet=((-34,170),(34,170)),
           sit=False,lean=0,flip=1,zap=0,bl=False,br=False,held=None,tilt=0,nod=0,legs=True,blink=None,squash=0):
    """origin=hip. lh/rh hands in local units. bl/br: arm behind body. held={'l':fn,'r':fn}"""
    L=LOOKS[who]; seed=L['seed']; SK=hx(L['skin']); held=held or {}
    br_=math.sin(t*2.4+seed)*3
    c.save(); c.translate(x,y); c.scale(s*flip*(1+squash*.5),s*(1-squash)); 
    def leg():
        for sg,f in zip((-1,1),feet):
            limb(c,(sg*24,-8),f,92,-sg if sit else -sg*.3)
            el(c,f[0]+sg*10,f[1]+2,27,13); fs(c,INK,4)
    if legs: leg()
    c.rotate(lean)
    def arm(sg,h,k):
        A=(sg*47,-172+br_); dx,dy=h[0]-A[0],h[1]-A[1]; d=math.hypot(dx,dy) or 1
        limb(c,A,h,88,max((1,-1),key=lambda q:q*(-dy*sg+.7*dx)/d))
        if k in held: 
            c.save();c.translate(*h);held[k](c);c.restore()
        el(c,h[0],h[1],18); fs(c,SK,8)
    if bl: arm(-1,lh,'l')
    if br: arm(1,rh,'r')
    # body
    c.move_to(-50,-205+br_);c.curve_to(-20,-222+br_,20,-222+br_,50,-205+br_);c.curve_to(64,-140,62,-60,68,0);c.curve_to(30,12,-30,12,-68,0);c.curve_to(-62,-60,-64,-140,-50,-205+br_);c.close_path()
    fs(c,hx(L['suit']),9)
    poly(c,[(-26,-212+br_),(26,-212+br_),(0,-120)]); fs(c,PAPER,6)
    if L['tie']: poly(c,[(-9,-196+br_),(9,-196+br_),(14,-122),(0,-100),(-14,-122)]); fs(c,hx(L['tie']),6)
    else: ln(c,[(0,-120),(0,-10)],6)
    if who in('us','cn'):
        c.save(); c.translate(38,-140); c.scale(flip,1); flagpin(c,who,0,0); c.restore()
    if who=='dash': el(c,36,-140,8); fs(c,LINE,4)
    if who=='omar':
        for sg in(-1,1): poly(c,[(0,-192+br_),(sg*34,-212+br_),(sg*34,-174+br_)]); fs(c,RED,6)
        el(c,0,-192+br_,9); fs(c,RED,6)
    if who=='jin':
        rr(c,-34,-78,68,44,12); fs(c,None,6)
        for sg in(-1,1): ln(c,[(sg*12,-186+br_),(sg*14,-140+br_)],6,PAPER)
    if who=='tara': ln(c,[(-15,-196+br_),(0,-176+br_),(15,-196+br_)],5,LINE)
    # head
    with at(c,look[0]*7,-302+br_*1.3+nod*22,1,tilt):
        hair_back(c,who)
        if who=='tara':
            for sg in(-1,1): el(c,sg*106,42,15,19); fs(c,None,7,LINE)
        headpath(c,t,seed); fs(c,SK,9)
        if who!='dash': hair(c,who,t,seed)
        face(c,t,seed,look,mouth,mood,brow,blink,SK,L.get('lid',0) if mouth<9 else 0,L.get('eye',1),who)
        if who=='tara': el(c,look[0]*22+15,24+look[1]*10,4.5); fs(c,LINE,0)
        if who=='jin':
            c.new_sub_path(); c.arc(0,-4,113,math.pi+.12,-.12); fs(c,None,24); c.new_sub_path(); c.arc(0,-4,113,math.pi+.12,-.12); fs(c,None,11,LINE)
            for sg in(-1,1): rr(c,sg*110-19,-30,38,66,16); fs(c,LINE,8)
        if who=='omar':
            lx,ly=look[0]*20,look[1]*14; W_=hx('DDE1EA'); m_=mouth*7
            c.move_to(lx,26+ly);c.curve_to(lx+20,14+ly,lx+50,22+ly,lx+62,46+ly+m_*.4);c.curve_to(lx+40,50+ly,lx+16,46+ly,lx,38+ly);c.curve_to(lx-16,46+ly,lx-40,50+ly,lx-62,46+ly+m_*.4);c.curve_to(lx-50,22+ly,lx-20,14+ly,lx,26+ly);c.close_path(); fs(c,W_,7)
        if who=='dot':
            lx,ly=look[0]*20,look[1]*14
            for sg in(-1,1): el(c,lx+sg*35,-5+ly,29,30); fs(c,None,6,hx('EF6A3A'))
            ln(c,[(lx-7,-6+ly),(lx+7,-6+ly)],6,hx('EF6A3A'))
        if who=='dash': hair(c,who,t,seed,zap)
    if not bl: arm(-1,lh,'l')
    if not br: arm(1,rh,'r')
    c.restore()

# ---------- props ----------
def flag_us(c,x,y,w,h,lw=6):
    c.save(); c.rectangle(x,y,w,h); c.clip()
    for i in range(13): c.rectangle(x,y+i*h/13,w,h/13+1); c.set_source_rgba(*(hx('C8313E') if i%2==0 else WHITE)); c.fill()
    c.rectangle(x,y,w*.42,h*7/13); c.set_source_rgba(*hx('2B3F86')); c.fill()
    if w>80:
        for r in range(5):
            for q in range(6): star(c,x+w*.42*(q+.5)/6,y+h*7/13*(r+.5)/5,w*.013,5,-math.pi/2,.4); c.set_source_rgba(*WHITE); c.fill()
    c.restore(); c.rectangle(x,y,w,h); fs(c,None,lw)
def flag_cn(c,x,y,w,h,lw=6):
    c.rectangle(x,y,w,h); fs(c,hx('DE2B22'),lw); c.set_source_rgba(*hx('FFDE00'))
    u=w/30; star(c,x+5*u,y+5*u*h/(w*2/3),3*u,5,-math.pi/2,.382); c.fill()
    if w>80:
        for px,py in((10,2),(12,4),(12,7),(10,9)): star(c,x+px*u,y+py*u,u,5,math.atan2(5-py,5-px),.382); c.fill()
def chip(c,x,y,s=1,lock=False,rot=0):
    with at(c,x,y,s,rot):
        for i in(-30,0,30):
            for a,b in(((i,-68),(i,68)),((-68,i),(68,i))): ln(c,[a,b],10,hx('8E97B5'))
        rr(c,-52,-52,104,104,12); fs(c,hx('2C7A5B'),8); rr(c,-28,-28,56,56,6); fs(c,hx('1B2D3F'),6)
        txt(c,'AI',0,0,30,LINE)
        if lock:
            c.new_sub_path(); c.arc(34,20,17,math.pi,0); fs(c,None,10); rr(c,8,20,52,42,8); fs(c,LINE,7)
def rock(c,x,y,s=1,seed=0,col='A58BD6'):
    with at(c,x,y,s,0):
        n=8; p=[(math.cos(i*2*math.pi/n)*62*(.82+.3*rnd(seed,i)),math.sin(i*2*math.pi/n)*48*(.82+.3*rnd(seed,i,5))) for i in range(n)]
        poly(c,p); fs(c,hx(col),8)
        poly(c,[(-22,-22),(6,-30),(16,-6),(-12,2)]); c.set_source_rgba(1,1,1,.45); c.fill()
        ln(c,[(16,-6),(34,14)],5)
def phone(c,x,y,s=1,rot=0):
    with at(c,x,y,s,rot):
        rr(c,-70,-125,140,250,24); fs(c,hx('22263F'),9); rr(c,-56,-104,112,196,10); fs(c,hx('6FC7E8'),5)
        el(c,0,108,8); c.set_source_rgba(*PAPER); c.fill()
        for i in range(3): rr(c,-42,-86+i*44,84,32,8); fs(c,[LINE,CORAL,PAPER][i],5)
def car(c,x,y,s=1):
    with at(c,x,y,s):
        c.move_to(-175,40);c.curve_to(-185,-20,-130,-28,-98,-32);c.curve_to(-60,-100,50,-104,92,-34);c.curve_to(150,-26,180,-8,174,40);c.close_path(); fs(c,hx('3DBE8B'),9)
        c.move_to(-72,-34);c.curve_to(-48,-78,-20,-80,-4,-80);c.line_to(-4,-34);c.close_path(); fs(c,hx('CDEFFB'),6)
        c.move_to(12,-34);c.line_to(12,-80);c.curve_to(38,-78,56,-60,68,-34);c.close_path(); fs(c,hx('CDEFFB'),6)
        for q in(-100,100): el(c,q,44,37); fs(c,INK,6); el(c,q,44,16); fs(c,hx('C9CEDD'),5)
        poly(c,[(8,-22),(-16,10),(0,10),(-8,34),(18,0),(2,0)]); fs(c,LINE,5)
def clock(c,x,y,s,t,ring=0):
    j=math.sin(t*70)*.09*ring
    with at(c,x+math.sin(t*90)*5*ring,y,s,j):
        for q in(-1,1):
            ln(c,[(q*34,58),(q*48,80)],12); el(c,q*42,-66,26,22); fs(c,RED,8)
        el(c,0,0,74); fs(c,RED,9); el(c,0,0,56); fs(c,PAPER,6)
        txt(c,'JUL',0,-16,27); txt(c,'10',0,20,40,RED)
def pen(c,x,y,rot,s=1):
    with at(c,x,y,s,rot):
        poly(c,[(0,0),(-22,-62),(22,-62)]); fs(c,LINE,8); rr(c,-30,-300,60,240,16); fs(c,INK,8); rr(c,-30,-110,60,22,4); fs(c,LINE,6)
        ln(c,[(0,0),(0,-34)],5)
def stamp(c,s,x,y,size,k,rot=-.1,col=RED):
    if k<=0: return
    z=lerp(2.6,1,eo(cl(k)))
    with at(c,x,y,z,rot):
        w=tw(c,s,size)+size*.9; rr(c,-w/2,-size*.85,w,size*1.7,16); fs(c,PAPER[:3]+(cl(k*2),),size*.13,col[:3]+(cl(k*2),)); txt(c,s,0,0,size,col[:3]+(cl(k*2),))
def bubble(c,s,x,y,size,k,tail=(0,60)):
    if k<=0:return
    with at(c,x,y,back(k)):
        w=tw(c,s,size,'TLHand')+size*1.1; h=size*1.5
        poly(c,[(-26,h/2-8),tail,(26,h/2-8)]); fs(c,PAPER,8); rr(c,-w/2,-h/2,w,h,h/2); fs(c,PAPER,8)
        poly(c,[(-21,h/2-12),(tail[0]*.6,lerp(h/2,tail[1],.5)),(21,h/2-12)]); c.set_source_rgba(*PAPER); c.fill()
        txt(c,s,0,0,size,INK,'TLHand')
def logo(c,x,y,s=1,k1=1,k2=1,k3=1,kl=1,edge=False):
    """stacked wordmark with the line running between the rows"""
    with at(c,x,y,s):
        if k1>0:
            with at(c,0,-112,lerp(2.2,1,eo(cl(k1)))): txt(c,'THE THIN',0,0,150,PAPER,ol=15)
        if k2>0:
            with at(c,0,112,lerp(2.2,1,eo(cl(k2)))):
                txt(c,'LINE',-118,0,150,PAPER,ol=15)
        if kl>0:
            e=900 if edge else 440; tline(c,[(-e,0),(lerp(-e,e,kl),0)],17)
        if k3>0:
            with at(c,262,116,back(k3),-.05): rr(c,-118,-72,236,144,30); fs(c,RED,15); txt(c,'TV',0,0,104,PAPER)

# ---------- sets (static, cached) ----------
BS=1.12; OX,OY=160,160
_c={}
def bg(c,name):
    if name not in _c:
        s=cairo.ImageSurface(cairo.FORMAT_RGB24,int((W+2*OX)*BS),int((H+2*OY)*BS)); k=cairo.Context(s); k.scale(BS,BS); k.translate(OX,OY); globals()['set_'+name](k); _c[name]=s
    c.save(); c.translate(-OX,-OY); c.scale(1/BS,1/BS); c.set_source_surface(_c[name],0,0); c.get_source().set_filter(cairo.FILTER_BILINEAR if hasattr(cairo,'FILTER_BILINEAR') else 4); c.paint(); c.restore()
def grad(c,y0,y1,a,b):
    g=cairo.LinearGradient(0,y0,0,y1); g.add_color_stop_rgba(0,*hx(a)); g.add_color_stop_rgba(1,*hx(b)); c.set_source(g); c.rectangle(-OX,-OY,W+2*OX,H+2*OY); c.fill()
def floor(c,y,a,b,planks=True,vx=540):
    g=cairo.LinearGradient(0,y,0,H); g.add_color_stop_rgba(0,*hx(a)); g.add_color_stop_rgba(1,*hx(b)); c.set_source(g); c.rectangle(-OX,y,W+2*OX,H+OY-y); c.fill()
    if planks:
        for i in range(-14,15): ln(c,[(vx+i*110,y),(vx+i*330,H+OY)],4,INK[:3]+(.22,))
    ln(c,[(-OX,y),(W+OX,y)],9)
def set_studio(c):
    grad(c,0,1180,'1D7480','125059')
    for i in range(-1,8): ln(c,[(i*180-10,-OY),(i*180-10,1180)],5,INK[:3]+(.18,))
    # skirting
    c.rectangle(-OX,1110,W+2*OX,70); fs(c,hx('0E3F47'),8); floor(c,1180,'9A5A3C','5E3226')
    el(c,540,1350,560,130); fs(c,hx('5B3A86'),9); el(c,540,1350,480,100); fs(c,None,7,hx('8C62C2'))
    # lamp
    ln(c,[(1000,1200),(1000,620)],14); el(c,1000,1206,62,18); fs(c,INK,4); poly(c,[(930,640),(1070,640),(1040,520),(960,520)]); fs(c,hx('FFE08A'),9)
    # plant
    for a in(-1.05,-.6,-.2,.25,.7):
        with at(c,72,1080,1,a): c.move_to(0,0);c.curve_to(-52,-90,-30,-190,0,-240);c.curve_to(30,-190,52,-90,0,0); fs(c,hx('3FA66B'),8); ln(c,[(0,-20),(0,-190)],5)
    poly(c,[(12,1070),(132,1070),(116,1210),(28,1210)]); fs(c,PAPER,9)
    # screen
    rr(c,180,320,720,360,30); fs(c,INK,8); rr(c,204,344,672,312,14); fs(c,hx('0B2A4A'),0)
def sofa(c,front=False):
    if not front:
        el(c,540,1258,470,34); c.set_source_rgba(0,0,0,.25); c.fill()
        for x in(170,880): rr(c,x,1200,34,54,6); fs(c,hx('3A1E1A'),7)
        rr(c,150,850,780,330,70); fs(c,CORAL,10); ln(c,[(540,872),(540,1080)],7)
        for q in(330,750): el(c,q,950,9); fs(c,hx('B83C30'),4)
        rr(c,190,1060,352,108,30); fs(c,hx('FF7F68'),9); rr(c,538,1060,352,108,30); fs(c,hx('FF7F68'),9)
        rr(c,160,1140,760,74,20); fs(c,CORAL,9)
    else:
        for x in(112,846): rr(c,x,980,122,236,54); fs(c,hx('E2503F'),10); el(c,x+61,1034,30); fs(c,None,6)
def ctable(c):
    el(c,540,1372,300,20); c.set_source_rgba(0,0,0,.25); c.fill()
    for x in(330,730): ln(c,[(x,1290),(x+(x-540)*.12,1370)],18)
    rr(c,260,1262,560,36,16); fs(c,hx('F2C48D'),9)
def mug(c,x,y):
    c.new_sub_path(); c.arc(x+40,y-32,19,-1.6,1.6); fs(c,None,10); rr(c,x-36,y-68,72,68,10); fs(c,PAPER,8); ln(c,[(x-34,y-33),(x+34,y-33)],9,LINE)
def set_room(c):
    grad(c,0,1180,'CDEBDB','A6D4C3')
    for i in range(-1,6): rr(c,i*230-60,760,190,330,8); fs(c,None,6,INK[:3]+(.16,))
    for x in(330,):
        rr(c,x,300,420,560,10); fs(c,hx('8FD0F2'),12)
        el(c,430,560,60,26);el(c,480,540,52,34);el(c,640,470,70,28);el(c,600,452,40,30); c.set_source_rgba(1,1,1,.85); c.fill()
        ln(c,[(540,300),(540,860)],10); ln(c,[(330,560),(750,560)],10); rr(c,306,856,468,30,8); fs(c,PAPER,9)
    for sg,x in((1,250),(-1,830)):
        c.move_to(x-20*sg,270);c.line_to(x+120*sg,270);c.curve_to(x+110*sg,520,x+20*sg,640,x-6*sg,900);c.line_to(x-70*sg,900);c.curve_to(x-40*sg,640,x-30*sg,440,x-20*sg,270);c.close_path(); fs(c,hx('6B2D73'),9)
    ln(c,[(160,268),(920,268)],18)
    c.rectangle(-OX,1110,W+2*OX,70); fs(c,PAPER,8); floor(c,1180,'C98A5A','8A5434')
    for x,f in((84,flag_us),(996,flag_cn)):
        ln(c,[(x,1240),(x,520)],14,hx('8A6A2A')); el(c,x,1242,56,15); fs(c,hx('8A6A2A'),7); el(c,x,508,16); fs(c,LINE,7)
        if x<500: f(c,x+7,540,170,115,7)
        else: f(c,x-177,540,170,115,7)
def set_port(c):
    grad(c,100,1200,'FF9E6E','FFD9A0')
    el(c,540,700,190); c.set_source_rgba(*hx('FFF0C9')); c.fill()
    for x,s in((-10,1),(880,.9)):
        with at(c,x,1080,s):
            for a in(0,150): ln(c,[(a,0),(a+20,-560)],20,hx('8C3F5E'))
            ln(c,[(-90,-560),(330,-560)],24,hx('8C3F5E')); ln(c,[(80,-680),(-90,-560)],9,hx('8C3F5E')); ln(c,[(80,-680),(330,-560)],9,hx('8C3F5E')); ln(c,[(80,-680),(80,-560)],16,hx('8C3F5E'))
            ln(c,[(10,-280),(160,-280)],14,hx('8C3F5E'))
    c.rectangle(-OX,1080,W+2*OX,300); fs(c,hx('2E8FA6'),8)
    for i in range(22): x=rnd(i,9)*1300-100;y=1105+rnd(i,8)*130; ln(c,[(x,y),(x+70,y)],6,(1,1,1,.5))
    floor(c,1270,'8D93A8','5A6079',False)
    for i in range(-2,14): poly(c,[(i*110,1290),(i*110+55,1290),(i*110+25,1325),(i*110-30,1325)]); c.set_source_rgba(*LINE); c.fill()
def container(c,x,y,w,h,col):
    c.rectangle(x,y,w,h); fs(c,hx(col),9)
    for i in range(1,12): ln(c,[(x+i*w/12,y+12),(x+i*w/12,y+h-12)],5,INK[:3]+(.2,))
def set_hill(c):
    grad(c,0,1180,'141A44','3D4C9A')
    for i in range(70): el(c,rnd(i,1)*1400-160,rnd(i,2)*800,2+3*rnd(i,3)); c.set_source_rgba(1,1,1,.8); c.fill()
    P=hx('F3EFE4');S=hx('CFC9BC')
    c.rectangle(60,830,960,250); fs(c,P,9)
    c.rectangle(330,760,420,320); fs(c,P,9); poly(c,[(310,764),(540,680),(770,764)]); fs(c,P,9)
    rr(c,410,560,260,130,8); fs(c,P,9)
    for i in range(6): ln(c,[(432+i*43,580),(432+i*43,672)],9,S)
    c.move_to(420,560);c.curve_to(430,400,650,400,660,560);c.close_path(); fs(c,P,9)
    for q in(-60,0,60): c.move_to(540+q*.3,440);c.curve_to(540+q*.9,470,540+q,520,540+q*1.05,556); fs(c,None,5,S)
    rr(c,512,390,56,56,8); fs(c,P,8); el(c,540,376,14,18); fs(c,hx('9AB8A5'),7)
    for i in range(7): rr(c,352+i*58,790,28,280,4); fs(c,WHITE,6)
    for x0 in(80,770):
        for i in range(4): rr(c,x0+i*58,880,34,70,5); fs(c,hx('FFD66B'),6); rr(c,x0+i*58,980,34,70,5); fs(c,hx('FFD66B'),6)
    c.rectangle(-OX,1080,W+2*OX,400); fs(c,hx('2F7D57'),9); floor(c,1250,'4B5273','2C3150',False)
def set_quarry(c):
    grad(c,100,1100,'5C3A8C','F29A7A'); el(c,220,420,80); c.set_source_rgba(*hx('FFE7B0')); c.fill()
    for y,a,col in((760,0,'C77B52'),(880,1,'B5693F'),(1000,2,'9E5733')):
        p=[(-OX,1300),(-OX,y+40)]
        for i in range(8): x=-OX+i*200+a*50; p+=[(x+40,y+(i%2)*46),(x+190,y+(i%2)*46)]
        p+=[(W+OX,y),(W+OX,1300)]; poly(c,p); fs(c,hx(col),9)
        for i in range(12): x=rnd(i,y)*1300-120; ln(c,[(x,y+80+rnd(i,2,y)*30),(x+60,y+84+rnd(i,2,y)*30)],6,INK[:3]+(.25,))
    floor(c,1160,'D59A62','8E5A38',False)
    for i in range(16): el(c,rnd(i,7)*1300-100,1200+rnd(i,6)*640,16+14*rnd(i,5),9); c.set_source_rgba(*INK[:3],.2); c.fill()
