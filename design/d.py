import json,math
exec(open(HERE+'/g.py').read().split('# 1 AOD')[0])
D={'1':'00100 01100 00100 00100 00100 00100 01110','2':'01110 10001 00001 00110 01000 10000 11111','4':'00010 00110 01010 10010 11111 00010 00010',':':'0 0 1 0 1 0 0','6':'00110 01000 10000 11110 10001 10001 01110','8':'01110 10001 10001 01110 10001 10001 01110'}
S={'0':'111 101 101 101 111','1':'010 110 010 010 111','2':'111 001 111 100 111','4':'101 101 111 001 001','5':'111 100 111 001 111','6':'111 100 111 101 111','7':'111 001 001 010 010','8':'111 101 111 101 111','%':'101 001 010 100 101','°':'11 11 00 00 00','F':'111 100 110 100 100','R':'110 101 110 101 101','I':'111 010 010 010 111',' ':'0 0 0 0 0'}
CLOUD='000111000 001111100 011111110 111111111 111111111 011111110'
HEART='0110110 1111111 1111111 0111110 0011100 0001000'
HEART5='01010 11111 11111 01110 00100'
BOLT='00010 00110 01100 11111 00110 01100 01000'
def cells(s,f,c0=0,r0=0):
    o=[]
    for ch in s:
        rows=f[ch].split()
        o+=[(c0+j,r0+i) for i,w in enumerate(rows) for j,b in enumerate(w) if b=='1'];c0+=len(rows[0])+1
    return o
def bm(b,c0=0,r0=0): return cells('x',{'x':b},c0,r0)
def path(pts,col,d): # round-capped zero-length strokes = perfect dots
    return f'<path d="{"".join("M%g %gh.01"%(round(x,1),round(y,1)) for x,y in pts)}" stroke="{col}" stroke-width="{d}"></path>' if pts else ''
def grid(cs,x0,y0,p): return [(x0+c*p,y0+r*p) for c,r in cs]
def svg(label,*ps): return f'<svg width="456" height="456" viewBox="0 0 456 456" fill="none" stroke-linecap="round" style="position: absolute; left: 0; top: 0" role="img" aria-label="{label}">{"".join(ps)}</svg>'
F=("'JetBrains Mono', monospace",'JetBrains+Mono:wght@300;400;500;700')
W='#f4f4f4';K='#ff3b30';G='#a8a8a8';O='#333333';T=cells('11:24',D)
def ring(n,rad,a0=0): return [(228+rad*math.sin(math.radians(a0+i*360/n)),228-rad*math.cos(math.radians(a0+i*360/n))) for i in range(n)]
V=[]
def add(n,title,body,aod,bg='#000000'):
    page(n,title,*F,body,bg);page(n+'AOD',title+', always-on',*F,aod);V.append((n,title))
fld=lambda x,y,c,r_,p:[(x+(i%c)*p,y+(i//c)*p) for i in range(c*r_)]
row=lambda x,y,n,p:[(x+i*p,y) for i in range(n)]
# A ring
R6=ring(60,212);st=fld(66,228,11,5,13);bt=row(160,360,10,15)
def face8a(label,dots,cap,rows,capc=W):
    b=[svg('11:24, with a seconds ring, battery dots and '+label,path(R6[39:],O,8),path(R6[:38],W,8),path([R6[38]],K,15),path(grid(T,72,112,13),W,11),path(bt[8:],'#4a1a17',10),path(bt[:8],K,10),*dots),
     t(108,58,240,'Fri 25 Dec',25,W,500,C),t(56,306,150,cap,23,capc,500,C),t(128,374,200,'84%',25,W,700,C)]
    n=len(rows);p=33 if n==4 else 40
    for i,(v,l,c) in enumerate(rows): b+=[t(208,211+i*p,94,v,27,c,700,R),t(312,215+i*p,90,l,22,G,500)]
    return b
TE=('7°','cloudy',W);ST=('6,482','steps',W);HR=('68','bpm',K);RA=('30%','rain',W);ALL=[TE,ST,HR,RA]
mo=[(80+((i+1)%7)*17,226+((i+1)//7)*17) for i in range(31)]
hrs=fld(78,230,6,4,21)
moon=[(131+x*11,258+y*11) for x in range(-4,5) for y in range(-4,5) if math.hypot(x,y)<=4.5]
dk=[q for q in moon if q[0]>=131+44]
fc=[7,8,8,7,6,5]
B=face8a('the days of the month',[path(mo[25:],'#4a4a4a',12),path(mo[:24],W,12),path([mo[24]],K,14)],'week 52',ALL)
OPT=[('DotsRingDay','8A option: hours of the day',face8a('the hours of the day',[path(hrs[12:],'#4a4a4a',14),path(hrs[:11],W,14),path([hrs[11]],K,16)],'day 48%',ALL)),
('DotsRingHeart','8A option: big heart rate',face8a('heart rate',[path(grid(cells('68',D),71,222,12),K,10.5)],'bpm',[TE,ST,RA],G)),
('DotsRingMoon','8A option: moon phase',face8a('the moon phase',[path([q for q in moon if q not in dk],W,9.5),path(dk,'#4a4a4a',9.5)],'moon 98%',ALL)),
('DotsRingHours','8A option: next six hours',face8a('temperatures for the next six hours',[path([(76+i*22,298-k*11) for i,v in enumerate(fc) for k in range(v,8)],O,8),path([(76+i*22,298-k*11) for i,v in enumerate(fc) if i for k in range(v)],W,9),path([(76,298-k*11) for k in range(7)],K,9)],'next 6h',ALL))]
add('DotsRing','8A Ring',B,[svg('11:24',path(grid(T,72,112,13),'#c4c4c4',7)),t(108,58,240,'Fri 25 Dec',25,'#8a8a8a',400,C),t(128,214,200,'84%',25,'#8a8a8a',400,C)])
# B modules
r20=[(352+44*math.sin(math.radians(i*18)),284-44*math.cos(math.radians(i*18))) for i in range(20)]
sb=row(142,377,10,11);X='#1e1e20'
add('DotsModules','8B Modules',[r(44,96,368,118,X,59),r(50,230,108,108,X,54),r(174,230,108,108,'#d6281f',54),r(298,230,108,108,X,54),r(104,350,248,54,X,27),
 svg('11:24, weather, heart rate, battery and steps',path(grid(T,72,116,13),W,11),path(grid(bm(CLOUD),76,246,7),W,6),path(grid(bm(HEART),207,246,7),W,6),path(r20[17:],'#4b4b4e',7),path(r20[:17],W,7),path(sb[6:],'#4b4b4e',8),path(sb[:6],W,8)),
 t(108,50,240,'Fri 25 Dec',25,W,500,C),t(54,290,108,'7°',30,W,700,C),t(174,290,108,'68',30,W,700,C),t(298,266,108,'84',30,W,700,C),t(252,360,92,'6,482',27,W,700)],
 [svg('11:24',path(grid(T,72,116,13),'#c4c4c4',7),path(sb[6:],'#2c2c2e',5),path(sb[:6],'#8a8a8a',5)),t(108,50,240,'Fri 25 Dec',25,'#8a8a8a',400,C)])
# C matrix
g=lambda c:grid(c,8,8,10)
allc=[(c,q) for c in range(45) for q in range(45) if math.hypot(c*10-220,q*10-220)<221]
dt=cells('FRI 25',S,11,4);wh=cells('11:24',D,10,13)
gr=dt+cells('7°',S,6,24)+bm(CLOUD,14,23)+cells('6482',S,8,32)+cells('84%',S,26,32)
rd=bm(HEART5,26,24)+cells('68',S,32,24);pr=[(11+i,39) for i in range(23)];wh+=pr[:15];md=pr[15:]
u=set(wh+gr+rd+md);off=[c for c in allc if c not in u]
add('DotsMatrix','8C Matrix',[svg('Friday 25, 11:24, 7 degrees cloudy, 68 bpm, 6482 steps, 84 percent battery',path(g(off),'#222222',6.5),path(g(md),'#555555',8.5),path(g(gr),'#b4b4b4',8.5),path(g(wh),'#ffffff',9),path(g(rd),K,8.5))],
 [svg('Friday 25, 11:24',path(g(dt),'#6e6e6e',5),path(g(cells('11:24',D,10,13)),'#c4c4c4',6.5))])
# D giant
hh=grid(cells('11',D),82,76,21);mm=grid(cells('24',D),82,76+8*21,21);gb=row(160,412,10,15)
B=[svg('11 24',path(hh,W,18),path(mm,K,18),path(gb[8:],O,9),path(gb[:8],W,9)),t(128,34,200,'Fri 25',23,W,500,C)]
for i,(v,l) in enumerate((('7°','cloudy'),('30%','rain'),('68','bpm'),('6,482','steps'),('84%','batt'))): B+=[t(324,78+i*60,100,v,28,W,700),t(324,109+i*60,100,l,21,G,500)]
add('DotsGiant','8D Giant',B,[svg('11 24',path(hh,'#c4c4c4',10),path(mm,'#b5453d',10)),t(128,34,200,'Fri 25',23,'#8a8a8a',400,C)])
# E paper
I=W;q=G;P1=[7,8,8,7,6,5,4,4,3,3];on=[];of=[];nw=[]
for i,v in enumerate(P1):
    for k in range(8): (of if k>=v else nw if i==0 else on).append((75+i*34,314-k*12))
B=[svg('11:24, with the temperature for the next ten hours in dots',path(grid(T,72,86,13),I,11.5),path(of,O,8),path(on,I,10),path(nw,K,10)),
 t(108,38,240,'Fri 25 Dec',25,I,500,C),t(78,178,300,'7° cloudy',25,I,700,C)]
for i in range(0,10,3): B.append(t(50+i*34,324,50,str(12+i),21,q,500,C))
for x,v,l,c in((94,'6,482','steps',I),(188,'68','bpm',K),(272,'84%','batt',I)): B+=[t(x,352,90,v,27,c,700,C),t(x,383,90,l,21,q,500,C)]
add('DotsPaper','8E Hourly',B,[svg('11:24',path(grid(T,72,86,13),'#c4c4c4',7),path([(x,y) for x,y in [(75+i*34,314-(v-1)*12) for i,v in enumerate(P1)]],'#7a7a7a',6)),t(108,38,240,'Fri 25 Dec',25,'#8a8a8a',400,C),t(78,178,300,'7° cloudy',25,'#8a8a8a',400,C)])
j=json.load(open(P+'canvas.json'));j['pages']=[{"id":"all","name":"All styles"},{"id":"dots","name":"Dots variations"}]
j['launch']={"view":"canvas","page":"dots"}
for i,(n,ti) in enumerate(V):
    for f,y,s in((n,0,''),(n+'AOD',536,', always-on')):
        f+='.dc.html';j['boards'][f]=dict(x=i*536,y=y,w=456,h=456,radius=228,title=ti+s,page='dots')
        if f not in j['order']: j['order'].append(f)
for i,(n,ti,b) in enumerate(OPT):
    page(n,ti,*F,b);f=n+'.dc.html'
    j['boards'][f]=dict(x=i*536,y=1192,w=456,h=456,radius=228,title=ti,page='dots')
    if f not in j['order']: j['order'].append(f)
json.dump(j,open(P+'canvas.json','w'))
