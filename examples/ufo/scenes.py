from show import *
END_CARD[:]=['SOURCES: EarthSky, SOHO (NASA/ESA)','Facts as of 19 Dec 2026. Cartoon anchors.']
h,su,ne,sa,st,rv=(S[k] for k in('hook','sun','net','sat','study','reveal'))
CAMS.update(hook=[(0,1,540,960),(cue('Do','h1'),1.2,540,900),(T['h2']-.04,1.9,665,850)],sun=[(0,1,540,960),(cue('It','s1'),1.12,520,900)],net=[(0,1,540,960),(cue('and','n1'),1.35,540,1060)],
 sat=[(0,1,540,960),(cue('floating','d1'),1.05,500,920),(T['d2']-.1,1,540,960)],study=[(0,1,540,960),(T['o2']-.1,1.6,330,1020)],
 reveal=[(0,1.25,540,930),(T['r2']-.1,1,540,960)])
SHAKES.update(hook=[(T['h2'],24)],sun=[(cue('turned','s1'),18)],net=[(cue('aliens','n1'),22)],sat=[(cue('almost','d1')+.1,20),(T['d2']+.1,14)],reveal=[(T['r3']+.05,26)])
SRC[:]=[(h,None,None),(su+.2,'EARTHSKY','19 DEC'),(T['d2'],'SOHO TEAM',''),(st,None,None)]
cards(('jin',T['h2']+.05,su+2.2),('tara',ne+.2,sa-.15),('dot',sa+.25,sa+3.0),('omar',st+.3,T['o2']-.1))
MUTE=[(cue('and','n1')-.1,cue('aliens','n1')+.5),(T['o2']-.1,rv),(T['r1'],T['r3']+.3),(T['r4']+1.3,99)]
SFX=[('boom',T['h2'],.45),('whoosh',cue('It','s1')-.1,.3),('zap',cue('turned','s1'),.4),('whoosh',cue('and','s1',0),.3),('boom',cue('aliens','n1'),.5),('pop',cue('Fact','d1')+.1,.3),('boom',cue('almost','d1')+.1,.5),('pop',cue('floating','d1'),.4),('boom',T['d2']+.1,.4),('pop',cue('mountain','o1'),.35),('sad',T['o2']+M['o2']['dur']-.35,.3),('whoosh',T['r2']-.15,.4),('tick',T['r2']+M['r2']['dur']+.12,.8),('tick',T['r2']+M['r2']['dur']+.28,.8),('snap',T['r3']+.05,1.),('chime',T['r3']+.1,.3)]
# ---- the dot. Screen coordinates, fixed size: it never zooms with the scene, because it is on YOUR side of the glass.
A=[(h-.1,1140,330),(h+.45,760,430),(h+1.2,420,520),(T['h2']-.1,640,470),(su-.1,900,420),(su+.3,1010,980),(cue('It','s1'),900,930),(cue('turned','s1')-.1,560,690),(cue('turned','s1')+.15,520,640),(cue('turned','s1')+.45,560,560),(cue('left','s1')+.25,990,400),
 (ne+.3,850,520),(cue('and','n1'),250,560),(cue('aliens','n1'),240,700),(sa+.2,700,560),(cue('almost','d1'),620,900),(cue('A','d1'),430,905),(cue('camera','d1'),455,870),(T['d2'],470,880),(st-.1,700,700),(st+.4,860,640),(cue('mountain','o1'),640,560),(T['o2']+.1,640,470),(T['o2']+1.4,860,520),(rv-.1,700,500),(T['r1']+.4,560,470),(cue('It','r1'),420,560),(T['r2']-.05,640,660),(T['r2']+.5,650,690),(99,650,690)]
GONE=T['r3']+.05
def dotpos(t):
    if t<A[0][0] or t>=GONE: return None
    i=max(j for j in range(len(A)-1) if A[j][0]<=t); u=pr(t,A[i][0],A[i+1][0]); g=lambda j:A[max(0,min(len(A)-1,j))]
    a,b,d,e=g(i-1),g(i),g(i+1),g(i+2); f=lambda k:.5*(2*b[k]+(d[k]-a[k])*u+(2*a[k]-5*b[k]+4*d[k]-e[k])*u*u+(3*b[k]-a[k]-3*d[k]+e[k])*u**3)
    return f(1)+6*math.sin(t*3.1),f(2)+6*math.cos(t*2.7)
LOOKAT[0]=dotpos
def extra(c,t):
    p=dotpos(t)
    if p:
        for q,a in((74,.14),(52,.22)): el(c,*p,q); c.set_source_rgba(1,1,1,a); c.fill()
        for sg in(-1,1): poly(c,[(p[0],p[1]-7),(p[0]+sg*88,p[1]),(p[0],p[1]+7)]); fs(c,WHITE,4)
        el(c,*p,27); fs(c,WHITE,7)
        if h+.9<t<T['h2']-.1:
            k=back(pr(t,h+.9,h+1.15)); r=lerp(260,76,k)+8*math.sin(t*12)
            for i in range(4): c.new_sub_path(); c.arc(*p,r,t*2+i*math.pi/2,t*2+i*math.pi/2+1); fs(c,None,19); c.new_sub_path(); c.arc(*p,r,t*2+i*math.pi/2,t*2+i*math.pi/2+1); fs(c,None,9,LINE)
    e=T['r2']+M['r2']['dur']
    if e<t<T['r4']-.05: # Tara's finger, on the glass
        u=eo(pr(t,e,e+.15)); v=ei(pr(t,T['r3']+.35,T['r4']-.08)); q=dotpos(min(t,GONE-.01)); wob=46*math.sin((t-e)*22)*pr(t,e+.12,e+.2)*(1-pr(t,GONE,GONE+.2))
        x,y=lerp(1300,q[0]+40,u)+wob+v*700,lerp(1500,q[1]+34,u)+v*500; fl=pr(t,GONE,GONE+.1)*(1-pr(t,GONE+.1,GONE+.3)); x-=70*fl; y-=50*fl
        ln(c,[(x+30,y+30),(x+330,y+520),(x+520,y+1100)],100); ln(c,[(x+330,y+520),(x+520,y+1100)],70,hx('C6327E')); 
        el(c,x+75,y+88,92); fs(c,hx('D2A06F'),16); ln(c,[(x+45,y+45),(x-14,y-18)],78); ln(c,[(x+50,y+50),(x-14,y-18)],50,hx('D2A06F')); el(c,x-20,y-25,15,19); fs(c,hx('FF7DBB'),5)
    if t>GONE: sparks(c,650,690,t-GONE,5,26,1500,.6)
extra_=extra; EXTRA[0]=extra
def craft(c,x,y,s,t,rot=0):
    with at(c,x,y,s,rot):
        for sg in(-1,1):
            ln(c,[(0,0),(sg*150,0)],16); rr(c,sg*240-110,-52,220,104,8); fs(c,hx('2F5FD0'),9); [ln(c,[(sg*240-110+i*55,-52),(sg*240-110+i*55,52)],5) for i in(1,2,3)]
        rr(c,-84,-92,168,184,16); fs(c,hx('E7B54A'),10); rr(c,-40,-150,80,64,10); fs(c,hx('C9CEDD'),9); el(c,0,-150,40,15); fs(c,hx('1B2D3F'),8); el(c,0,14,34); fs(c,PAPER,8); el(c,0,14,14); fs(c,INK,0)
def sun(c,x,y,r,t):
    for i in range(16): a=i*math.pi/8+t*.2; q=r*(1.32+.08*math.sin(t*5+i)); poly(c,[(x+math.cos(a-.12)*r,y+math.sin(a-.12)*r),(x+math.cos(a)*q,y+math.sin(a)*q),(x+math.cos(a+.12)*r,y+math.sin(a+.12)*r)]); fs(c,hx('FF8A2B'),8)
    el(c,x,y,r); fs(c,LINE,11); el(c,x-r*.3,y-r*.35,r*.24,r*.14); c.set_source_rgba(1,1,1,.55); c.fill()
def set_deep(c):
    grad(c,0,1920,'1B2060','41358C')
    for i in range(170): el(c,rnd(i,1)*1400-160,rnd(i,2)*2100-100,2+3*rnd(i,3)); c.set_source_rgba(1,1,1,.75); c.fill()
def sc_hook(c,t):
    apply(c,'hook',t); w=allwatch('hook',t); j=t>T['h2']-.05
    w['dash'].update(brow=(0,.5)); 
    if t<cue('Do','h1')-.1: w['dash'].update(rh=(105,-160),zap=1)
    w['jin'].update(brow=(-.3,1.4),lh=(-95,-330) if j else (-90,-60),rh=(95,-330) if j else (80,-150),held={} if j else {'r':cans})
    if j: w['jin'].update(look=(0,0))
    studio(c,t,w,screen=scrlogo if not j else None)
def sc_sun(c,t):
    apply(c,'sun',t); bg(c,'deep'); sun(c,250,560,170,t); j=22*abs(math.sin(t*9))
    craft(c,560,1300,1.25,t,.06*math.sin(t*2)); person(c,560,1010-j,1.0,t,'jin',look=lookball('sun',t,560,1010,1),mouth=mouth('jin',t),mood='smile',brow=(0,1.2),lh=(-135,-230+20*math.sin(t*23)),rh=(135,-240),feet=((-40,130+j*.9),(40,130+j*.9)))
    k=cue('turned','s1'); stamp(c,'U-TURN?!',745,420,66,pr(t,k,k+.13),-.09)
def alien(c,x,y,s,t):
    with at(c,x,y,s,.12*math.sin(t*5+x)):
        c.move_to(0,95);c.curve_to(-70,60,-105,0,-90,-50);c.curve_to(-70,-115,70,-115,90,-50);c.curve_to(105,0,70,60,0,95);c.close_path(); fs(c,hx('8BE04E'),10)
        for q in(-1,1):
            with at(c,q*40,-14,1,q*.5): el(c,0,0,22,36); fs(c,INK,0); el(c,-6,-14,6); fs(c,WHITE,0)
        ln(c,[(-14,58),(14,58)],7)
NW=['ALIENS!!','IT TURNED','I KNEW IT','THEY SAW US','NOT A ROCK','WAKE UP','A SHIP!','HELLO??','OMG','my uncle knows']
def set_net(c): c.set_source_rgba(*hx('33256F')); c.paint(); noise(c,NW,-140,-100,1220,1500,200,4); floor(c,1340,'17616B','104A53',False)
def sc_net(c,t):
    apply(c,'net',t); bg(c,'net'); a=cue('aliens','n1'); q=t>cue('and','n1')-.1
    person(c,540,1190,1.15,t,'tara',look=lookball('net',t,540,1190,1.15) if not q else (0,0),mouth=mouth('tara',t),mood='flat',lh=(-72,-40),rh=(72,-120),held={'r':phone_})
    if t>a:
        for i,(x,y,s) in enumerate(((190,760,1.2),(890,720,1.35),(240,1090,.95),(860,1090,1.05),(540,560,1.0))): alien(c,x,y,s*back(pr(t,a+i*.05,a+.2+i*.05)),t)
def sc_sat(c,t):
    apply(c,'sat',t); bg(c,'deep'); al=cue('almost','d1'); fl=cue('floating','d1'); d2=T['d2']
    c.move_to(300,985);c.line_to(1400,360);c.line_to(1400,1020);c.close_path(); c.set_source_rgba(*LINE[:3],.16); c.fill()
    sun(c,930,740,48,t); txt(c,'SUN, FAR',930,640,38,PAPER,ol=7)
    if t>cue('A','d1')-.05: plate(c,'JUNK, CLOSE',560,1050,42,LINE,k=pr(t,cue('A','d1')-.05,cue('A','d1')+.15))
    with at(c,215,1010,.92,1.45): 
        rr(c,-84,-92,168,184,16); fs(c,hx('E7B54A'),10); rr(c,-46,-160,92,72,10); fs(c,hx('C9CEDD'),9); el(c,0,-160,46,16); fs(c,hx('1B2D3F'),8)
        for sg in(-1,1): ln(c,[(sg*84,0),(sg*130,0)],16); rr(c,sg*200-70,-52,140,104,8); fs(c,hx('2F5FD0'),9)
    person(c,850,1390,.9,t,'dot',look=(-.8,-.6) if t>al else (0,0),mouth=mouth('dot',t),mood='smile',brow=(0,.6),lh=(-135,-190) if t>al else (-88,-60),rh=(60,-196),held={'r':stick_mic},legs=False)
    if t<d2-.1: stamp(c,'ALMOST CERTAINLY JUNK',540,450,56,pr(t,al,al+.13),-.05)
    else: plate(c,'2022',540,440,96,PAPER,RED,pr(t,cue('in','d2')-.1,cue('in','d2')+.1),-.05); plate(c,'SAME THING',540,585,52,LINE,k=pr(t,d2+.05,d2+.25),rot=.02)
def sc_study(c,t):
    apply(c,'study',t); bg(c,'study'); m=cue('mountain','o1'); o=t>T['o2']-.1; k=eo(pr(t,st+.15,st+.7)); PC=(1,1,1,.9)
    if k>0:
        c.set_line_width(8); c.set_source_rgba(*PC); poly(c,[(410,720),(560,720-210*k),(640,720-110*k),(730,720-250*k),(880,720)],False); c.stroke(); poly(c,[(690,720-190*k),(730,720-250*k),(765,720-190*k)],False); c.stroke()
    if t>cue('glasses','o1')-.2:
        g=back(pr(t,cue('glasses','o1')-.2,cue('glasses','o1')))
        with at(c,640,560,g):
            for q in(-1,1): el(c,q*150,0,125,105); fs(c,None,10,LINE)
            ln(c,[(-25,0),(25,0)],10,LINE)
    rr(c,150,880,310,330,60); fs(c,hx('2F6B4F'),10)
    person(c,300,1130,1.0,t,'omar',look=lookball('study',t,300,1130,1),mouth=mouth('omar',t),mood='smile' if not o else 'sad',brow=(0,.5) if not o else (-.7,.3),lh=(-78,-40) if not o else (-120,-250+30*math.sin(t*14)),rh=(118,-170) if not o else (120,-250+30*math.cos(t*14)),held={'r':tea} if not o else {},sit=True,feet=((-46,130),(60,130)))
    rr(c,120,1040,74,190,34); fs(c,hx('3B8261'),9); rr(c,416,1040,74,190,34); fs(c,hx('3B8261'),9)
def sc_reveal(c,t):
    r2=T['r2']-.1; r4=T['r4']-.1
    if t<r2:
        apply(c,'reveal',t); w=allwatch('reveal',t); w['dash'].update(brow=(0,.6))
        if t<cue('It','r1')-.1: w['dash'].update(look=(0,0))
        studio(c,t,w); return
    s=SHK('reveal',t); c.translate(math.sin(t*61)*s,math.cos(t*47)*s)
    studio(c,t,dict(jin=dict(brow=(-.4,1.4),look=(.8,0)),dash=dict(look=(.8,0)),dot=dict(look=(.9,0)),omar=dict(look=(.8,0)),tara=dict(look=(0,0))),screen=scrlogo) if False else (bg(c,'studio'),sofa(c),[person(c,x,y,.84,t,w_,look=(.5,-.2),mood='flat' if w_!='jin' else 'smile',brow=(0,1) if w_=='jin' else (0,.3),sit=w_ in SEAT,feet=((-46,160),(46,160)),legs=w_ in SEAT) for w_,x,y in(('omar',300,1000),('jin',160,1000),('dot',290,1085),('dash',470,1085))],sofa(c,True))
    c.set_source_rgba(*INK[:3],.28); c.paint(); u=back(pr(t,r2,r2+.25),1.1); e=T['r2']+M['r2']['dur']; wipe=e<t<r4
    person(c,560,lerp(2900,1930,u),2.75,t,'tara',look=(.25,-.3) if t<e else (.2,-.45) if wipe else (0,0),mouth=mouth('tara',t),mood='flat' if t<T['r3'] else 'smirk',legs=False,lh=(-90,-20),rh=(90,-20))
F.update(hook=sc_hook,sun=sc_sun,net=sc_net,sat=sc_sat,study=sc_study,reveal=sc_reveal); ready(globals())
