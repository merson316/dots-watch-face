import os;HERE=os.path.dirname(os.path.abspath(__file__))
import json,math
src=open(HERE+'/d.py').read()
exec(src.split('# A ring')[0])
D.update({'0':'01110 10001 10001 10001 10001 10001 01110','3':'01110 10001 00001 00110 00001 10001 01110','5':'11111 10000 11110 00001 00001 10001 01110','6':'00110 01000 10000 11110 10001 10001 01110','7':'11111 00001 00010 00100 00100 00100 00100','8':'01110 10001 10001 01110 10001 10001 01110','9':'01110 10001 10001 01111 00001 00010 01100'})
W='#F4F4F4';G='#A8A8A8';M='#4A4A4A';O='#333333'
AC={'Red':('#FF3B30','#4A1A17'),'Amber':('#FFB020','#4A3508'),'Green':('#4BE38A','#123F26'),'Blue':('#5AB0FF','#16324D'),'White':('#F4F4F4','#4A4A4A')}
R6=ring(60,217);bt=row(160,360,10,15)
def month(first,days,today,x0=86,y0=222,p=15):
    pt=[(x0+((i+first)%7)*p,y0+((i+first)//7)*p) for i in range(days)]
    return pt[:today-1],pt[today-1:today],pt[today:]
def moon(pos,cx=131,cy=256,p=11,R=4.5):
    lit=[];dk=[];f=pos/28*2*math.pi
    for y in range(-4,5):
        for x in range(-4,5):
            if math.hypot(x,y)>R: continue
            w=math.sqrt(R*R-y*y);c=math.cos(f)*w
            on=(x>=c) if pos<14 else (x<=-c-.15)
            if pos in(0,28): on=False
            if pos==14: on=True
            (lit if on else dk).append((cx+x*p,cy+y*p))
    return lit,dk
HRS=[7,8,8,7,6,5]
def hours(v,x0=75.5,y0=298):
    lo,hi=min(v),max(v);now=[];on=[];of=[]
    for i,t_ in enumerate(v):
        n=2+round((t_-lo)*6/max(1,hi-lo))
        for k in range(8): (of if k>=n else now if i==0 else on).append((x0+i*23,y0-k*11))
    return now,on,of
def panel(k,a,aod=False):
    A,AD=a;d=.62 if aod else 1;w='#8A8A8A' if aod else W;m='#2C2C2C' if aod else M
    if k=='Month':
        p,n,f=month(1,31,25,85,217,16);return [path(f,m,12*d),path(p,w,12*d),path(n,A,14*d)],'week 52'
    if k=='Day':
        h=fld(78,226,6,4,22);return [path(h[12:],m,14*d),path(h[:11],w,14*d),path(h[11:12],A,16*d)],'day 48%'
    if k=='Pulse': return ([] if aod else [path(grid(cells('68',D),71,219,12),A,10.5)]),'bpm'
    if k=='Moon':
        l,q=moon(16,133);return [path(l,w,9.5*d),path(q,m,9.5*d)],'waning'
    if k in('Forecast','Rain'):
        o=[]
        for i,(l,h,c) in enumerate([(2,5,'#A8A8A8'),(1,4,'#4DA3FF'),(0,3,'#4DA3FF'),(3,6,'#FFD23F'),(4,7,'#FFD23F')] if k=='Forecast' else [(0,1,A),(0,2,W),(0,5,W),(0,6,W),(0,4,W),(0,0,W)]):
            pt=[((77+i*28 if k=='Forecast' else 75.5+i*23),298-j*11) for j in range(8)];o+=[path(pt[:l]+pt[h+1:],O,8*d),path(pt[l:h+1],w if aod else c,9*d)]
        return o,'2–8°' if k=='Forecast' else 'rain 30%'
    if k=='Steps':
        h=fld(77,226,8,5,16);return [path(h[26:],m,12*d),path(h[:25],w,12*d),path(h[25:26],A,14*d)],'goal 65%'
    if k=='Hours':
        n,o,f=hours(HRS);return [path(f,'#1E1E1E' if aod else O,8*d),path(o,w,9*d),path(n,A,9*d)],'next 6h'
ROWS=[('7°','cloudy'),('6,482','steps'),('68','bpm'),('30%','rain')]
def face(k,acc='Red',aod=False,over=None):
    a=AC[acc];A,AD=a;p,cap=panel(k,a,aod)
    if aod:
        return [path(grid(T,72,112,13),'#C4C4C4',7)]+p,[(108,58,240,'Fri 25 Dec',25,'#8A8A8A',400,C)]
    s=[path(R6[39:],O,8),path(R6[:38],W,8),path([R6[38]],A,15),path(grid(T,72,112,13),W,11),path(bt[8:],AD,10),path(bt[:8],A,10)]+p
    x=[(108,58,240,'Fri 25 Dec',25,W,500,C),(56,306,150,cap,24,G if k=='Pulse' else W,500,C),(128,374,200,'84%',25,W,700,C)]
    rows=list(ROWS)
    if k=='Pulse': rows[2]=('15:54','sunset')
    for i,q in (over or {}).items(): rows[i]=q
    for i,(v,l) in enumerate(rows): x+=[(208,211+i*33,94,v,27,A if l=='bpm' else W,700,R),(312,215+i*33,90,l,22,G,500,'left')]
    return s,x
MONO="font-family: 'JetBrains Mono', monospace"
def tsvg(x,y,w,s,z,c,wt,a):
    ax={'left':x,'center':x+w/2,'right':x+w}[a];an={'left':'start','center':'middle','right':'end'}[a]
    return f'<text x="{ax:g}" y="{y+z*.96:g}" fill="{c}" font-size="{z}" font-weight="{wt}" text-anchor="{an}">{s}</text>'
def mini(k,size,acc='Red',aod=False,extra='',vb='0 0 456 456',h=None,bg=True,over=None):
    s,x=face(k,acc,aod,over)
    return f'<svg width="{size}" height="{h or size}" viewBox="{vb}" fill="none" stroke-linecap="round" role="img" aria-label="{k} layout{", always-on" if aod else ""}" style="flex: none; {MONO}">'+('<circle cx="228" cy="228" r="228" fill="#000000"></circle>' if bg else '')+''.join(s)+'<g stroke="none">'+''.join(tsvg(*q) for q in x)+'</g>'+extra+'</svg>'
KS=['Month','Day','Pulse','Moon','Hours']
if __name__=='__main__':
    for k in KS:
        for ao in(False,True):
            s,x=face(k,aod=ao);n='Guide'+k+('AOD' if ao else '')
            page(n,k+(', always-on' if ao else ''),*F,[svg(k+' layout, 11:24',*s)]+[t(*q[:7],q[7]) for q in x])
