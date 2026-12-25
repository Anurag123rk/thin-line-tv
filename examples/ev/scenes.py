from show import *
END_CARD[:]=['SOURCE: Ember, 10 Dec 2026','New car registrations, China. Cartoon anchors.']
h,ro,sd,fi,mo,rv=(S[k] for k in('hook','road','stand','finish','month','reveal'))
RC,GC='E8503F','2FBF71'; WIN=cue('takes','j1')
CAMS.update(hook=[(0,1,540,960),(cue('Red','h1'),1.18,540,930),(T['h2']-.04,1.85,665,850)],road=[(0,1,540,960)],stand=[(0,1,540,960),(cue('52%','d1')-.1,1.05,560,900)],
 finish=[(0,1,540,960),(WIN,1.12,560,900),(cue('First','j1')-.1,1,540,960)],month=[(0,1,540,960),(cue('more','d2')-.1,1.07,540,850)],
 reveal=[(0,1.2,540,930),(T['r2']-.12,2.0,415,870),(T['r3']-.08,1.7,790,910)])
SHAKES.update(hook=[(T['h2'],18)],stand=[(cue('40%','d1')+.05,20)],finish=[(WIN,28),(cue('41','j1')+.1,14)],month=[(cue('more','d2'),16)])
SRC[:]=[(h,None,None),(sd,'EMBER','10 DEC'),(rv,None,None)]
cards(('dash',h+.4,T['h2']-.1),('jin',T['h2']+.02,ro-.1),('omar',ro+.3,ro+3.2),('dot',sd+.25,sd+3.1),('tara',T['t1']+.05,fi-.1))
MUTE=[(T['t1']+M['t1']['dur']-.6,fi-.05),(T['r1'],T['r3']-.1),(T['r3']+1.5,99)]
SFX=[('pop',cue('Red','h1'),.4,-.4),('pop',cue('green','h1'),.4,.4),('motor',h+.2,.12),('pop',cue('Red','o1'),.4,-.3),('pop',cue('Green','o1'),.4,.3),('zap',cue('battery','o1'),.3),('horn',cue('China','o1')+.3,.12,.4),('boom',cue('52%','d1'),.45),('whoosh',cue('Now','d1'),.4),('boom',cue('40%','d1')+.05,.5),('whoosh',T['t1']-.15,.3),('motor',fi,.3),('motor',WIN-.5,.35),('boom',WIN,.6),('chime',WIN+.05,.35),('pop',cue('41','j1'),.4),('pop',cue('40!','j1'),.4),('boom',cue('more','d2'),.45),('horn',T['r2']-.1,.25),('sad',T['r2']+M['r2']['dur']-.3,.25)]
# ---- the race: one strip, top of frame, running through the whole episode
def prog(t):
    """red leads all the way, green only passes on the word 'takes'"""
    u=pr(t,h+.3,WIN); r=lerp(.0,.80,u)+.035*math.sin(t*1.7)*(1-u); g=lerp(-.06,.72,u**1.18)+.04*math.sin(t*1.3+2)*(1-u); k=eio(pr(t,WIN-.55,WIN+.05))
    return lerp(r,.90,k),lerp(g,.985,k)
def carpos(t): r,g=prog(t); return (150+780*(r if r>g else g),370)
LOOKAT[0]=lambda t:carpos(t) if h+.2<t<fi or t>fi+3.9 else None
def strip(c,t):
    if t<h+.15 or fi-.05<t<mo or t>=S['end']: return
    y=350; k=eo(pr(t,h+.15,h+.4))
    with at(c,0,-300*(1-k)):
        rr(c,36,y-62,1008,158,26); fs(c,hx('4B5273'),9); off=(t*620)%120 if t<WIN else 0
        c.save(); rr(c,40,y-58,1000,150,22); c.clip()
        for i in range(-1,10): c.rectangle(i*120-off+40,y+14,66,8); c.set_source_rgba(1,1,1,.7); c.fill()
        for i in range(2):
            for j in range(10): c.rectangle(958+i*18,y-60+j*18,18,18); c.set_source_rgba(*(WHITE if (i+j)%2 else INK)); c.fill()
        r,g=prog(t) if t<WIN+1 else (.90,.985); b=lambda s:3*math.sin(t*31+s) if t<WIN else 0
        minicar(c,110+800*max(r,0),y-22+b(0),.33,RC,t if t<WIN else 0); minicar(c,110+800*max(g,-.2),y+54+b(2),.33,GC,t if t<WIN else 0,True); c.restore()
        rr(c,36,y-62,1008,158,26); fs(c,None,9)
def extra(c,t): strip(c,t)
EXTRA[0]=extra
def sky(c,y=1000,seed=0):
    grad(c,0,y,'7FD0EE','E9F7E1')
    for x,yy,s in((180,560,1),(820,640,1.2),(520,500,.8)):
        for dx,dy,r in((-60,10,44),(0,-14,60),(62,8,46)): el(c,x+dx*s,yy+dy*s,r*s,r*.8*s); c.set_source_rgba(1,1,1,.9); c.fill()
    for i in range(16): hh=130+rnd(i,3+seed)*250; c.rectangle(-150+i*88,y-hh,82,hh+20); fs(c,hx('8FB9D6' if i%2 else 'A6CBE2'),6)
def set_road(c): sky(c); c.rectangle(-OX,1000,W+2*OX,1100); fs(c,hx('6BBF7A'),9); c.rectangle(-OX,1060,W+2*OX,330); fs(c,hx('4B5273'),9)
def sc_road(c,t):
    apply(c,'road',t); bg(c,'road'); off=(t*700)%240
    for i in range(-1,7): c.rectangle(i*240-off,1216,130,14); c.set_source_rgba(1,1,1,.85); c.fill()
    bus(c,lerp(-420,1500,pr(t,cue('road','o1')-.4,sd+.3)),1010,.62,t,True)
    a,b,ba=cue('Red','o1')-.1,cue('Green','o1')-.1,cue('battery','o1'); y=math.sin(t*30)*3; ch=cue('China','o1')
    minicar(c,lerp(-300,310,eo(pr(t,a,a+.35))),1120+y,1.05,RC,t); minicar(c,lerp(-300,770,eo(pr(t,b,b+.35))),1295-y,1.05,GC,t,True)
    if t>a+.25 and t<ch: plate(c,'FUEL',310,900,60,hx(RC),PAPER,pr(t,a+.25,a+.45),-.04)
    if t>ba and t<ch: plate(c,'BATTERY',770,900,60,hx(GC),PAPER,pr(t,ba,ba+.2),.04)
    if t>ch-.05:
        with at(c,540,690,back(pr(t,ch-.05,ch+.2))): rr(c,-330,-160,660,320,24); fs(c,PAPER,10); flag_cn(c,-105,-130,210,140,8); txt(c,"WORLD'S BIGGEST",0,54,50); txt(c,'CAR MARKET',0,114,50,RED)
def set_stand(c):
    grad(c,0,1240,'2B2D63','4A4C9A'); floor(c,1240,'17616B','104A53',False)
    for i in range(7): ln(c,[(470,1240-i*100),(1000,1240-i*100)],4,(1,1,1,.16))
def sc_stand(c,t):
    apply(c,'stand',t); bg(c,'stand'); a=cue('red','d1'); p=cue('52%','d1'); n=cue('40%','d1'); tr=T['t1']-.1; k=eo(pr(t,a-.1,p+.1)); q=eio(pr(t,n-.25,n+.05)); v=lerp(52*k,40,q); hh=v*10
    if q>0: c.set_dash([18,14]); c.rectangle(560,1240-52*10,280,52*10); fs(c,None,7,(1,1,1,.6)); c.set_dash([])
    if k>0:
        c.rectangle(560,1240-hh,280,hh); fs(c,hx(RC),10); minicar(c,700,1240-hh-70,.72,RC,0); txt(c,f'{v:.0f}%',700,1240-hh/2,104,PAPER,ol=13); plate(c,'BURNS FUEL',700,1200,34)
    if t<n-.2: plate(c,'DEC 2024',700,505,50,LINE,k=pr(t,sd+.3,sd+.5))
    else: plate(c,'NOW',700,505,50,hx('5FE3BE'),k=pr(t,n-.2,n))
    if t<tr: person(c,240,1290,1.0,t,'dot',look=(.9,-.2) if t>a else (0,0),mouth=mouth('dot',t),mood='smile',brow=(0,.6),lh=(-88,-60),rh=(128,-190) if t>a else (60,-48),held={'r':notes} if t<=a else {})
    else: popin(c,t,T['t1'],250,1310,1.12,'tara',look=(0,0),mood='smirk',lh=(-70,-30),rh=(72,-120),held={'r':phone_})
def set_finish(c):
    sky(c,960,5); 
    for r in range(4):
        c.rectangle(-OX,820+r*52,W+2*OX,60); fs(c,hx('C9CEDD' if r%2 else 'AEB5CC'),7)
        for i in range(17): el(c,-120+i*84+(r%2)*40,812+r*52,24); fs(c,hx(['F8DCC2','A9714A','D2A06F','F4D0A0'][int(rnd(r,i)*4)]),6)
    c.rectangle(-OX,1030,W+2*OX,900); fs(c,hx('4B5273'),9); ln(c,[(-OX,1200),(W+OX,1200)],10,(1,1,1,.8))
def sc_finish(c,t):
    apply(c,'finish',t); bg(c,'finish')
    for i in range(2):
        for j in range(11): c.rectangle(760+i*42,1034+j*42,42,42); fs(c,WHITE if (i+j)%2 else INK,0)
    for x in(752,848): ln(c,[(x,1040),(x,590)],18,hx('8E97B5'))
    rr(c,600,540,400,96,12); fs(c,INK,8); txt(c,'FINISH',800,588,64,LINE)
    y=math.sin(t*40)*3*(t<WIN+.4); u=pr(t,fi-.1,WIN); k=eio(pr(t,WIN-.5,WIN+.12))
    rx=lerp(lerp(-160,560,u),620,k); gx=lerp(lerp(-330,420,u),710,k)
    minicar(c,rx,1105+y,1.02,RC,t if t<WIN+.4 else 0); minicar(c,gx,1300-y,1.02,GC,t if t<WIN+.4 else 0,True)
    sparks(c,800,1250,t-WIN,41,34,1700,.8); sparks(c,300,900,t-WIN-.1,42,24,1500,.8)
    j=24*abs(math.sin(t*9)); person(c,235,820-j,.92,t,'jin',look=(.8,.6) if t<WIN+.3 else (0,0),mouth=min(1,mouth('jin',t)*1.2),mood='smile',brow=(0,1.2),lh=(-120,-250+20*math.sin(t*23)),rh=(52,-196),held={'r':stick_mic},legs=False); rr(c,110,800,250,120,14); fs(c,RED,9); txt(c,'LIVE',235,860,60,PAPER)
    a,b=cue('41','j1'),cue('40!','j1')
    if t>a: plate(c,'41%',gx-20,1420,76,hx(GC),PAPER,pr(t,a,a+.15)) if False else plate(c,'41%',560,410,104,hx(GC),PAPER,pr(t,a,a+.15),-.05)
    if t>b: plate(c,'40%',850,425,76,hx(RC),PAPER,pr(t,b,b+.15),.05)
def set_month(c):
    grad(c,0,1240,'2B2D63','4A4C9A'); floor(c,1240,'4B5273','2C3150',False)
def sc_month(c,t):
    apply(c,'month',t); bg(c,'month'); m=cue('more','d2'); k=eo(pr(t,mo+.4,m+.2)); f=cue('fully','d2')
    for i in range(30):
        x=130+(i%6)*164; y=1170-(i//6)*92; g=i<round(16*k); minicar(c,x,y,.4,GC if g else '8A8FA8',0,g)
    c.set_dash([20,14]); ln(c,[(40,810+92-46-92+0),(1040,810+92-46-92+0)],9,LINE) if False else None; c.set_dash([])
    plate(c,'NOVEMBER 2026',540,520,54,LINE,k=pr(t,mo+.15,mo+.35)); n=round(899000*k); plate(c,f'{n:,} ELECTRIC',540,640,60,hx(GC),PAPER,pr(t,mo+.4,mo+.6))
    if t>m: stamp(c,'MORE THAN HALF',540,935,78,pr(t,m,m+.13),-.06)
def sc_reveal(c,t):
    apply(c,'reveal',t); r1,r2,r3=T['r1'],T['r2']-.12,T['r3']-.08; q=cue('Who','r1')
    w=dict(dash=dict(look=(0,0) if t<q+.6 else (.7,0),brow=(0,.6)),jin=dict(look=(-.6,0) if t<r3 else (0,0),brow=(0,1),rh=(95,-330) if q+.5<t<q+1.0 else (80,-150),held={} if q+.5<t<q+1.0 else {'r':cans}),dot=dict(look=(.7,-.2)),omar=dict(look=(0,0),mood='smile',brow=(0,.5) if t>r2 else (0,0),rh=(96,-395) if t>r2 else (66,-150),held={'r':(lambda c:(rr(c,-46,-62,92,64,8),fs(c,LINE,8),txt(c,'BUS',0,-30,34)))} if t>r2 else {'r':tea}),tara=dict(look=(0,0) if t>r3 else (-.8,0)))
    studio(c,t,w,screen=scrlogo if t<r2 else None)
F.update(hook=lambda c,t:(apply(c,'hook',t),(lambda w,j:(w['dash'].update(brow=(0,.5),**({} if t>cue('Red','h1') else dict(look=(0,0)))),w['jin'].update(brow=(-.2,1.3),**(dict(look=(math.sin(t*9),-.6),lh=(-95,-330),rh=(95,-330),held={}) if j else {})),studio(c,t,w)))(allwatch('hook',t),t>T['h2']-.05)),road=sc_road,stand=sc_stand,finish=sc_finish,month=sc_month,reveal=sc_reveal); ready(globals())
