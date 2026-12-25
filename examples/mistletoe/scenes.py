from show import *
END_CARD[:]=['SOURCES: Kew, Guinness World Records','Strip letters are made up. The record is real.']
h,sn,la,po,st,rv=(S[k] for k in('hook','snow','lab','podium','study','reveal'))
RATE=12.0; T0=h+.35; T1=T['r1']+M['r1']['dur']; TOTAL=94e9   # letters per second really shown, and the real genome size
YEARS=TOTAL/RATE/31557600                                     # = 248 years: the script says "about 250"
NL=lambda t:int(RATE*(min(t,T1)-T0)) if t>T0 else 0
CAMS.update(hook=[(0,1,540,960),(cue('Try','h1')-.1,1.15,540,930),(T['h2']-.05,1.7,790,910)],snow=[(0,1,540,960),(cue('Biggest','j1')-.08,1.12,560,900)],lab=[(0,1,540,960)],podium=[(0,1,540,960),(cue('94','j2')-.1,1.08,540,960)],
 study=[(0,1,540,960),(T['o2']-.12,1.5,400,1010)],reveal=[(0,1.15,540,930),(T['r2']-.1,1,540,960),(T['r3']-.05,1.9,665,850),(T['r4']-.06,1.7,790,910)])
SHAKES.update(snow=[(T['j1'],20),(cue('World','j1'),20)],lab=[(cue('30','d1')+.35,16)],podium=[(cue('lungfish','j2'),16)],reveal=[(cue('250','r2'),24)])
SRC[:]=[(h,None,None),(sn+.2,'KEW','DEC 2026'),(rv,None,None)]
cards(('tara',T['h2']+.05,sn-.1),('jin',sn+.3,la-.15),('dot',la+.25,la+2.7),('omar',st+.3,T['o2']-.1),('dash',rv+.2,T['r2']-.15))
MUTE=[(T['t1']+M['t1']['dur']-.5,po-.05),(T['o2']-.1,rv),(T['r1'],T['r2']+.2),(T['r2']+M['r2']['dur'],T['r4']-.1),(T['r4']+2.2,99)]
SFX=[('boom',T['j1'],.12),('chime',cue('World','j1'),.35),('boom',cue('World','j1'),.4),('pop',cue('94','d1')+.05,.35)]+[('tick',cue('That','d1')+.1+i*.035,.5) for i in range(30)]+[('boom',cue('30','d1')+.35,.45),('sad',T['t1']+M['t1']['dur']-.25,.3),('boing',cue('lungfish','j2'),.5),('pop',cue('94','j2'),.4,-.2),('pop',cue('91!','j2'),.4,.4),('rise',cue('60','o1')-.1,.35),('pop',cue('60','o1')+.4,.4),('snap',T['o2']+M['o2']['dur']-.2,.8),('boom',T1+.02,.35),('rise',cue('about','r2')-.1,.4),('boom',cue('250','r2'),.55),('pop',T['r3'],.4)]
PAL=dict(A='5FE3BE',C='FF7DBB',G='FFC91F',T='9FD4FF')
def strip(c,t):
    if t<h+.1 or t>=S['end']: return
    k=eo(pr(t,h+.1,h+.35)); y=360; off=RATE*(min(t,T1)-T0); w=64
    with at(c,0,-320*(1-k)):
        c.rectangle(-20,y-58,1120,116); fs(c,INK,8); i0=int(off)-1
        for sg in(-1,1): # twin rails, twisting
            smooth(c,[(x,y+sg*(48+7*math.sin((x+off*w)*.012*2))) for x in range(-40,1140,40)]); fs(c,None,12,LINE)
        for i in range(i0,i0+20):
            x=(i-off)*w+60; L='ACGT'[int(rnd(i,77)*4)]; ln(c,[(x,y-44),(x,y+44)],5,hx('3A3D66')); rr(c,x-26,y-30,52,60,12); fs(c,hx(PAL[L]),5); txt(c,L,x,y,40,INK)
    if T1<t<T['r3']-.05:
        n=NL(t); plate(c,f'YOU SAW {n} LETTERS',540,478,46,LINE,k=pr(t,T1,T1+.18))
def extra(c,t): strip(c,t)
EXTRA[0]=extra; LOOKAT[0]=lambda t:(540+420*math.sin(t*1.3),360) if t<T1 else (540,420)
def mist(c,x,y,s,t,face_=None):
    with at(c,x,y,s,.05*math.sin(t*2)):
        ln(c,[(0,-150),(0,-60)],10,hx('7B4A2D')); poly(c,[(-10,-100),(-70,-132),(-62,-72)]); fs(c,RED,8); poly(c,[(10,-100),(70,-132),(62,-72)]); fs(c,RED,8); el(c,0,-100,17); fs(c,RED,8)
        for a in(-1.25,-.78,-.3,.3,.78,1.25):
            for l in(150,):
                with at(c,0,-60,1,a): c.move_to(0,0);c.curve_to(-46,50,-40,120,0,l);c.curve_to(40,120,46,50,0,0); fs(c,hx('4FB36B'),9); ln(c,[(0,24),(0,118)],5,hx('2F7D57'))
        for bx,by in((-34,-26),(30,-30),(0,-2),(-62,18),(58,14)): el(c,bx,by,18); fs(c,PAPER,7)
def flakes(c,t,n=60):
    for i in range(n): x=(rnd(i,1)*1300-100+40*math.sin(t+i))%1280-100; y=(rnd(i,2)*2000+t*(110+90*rnd(i,3)))%2000-40; el(c,x,y,4+5*rnd(i,4)); c.set_source_rgba(1,1,1,.85); c.fill()
def set_snow(c):
    grad(c,0,1200,'1E2A6B','5A5FB0')
    for x,s in((-20,1.0),(1100,1.1)):
        for j in range(4): w=(300-j*55)*s; y=1180-j*170*s; poly(c,[(x-w,y),(x+w,y),(x,y-290*s)]); fs(c,hx('2F7D57'),9)
    ln(c,[(700,1300),(730,900),(700,560)],70); ln(c,[(700,1300),(730,900),(700,560)],50,hx('7B4A2D'))
    for a in([(712,700),(560,600),(430,610)],[(718,820),(880,700),(1000,690)],[(700,580),(780,470)]): ln(c,a,38); ln(c,a,20,hx('7B4A2D'))
    c.move_to(-OX,1220);c.curve_to(200,1140,500,1260,760,1180);c.curve_to(950,1130,1100,1220,W+OX,1190);c.line_to(W+OX,H+OY);c.line_to(-OX,H+OY);c.close_path(); fs(c,hx('EAF2FF'),9)
def sc_snow(c,t):
    apply(c,'snow',t); bg(c,'snow'); w=cue('World','j1'); 
    mist(c,470,740,1.05,t); mist(c,960,800,.8,t+1); j=24*abs(math.sin(t*9))
    person(c,230,1190-j,1.0,t,'jin',look=(.7,-.5) if t<w else (0,0),mouth=min(1,mouth('jin',t)*1.15),mood='smile',brow=(0,1.1),lh=(-120,-235+20*math.sin(t*23)),rh=(120,-235),feet=((-40,150+j*.8),(40,150+j*.8)))
    if t>w:
        with at(c,745,1010,back(pr(t,w,w+.25)),.05*math.sin(t*4)):
            poly(c,[(-120,-150),(120,-150),(80,20),(26,50),(26,110),(-26,110),(-26,50),(-80,20)]); fs(c,LINE,11); [(el(c,q*128,-90,36,44),fs(c,None,14)) for q in(-1,1)]; rr(c,-80,106,160,50,10); fs(c,INK,8); txt(c,'NO.1',0,-66,62)
        sparks(c,745,930,t-w,51,26,1500,.7); stamp(c,'WORLD RECORD',560,540,72,pr(t,w,w+.13),-.05)
    flakes(c,t)
def set_lab(c):
    grad(c,0,1230,'17616B','2B9A97'); floor(c,1230,'C9CEDD','8E97B5',False)
    for i in range(8): ln(c,[(i*160-20,-OY),(i*160-20,1230)],4,INK[:3]+(.14,))
def sc_lab(c,t):
    apply(c,'lab',t); bg(c,'lab'); b=cue('94','d1'); a=cue('That','d1')+.1; tr=T['t1']-.1
    plate(c,'94 BILLION LETTERS',540,505,52,LINE,k=pr(t,b+.05,b+.25))
    nn=int(cl((t-a)/1.05)*30) if t>a else 0
    for i in range(nn): x=560+(i%5)*92; y=1180-(i//5)*92; rr(c,x-43,y-43,86,86,12); fs(c,hx('4FB36B' if (i+i//5)%2 else '6FCB85'),8)
    if t>a-.3: rr(c,390-43,1180-43,86,86,12); fs(c,hx('FF8A2B'),8); txt(c,'YOU',390,1105,42,PAPER,ol=8); txt(c,'MISTLETOE',744,1280,46,PAPER,ol=8)
    if nn>=30: plate(c,'30x',744,850,110,RED,PAPER,pr(t,a+1.05,a+1.25),-.08)
    if t<tr: person(c,185,1290,.95,t,'dot',look=(.8,-.2) if t>a-.3 else (0,0),mouth=mouth('dot',t),mood='smile',brow=(0,.6),lh=(-80,-60),rh=(118,-190) if t>a-.3 else (60,-48),held={'r':notes} if t<=a-.3 else {})
    else: popin(c,t,T['t1'],215,1310,1.08,'tara',look=(0,0),mood='smirk',lh=(-70,-30),rh=(88,-180),held={'r':lambda c:mist(c,0,-60,.42,t)})
def set_podium(c):
    grad(c,0,1240,'5C2D7A','B0508F'); floor(c,1240,'3A2A78','241A56',False)
    for i in range(9): poly(c,[(540,300),(-300+i*220,1240),(-190+i*220,1240)]); c.set_source_rgba(1,1,1,.07); c.fill()
def lungfish(c,x,y,s,t):
    with at(c,x,y,s):
        c.move_to(-190,20);c.curve_to(-180,-70,-60,-90,40,-60);c.curve_to(120,-40,190,-20,250,-60);c.curve_to(236,0,240,40,256,84);c.curve_to(190,50,120,70,40,74);c.curve_to(-70,90,-190,90,-190,20);c.close_path(); fs(c,hx('7C8BB0'),10)
        for q in((-60,68),(60,66)): ln(c,[q,(q[0]-26,q[1]+62)],10)
        for i in range(7): el(c,-40+i*34,-20+(i%2)*26,8,6); c.set_source_rgba(*INK[:3],.3); c.fill()
        for q in(-1,1): el(c,-112+q*28,-24,9,14); fs(c,INK,0)
        ln(c,[(-156,-54),(-128,-62)],7); ln(c,[(-96,-62),(-68,-54)],7); c.move_to(-140,34);c.curve_to(-126,14,-98,14,-84,34); fs(c,None,8)
        u=(t*1.1)%1; el(c,-66,-6+u*70,8,12); c.set_source_rgba(*hx('9FD4FF')); c.fill()
def sc_podium(c,t):
    apply(c,'podium',t); bg(c,'podium'); a,b,l=cue('94','j2'),cue('91!','j2'),cue('lungfish','j2')
    c.rectangle(400,900,310,340); fs(c,LINE,10); c.rectangle(710,1010,310,230); fs(c,hx('C9CEDD'),10); txt(c,'1',555,1170,110); txt(c,'2',865,1175,90)
    mist(c,555,800,1.0,t); k=back(pr(t,l-.1,l+.15))
    if k>0: lungfish(c,870,930,.62*k,t)
    if t>a: plate(c,'94 B',555,985,62,hx('4FB36B'),PAPER,pr(t,a,a+.18))
    if t>b: plate(c,'91 B',865,1080,52,hx('7C8BB0'),PAPER,pr(t,b,b+.18))
    j=22*abs(math.sin(t*9)); person(c,195,1180-j,.98,t,'jin',look=(.8,-.1),mouth=min(1,mouth('jin',t)*1.15),mood='smile',brow=(0,1.1),lh=(-110,-230),rh=(52,-196),held={'r':stick_mic},feet=((-40,150+j),(40,150+j)))
def sc_study(c,t):
    apply(c,'study',t); bg(c,'study'); m=cue('60','o1'); o=t>T['o2']-.12; PC=(1,1,1,.9); g=eo(pr(t,m-.15,m+.4))
    # board: 1 m = 4.6 px, so the 60 m strand and the 56 m tower are to scale
    ln(c,[(230,750),(905,750)],7,PC)
    with at(c,720,750,1,.07): c.rectangle(-34,-56*4.6*1.15,68,56*4.6*1.15); fs(c,None,7,PC); [ln(c,[(-34,-i*42),(34,-i*42)],5,PC) for i in range(1,7)]
    txt(c,'56 m',825,560,42,PC,'TLHand'); el(c,480,738,11); fs(c,LINE,0); txt(c,'1 cell',400,700,40,PC,'TLHand')
    if g>0: hh=60*4.6*1.15*g; tline(c,[(520+13*math.sin(i*.9),750-hh*i/24) for i in range(25)],8,True); txt(c,'60 m',610,470,44*g+1,LINE,'TLHand')
    rr(c,150,880,310,330,60); fs(c,hx('2F6B4F'),10)
    person(c,300,1130,1.0,t,'omar',look=lookball('study',t,300,1130,1) if t<m-.2 else (.7,-.5) if not o else (0,0),mouth=mouth('omar',t),mood='smile',brow=(0,.5),lh=(-78,-40),rh=(118,-170) if not o else (130,-60),held={'r':tea} if not o else {},sit=True,feet=((-46,130),(60,130)))
    rr(c,120,1040,74,190,34); fs(c,hx('3B8261'),9); rr(c,416,1040,74,190,34); fs(c,hx('3B8261'),9)
    if o:
        k=back(pr(t,T['o2']-.12,T['o2']+.12)); v=pr(t,T['o2']+M['o2']['dur']-.2,T['o2']+M['o2']['dur']+.05); jt=math.sin(t*50)*4*(1-v)
        with at(c,650+jt,1300,1.1*k):
            for i in range(6): a=-2.6+i*.42; q=lerp(70,190,eo(v)); el(c,math.cos(a)*q*1.1,-170+math.sin(a)*q,46,36); fs(c,hx(['C6327E','5FA0E8','FFC91F','46C7A4','EF6A3A','F8DCC2'][i]),8)
            with at(c,0,-172,1,-.5*eo(v)): rr(c,-140,-46,280,60,16); fs(c,hx('8B4F2E'),9)
            rr(c,-140,-170,280,170,20); fs(c,hx('A9683F'),10); rr(c,-20,-170,40,40,6); fs(c,LINE,7)
def sc_reveal(c,t):
    apply(c,'reveal',t); q=T['r2']-.1; y0=cue('about','r2'); y1=cue('250','r2')+.1; r3=T['r3']-.05; r4=T['r4']-.06; w=allwatch('reveal',t)
    w['dash'].update(look=(0,0) if t<q else w['dash']['look'],brow=(0,.6)); 
    if t>q: w['dot'].update(look=(0,0) if t<y0 else (.3,-.8),brow=(0,.6),nod=0)
    if r3<t<r4: w['jin'].update(look=(0,0),lh=(-95,-330),rh=(95,-330),held={},brow=(0,1.3))
    if t>r4: w['tara'].update(look=(0,0))
    def sc(c):
        c.set_source_rgba(*hx('10112A')); c.paint()
        if q<t<r3: 
            yr=round(lerp(0,YEARS,eio(pr(t,y0,y1)))); s=f'{round(yr,-1) if t>y1 else yr} YEARS'; txt(c,'ABOUT' if t>y1 else 'READING ALL OF IT',540,560,38,PAPER) if False else None
            txt(c,s,540,605,84,LINE if t<y1 else hx('FF7DBB'))
    studio(c,t,w,screen=sc)
def sc_hook(c,t):
    apply(c,'hook',t); w=allwatch('hook',t); tk=t>T['h2']-.05
    w['dash'].update(brow=(0,.5)); 
    if t<cue('this','h1'): w['dash'].update(look=(0,0),zap=1)
    if tk: w['tara'].update(look=(0,0))
    studio(c,t,w)
F.update(hook=sc_hook,snow=sc_snow,lab=sc_lab,podium=sc_podium,study=sc_study,reveal=sc_reveal); ready(globals())
