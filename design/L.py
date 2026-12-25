import sys;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from s import *
S[':']='0 1 0 1 0';BT=row(160,378,10,15)
DIM='#8A8A8A';AT='#C4C4C4'
def label(x,y,w,s_,z=22,c=G,wt=500,a='left'): return (x,y,w,s_,z,c,wt,a)
def shift(ps,dx): # move path strings horizontally
    import re
    return [re.sub(r'M([\d.\-]+) ',lambda m:'M%g '%round(float(m[1])+dx,1),q) for q in ps]
PN=['Month','Day','Moon','Hours','Forecast','Rain','Steps','Complication']
def ringp(p,a,aod):
    q,cap=panel('Pulse' if p=='Complication' else p,a,aod);return [f'<g transform="translate(0 4)">{z}</g>' for z in shift(q,-5)],cap
def modules_bg(): return f'<rect x="44" y="96" width="368" height="118" rx="59" fill="#1E1E20"></rect>'
def L(k,acc='Red',aod=False,p='Month'):
    a=AC[acc];A,AD=a;date=lambda y,s_='Fri 25 Dec',z=25:(98,y,260,s_,z,DIM if aod else W,400 if aod else 500,C)
    if k=='Ring':
        q,cap=ringp(p,a,aod)
        if aod: return [path(grid(T,72,105,13),AT,7)]+q,[date(51)]
        s=[path(R6[39:],O,8),path(R6[:38],W,8),path([R6[38]],A,15),path(grid(T,72,105,13),W,11),path(BT[8:],AD,10),path(BT[:8],A,10)]+q
        x=[date(51),(51,310,150,cap,24,G if p=='Complication' else W,500,C),(128,392,200,'84%',25,W,700,C)]
        if p=='Forecast': x[1:2]=[(76+i*25-13,310,26,q,24,A if i==0 else G,500,C) for i,q in enumerate('FSSMT')]
        for i,(v,l) in enumerate([('7°','cloudy'),('30%','rain'),('6,482','steps'),('68','bpm')]): x+=[(208,210+i*35,94,v,27,A if l=='bpm' else W,700,R),(312,214+i*35,90,l,22,G,500,'left')]
        return s,x
    if k=='Modules':
        if aod: return [path(grid(T,72,116,13),AT,7)],[date(50)]
        rg=[(355+42*math.sin(math.radians(i*18)),280-42*math.cos(math.radians(i*18))) for i in range(20)]
        pb=row(142,377,10,12)
        circ=lambda x,r_,f:f'<circle cx="{x}" cy="280" r="{r_}" fill="{f}"></circle>'
        on='#FFFFFF' if acc in('Red',) else '#000000'
        hf='#D6281F' if acc=='Red' else A
        s=[modules_bg(),circ(126,58,hf),circ(247,50,'#1E1E20'),circ(355,50,'#1E1E20'),'<rect x="104" y="350" width="248" height="54" rx="27" fill="#1E1E20"></rect>',
           path(grid(T,72,116,13),W,11),path(grid(bm(HEART),105,240,7),on,6),path(rg[13:],'#4B4B4E',7),path(rg[:13],W,7),path(pb[8:],'#4B4B4E',9),path(pb[:8],W,9)]
        x=[date(50,'Fri 25 Dec 7°'),(68,287,116,'68',32,on,700,C),(197,252,100,'15:54',26,W,700,C),(197,282,100,'sunset',20,'#B4B4B8',500,C),(305,265,100,'6,482',22,W,700,C),(266,360,70,'84%',27,W,700,'left')]
        return s,x
    if k=='Matrix':
        g=lambda c:grid(c,8,8,10);dt=cells('FRI 25',S,11,4);tm=cells('11:24',D,10,13)
        if aod: return [path(g(dt),'#6E6E6E',5),path(g(tm),AT,6.5)],[]
        hr=cells('68',S,9,24);bar=[(11+i,40) for i in range(23)];bl=cells('84%',S,17,34)
        def half(t_,cx): 
            c=cells(t_,S);w=max(q[0] for q in c);return [(cx-w*2.5+q[0]*5,253+q[1]*5) for q in c]
        lit=set(dt+tm+hr+bar+bl)
        def ok(c,q):
            X,Y=8+c*10,8+q*10
            if (c,q) in lit or math.hypot(c*10-220,q*10-220)>=221: return False
            return not(292<Y<324 and any(abs(X-m)<48 for m in(126,247,355))) and not(244<Y<282 and any(abs(X-m)<50 for m in(247,355)))
        off=[(c,q) for c in range(45) for q in range(45) if ok(c,q)]
        s=[path(g(off),'#222222',6.5),path(g(bar[19:]),'#555555',8.5),path(g(dt+bl),'#B4B4B4',8.5),path(g(tm+bar[:19]),'#FFFFFF',9),path(g(hr),A,8.5),path(half('15:54',247)+half('6482',355),'#F4F4F4',4.6)]
        return s,[(76,296,100,'bpm',20,G,500,C),(197,296,100,'sunset',20,G,500,C),(305,296,100,'steps',20,G,500,C)]
    if k=='Giant':
        hh=grid(cells('11',D),82,76,21);mm=grid(cells('24',D),82,244,21);gb=row(160,412,10,15)
        if aod: return [path(hh,AT,10),path(mm,{'Red':'#B5453D'}.get(acc,A),10)],[date(34,'Fri 25',23)]
        x=[date(34,'Fri 25',23)]
        for y,v,l in((92,'7°','cloudy'),(166,'68','bpm'),(240,'6,482','steps'),(314,'30%','rain')): x+=[(324,y,100,v,27,W,700,'left'),(324,y+31,100,l,21,G,500,'left')]
        return [path(hh,W,18),path(mm,A,18),path(gb[8:],O,9),path(gb[:8],W,9)],x
    P1=[7,8,8,7,6,5,4,4,3,3]
    if aod: return [path(grid(T,72,82,13),AT,7),path([(75+i*34,276-(v-1)*11) for i,v in enumerate(P1)],'#7A7A7A',6)],[date(34)]
    on=[];of=[];nw=[]
    for i,v in enumerate(P1):
        for q in range(8): (of if q>=v else nw if i==0 else on).append((75+i*34,276-q*11))
    s=[path(grid(T,72,82,13),W,11.5),path(of,O,8),path(on,W,9),path(nw,A,9),path(bt[8:],AD,10),path(bt[:8],A,10)]
    x=[date(34,'Fri 25 Dec 7°'),(128,392,200,'84%',25,W,700,C),(56,313,148,'6,482<tspan fill="#A8A8A8" font-weight="500" font-size="21"> steps</tspan>',23,W,700,R),(232,313,172,'68<tspan fill="#A8A8A8" font-weight="500" font-size="21"> bpm</tspan>',23,A,700,'left')]
    for i in range(0,10,3): x.append((50+i*34,284,50,str(11+i),20,G,500,C))
    return s,x
LS=['Ring','Modules','Matrix','Giant','Hourly']
def mini(k,size,acc='Red',aod=False,p='Month',extra=''):
    s,x=L(k,acc,aod,p)
    return f'<svg width="{size}" height="{size}" viewBox="0 0 456 456" fill="none" stroke-linecap="round" role="img" aria-label="{k} layout{", always-on" if aod else ""}" style="flex: none; {MONO}"><circle cx="228" cy="228" r="228" fill="#000000"></circle>'+''.join(s)+'<g stroke="none">'+''.join(tsvg(*q) for q in x)+'</g>'+extra+'</svg>'
def html(q):
    q=list(q);q[3]=q[3].replace('<tspan fill="#A8A8A8" font-weight="500" font-size="21">','<span style="color: #A8A8A8; font-weight: 500; font-size: 21px; white-space: pre">').replace('</tspan>','</span>');return t(*q[:7],q[7])
def write():
    for k in LS:
        for ao in(False,True):
            s,x=L(k,aod=ao);page('L'+k+('AOD' if ao else ''),k+(', always-on' if ao else ''),*F,[svg(k+' layout, 11:24',*s)]+[html(q) for q in x])
    for p in PN[1:]:
        s,x=L('Ring',p=p);page('Guide'+('Pulse' if p=='Complication' else p),'Ring, '+p,*F,[svg('Ring layout with '+p,*s)]+[html(q) for q in x])
if __name__=='__main__':
    write()
    import cairosvg,io,numpy as np
    from PIL import Image
    yy,xx=np.mgrid[:456,:456];c=(xx-227.5)**2+(yy-227.5)**2<=228**2
    for ao in(True,False):
        for k in LS:
            m=mini(k,456,aod=ao).replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" ')
            im=np.asarray(Image.open(io.BytesIO(cairosvg.svg2png(m.encode(),background_color='black'))).convert('RGB')).astype(float);print(ao,k,round(im[c].mean()/2.55,1))
