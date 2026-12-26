"""Generates the Dots watch face project: Ring, Modules, Matrix, Giant and Hourly."""
import sys,os,math,io,shutil,re
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
from L import D as DG,path,moon,PN
import cairosvg
ROOT=os.path.dirname(HERE);RES=ROOT+'/watchface/src/main/res'
for d in('drawable-nodpi','font','raw','values','xml'): os.makedirs(f'{RES}/{d}',exist_ok=True)
MADE=set() # images written in this run; older ones are deleted at the end
def png(name,w,h,inner,scale=1):
    MADE.add(name)
    cairosvg.svg2png(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" fill="none" stroke-linecap="round">{inner}</svg>'.encode(),write_to=f'{RES}/drawable-nodpi/{name}.png',scale=scale)
# ---------- glyphs
G={k:DG[k].split() for k in '0123456789'}
rows=dict(A='01110 10001 10001 11111 10001 10001 10001',B='11110 10001 10001 11110 10001 10001 11110',C='01110 10001 10000 10000 10000 10001 01110',D='11110 10001 10001 10001 10001 10001 11110',E='11111 10000 10000 11110 10000 10000 11111',F='11111 10000 10000 11110 10000 10000 10000',G='01110 10001 10000 10111 10001 10001 01110',H='10001 10001 10001 11111 10001 10001 10001',I='111 010 010 010 010 010 111',J='00111 00010 00010 00010 00010 10010 01100',K='10001 10010 10100 11000 10100 10010 10001',L='10000 10000 10000 10000 10000 10000 11111',M='10001 11011 10101 10101 10001 10001 10001',N='10001 11001 10101 10011 10001 10001 10001',O='01110 10001 10001 10001 10001 10001 01110',P='11110 10001 10001 11110 10000 10000 10000',Q='01110 10001 10001 10001 10101 10010 01101',R='11110 10001 10001 11110 10100 10010 10001',S='01111 10000 10000 01110 00001 00001 11110',T='11111 00100 00100 00100 00100 00100 00100',U='10001 10001 10001 10001 10001 10001 01110',V='10001 10001 10001 10001 10001 01010 00100',W='10001 10001 10001 10101 10101 11011 10001',X='10001 10001 01010 00100 01010 10001 10001',Y='10001 10001 01010 00100 00100 00100 00100',Z='11111 00001 00010 00100 01000 10000 11111')
G.update({k:v.split() for k,v in rows.items()})
G.update({'-':'000 000 000 111 000 000 000'.split(),'.':'0 0 0 0 0 0 1'.split(),',':'00 00 00 00 01 01 10'.split(),':':'0 0 1 0 1 0 0'.split(),'%':'11001 11001 00010 00100 01000 10011 10011'.split(),'°':'11 11 00 00 00 00 00'.split(),'/':'00001 00001 00010 00100 01000 10000 10000'.split(),'+':'00000 00100 00100 11111 00100 00100 00000'.split()})
G[' ']=['00']*7
RN={' ':'space','-':'dash','.':'dot',',':'comma',':':'colon','%':'pct','°':'deg','/':'slash','+':'plus'}
def glyph(prefix,ch,p,h,d,col):
    g=G[ch];w=(len(g[0])+1)*p;y0=(h-6*p)/2
    n=f'{prefix}_{RN.get(ch,ch.lower())}'
    png(n,w,h,path([(p+c*p,y0+r*p) for r,l in enumerate(g) for c,b in enumerate(l) if b=='1'],col,d));return n,w
fonts=[]
def bfont(name,chars,p,h,d,col):
    s=f'    <BitmapFont name="{name}">\n'
    for ch in chars:
        n,w=glyph(name,ch,p,h,d,col);s+=f'      <Character name="{ch}" resource="{n}" width="{w}" height="{h}"/>\n'
        if ch.isalpha(): pass
    fonts.append(s+'    </BitmapFont>\n')
bfont('time','0123456789:',13,92,11,'#F4F4F4')
bfont('time_dim','0123456789:',13,92,7,'#C4C4C4')
bfont('big',''.join(G),12,84,10.5,'#FFFFFF')
# 3 x 5 letters for Matrix, on its grid of 10 px, and at half size
G5={k:v.split() for k,v in {'0':'111 101 101 101 111','1':'010 110 010 010 111','2':'111 001 111 100 111','3':'111 001 111 001 111','4':'101 101 111 001 001','5':'111 100 111 001 111','6':'111 100 111 101 111','7':'111 001 001 010 010','8':'111 101 111 101 111','9':'111 101 111 001 111',
 ' ':'00 00 00 00 00',':':'0 1 0 1 0','.':'0 0 0 0 1',',':'00 00 00 01 10','-':'000 000 111 000 000','%':'101 001 010 100 101','°':'11 11 00 00 00','/':'001 001 010 100 100','+':'000 010 111 010 000',
 'A':'010 101 111 101 101','B':'110 101 110 101 110','C':'011 100 100 100 011','D':'110 101 101 101 110','E':'111 100 110 100 111','F':'111 100 110 100 100','G':'011 100 101 101 011','H':'101 101 111 101 101','I':'111 010 010 010 111','J':'001 001 001 101 010','K':'101 101 110 101 101','L':'100 100 100 100 111','M':'101 111 111 101 101','N':'110 101 101 101 101','O':'010 101 101 101 010','P':'110 101 110 100 100','Q':'010 101 101 110 011','R':'110 101 110 101 101','S':'011 100 010 001 110','T':'111 010 010 010 010','U':'101 101 101 101 111','V':'101 101 101 101 010','W':'101 101 111 111 101','X':'101 101 010 101 101','Y':'101 101 010 010 010','Z':'111 001 010 100 111'}.items()}
def bfont5(name,chars,p,d,col):
    s=f'    <BitmapFont name="{name}">\n';h=6*p
    for ch in chars:
        g=G5[ch];w=(len(g[0])+1)*p;n=f'{name}_{RN.get(ch,ch.lower())}'
        png(n,w,h,path([(p+c*p,p+q*p) for q,l in enumerate(g) for c,b in enumerate(l) if b=='1'],col,d))
        s+=f'      <Character name="{ch}" resource="{n}" width="{w}" height="{h}"/>\n'
    fonts.append(s+'    </BitmapFont>\n')
DAYCH='0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ' # all letters: the day may come in the watch's language
bfont5('mid',''.join(G5),10,8.5,'#F4F4F4');bfont5('mid_dim',DAYCH,10,5,'#8A8A8A');bfont5('half',''.join(G5),5,4.6,'#F4F4F4')
bfont('mtime','0123456789:',10,80,9,'#FFFFFF');bfont('mtime_dim','0123456789:',10,80,6.5,'#C4C4C4')
bfont('giant','0123456789',21,148,18,'#F4F4F4');bfont('giant_dim','0123456789',21,148,10,'#C4C4C4')
# Ring redraws every second, and dashed lines are costly to draw. So awake, the panel uses images: a column of 1 to 8 dots (pitch 11, lowest
# dot 6 from the bottom), and rows of dots (pitch 16 or 22). White, coloured with a tint. Always-on draws once a minute and keeps the dashes.
def nfont(name,n,w,h,at,d):
    f=f'    <BitmapFont name="{name}">\n'
    for i in range(1,n+1): png(f'{name}_{i}',w(i),h,path([at(j) for j in range(i)],'#FFFFFF',d));f+=f'      <Character name="{i}" resource="{name}_{i}" width="{w(i)}" height="{h}"/>\n'
    fonts.append(f+'    </BitmapFont>\n')
nfont('bar',8,lambda i:12,90,lambda j:(6,84-11*j),9)
nfont('row16',8,lambda i:16*i,16,lambda j:(8+16*j,8),12);nfont('row22',6,lambda i:22*i,22,lambda j:(11+22*j,11),15)
png('track',12,90,path([(6,84-11*j) for j in range(8)],'#333333',8))
# Matrix's unlit dots, left out where text or half-size dots go
def mhole(x,y): return (200<y<236 and abs(x-228)<95) or (292<y<324 and any(abs(x-m)<54 for m in(128,247,355))) or (244<y<292 and any(abs(x-m)<54 for m in(247,355)))
png('matrix_bg',456,456,path([(8+c*10,8+q*10) for c in range(45) for q in range(45) if math.hypot(c*10-220,q*10-220)<221 and not mhole(8+c*10,8+q*10)],'#222222',6.5))
for nm,on,of,d in(('moon','#F4F4F4','#4A4A4A',9.5),('moon_dim','#8A8A8A','#2C2C2C',5.9)):
    s=f'    <BitmapFont name="{nm}">\n'
    for i in range(29):
        l,k=moon(i,50,50);png(f'{nm}_{i}',100,100,path(l,on,d)+path(k,of,d))
        s+=f'      <{"Character" if i<10 else "Word"} name="{i}" resource="{nm}_{i}" width="100" height="100"/>\n'
    fonts.append(s+'    </BitmapFont>\n')
# ---------- xml helpers
def esc(e): return e.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;').replace('"','&quot;')
A0='[CONFIGURATION.accent.0]';A1='[CONFIGURATION.accent.1]';A2='[CONFIGURATION.accent.2]';A3='[CONFIGURATION.accent.3]'
WH,GY='#F4F4F4','#A8A8A8'
HIDE='<Variant mode="AMBIENT" target="alpha" value="0"/>'
SHOW='<Variant mode="AMBIENT" target="alpha" value="255"/>'
_n=[0]
def grp(name,x,y,w,h,body,attr='',pre=''): return f'<Group name="{name}" x="{x}" y="{y}" width="{w}" height="{h}"{attr}>{pre}{body}</Group>'
def full(name,body,attr='',pre=''): return grp(name,0,0,456,456,body,attr,pre)
def tmpl(fmt,*ps): return f'<Template>{fmt}'+''.join(f'<Parameter expression="{esc(p)}"/>' for p in ps)+'</Template>'
def text(x,y,w,h,size,font,col,align,body,auto=False,low=False,minsize=20,pre=''):
    if low: body=f'<Lower>{body}</Lower>'
    return f'<PartText x="{x}" y="{y}" width="{w}" height="{h}">{pre}<Text align="{align}" maxLines="1" ellipsis="TRUE"{" isAutoSize="+chr(34)+"TRUE"+chr(34) if auto else ""}><Font family="{font}" size="{size}" minSize="{minsize}" color="{col}">{body}</Font></Text></PartText>'
B_,M_='jetbrains_mono_bold','jetbrains_mono_medium'
def btext(x,y,w,h,size,fam,body,tint='',up=False,pre='',al='CENTER',alpha=255):
    if up: body=f'<Upper>{body}</Upper>'
    return f'<PartText x="{x}" y="{y}" width="{w}" height="{h}"{f" tintColor={chr(34)}{tint}{chr(34)}" if tint else ""}{f" alpha={chr(34)}{alpha}{chr(34)}" if alpha<255 else ""}>{pre}<Text align="{al}" maxLines="1"><BitmapFont family="{fam}" size="{size}">{body}</BitmapFont></Text></PartText>'
def cond(cases,default=''):
    # Nested, never a flat list: when an earlier case stops being true, Wear OS shows the default, not a later case that is still true.
    if len(cases)>1: return cond(cases[:1],cond(cases[1:],default))
    _n[0]+=1;k=f'c{_n[0]}_'
    ex=''.join(f'<Expression name="{k}{i}"><![CDATA[{e}]]></Expression>' for i,(e,_) in enumerate(cases))
    return f'<Condition><Expressions>{ex}</Expressions>'+''.join(f'<Compare expression="{k}{i}">{b}</Compare>' for i,(_,b) in enumerate(cases))+(f'<Default>{default}</Default>' if default else '')+'</Condition>'
def lst(id_,opts): return f'<ListConfiguration id="{id_}">'+''.join(f'<ListOption id="{o}">{b}</ListOption>' for o,b in opts)+'</ListConfiguration>'
def tr(t_,e): return f'<Transform target="{t_}" value="{esc(e)}"/>'
def draw(shapes,x=0,y=0,w=456,h=456,attr='',pre=''): return f'<PartDraw x="{x}" y="{y}" width="{w}" height="{h}"{attr}>{pre}{shapes}</PartDraw>'
def dot(cx,cy,d,col,tx=''): return f'<Ellipse x="{cx-d/2:g}" y="{cy-d/2:g}" width="{d}" height="{d}"><Fill color="{col}"/>{tx}</Ellipse>'
def dline(x1,y1,x2,y2,p,d,col,tx=''): return f'<Line startX="{x1:g}" startY="{y1:g}" endX="{x2:g}" endY="{y2:g}"><Stroke color="{col}" thickness="{d}" cap="ROUND" dashIntervals="0.1 {p-0.1:g}"/>{tx}</Line>'
def darc(cx,cy,r,n,end,d,col,tx=''):
    p=2*math.pi*r/n
    return f'<Arc centerX="{cx}" centerY="{cy}" width="{2*r}" height="{2*r}" startAngle="0" endAngle="{end:g}"><Stroke color="{col}" thickness="{d}" cap="ROUND" dashIntervals="0.1 {p-0.1:.4f}"/>{tx}</Arc>'
def oval(cx,cy,r,col): return f'<Ellipse x="{cx-r}" y="{cy-r}" width="{2*r}" height="{2*r}"><Fill color="{col}"/></Ellipse>'
def clock(y):
    # Four digits and the colon are 338 wide. A Pixel Watch once drew the edge of a stale sixth character after the time (cause unknown,
    # not seen on the emulator). The box is only 3 wider on each side, so that a sixth one falls outside it.
    def one(f,extra,alpha):
        def c(fmt,hf): return f'<DigitalClock x="56" y="{y}" width="344" height="92" alpha="{alpha}">{extra}<TimeText x="0" y="0" width="344" height="92" format="{fmt}" hourFormat="{hf}" align="CENTER"><BitmapFont family="{f}" size="92"/></TimeText></DigitalClock>'
        return cond([('[IS_24_HOUR_MODE]',c('hh:mm','24'))],c('h:mm','12'))
    return one('time',HIDE,255)+one('time_dim',SHOW,0)
DATE=tmpl('%s %s %s','[DAY_OF_WEEK_S]','[DAY]','[MONTH_S]')
def date(y): return text(88,y,280,36,25,M_,WH,'CENTER',DATE,pre='<Variant mode="AMBIENT" target="alpha" value="144"/>')
# ---------- dot fields: cells first..last lit before / after "now"
def field(x0,y0,cols,nrows,p,d,past,fut,now,cp,cf,cn,dn,k):
    """past/fut = (first,last) cell expressions; now = cell expression"""
    o=''
    for r in range(nrows):
        a,b=cols*r,cols*r+cols-1
        for (f,l),c in((past,cp),(fut,cf)):
            if not c: continue
            s=f'clamp({f},{a},{b})';e=f'clamp({l},{a},{b})'
            show=tr('alpha',f'({l}) >= ({f}) && ({f}) <= {b} && ({l}) >= {a} ? 255 : 0')
            if k==1: o+=btext(x0-p//2,y0+r*p-p//2,cols*p,p,p,f'row{p}',tmpl('%s',f'round({e} - {s} + 1)'),c,pre=tr('x',f'{x0-p//2} + ({s} - {a}) * {p}')+show,al='START')
            else: o+=draw(dline(x0,y0+r*p,x0+1,y0+r*p,p,d,c,tr('startX',f'{x0} + ({s} - {a}) * {p}')+tr('endX',f'{x0}.2 + ({e} - {a}) * {p}')),pre=show)
    return o+draw(dot(x0,y0,dn,cn,tr('x',f'{x0-dn/2:g} + (({now}) % {cols}) * {p}')+tr('y',f'{y0-dn/2:g} + floor(({now}) / {cols}) * {p}')))
def both(name,mk):
    """interactive + always-on versions"""
    return full(name+'_on',mk(WH,'#4A4A4A',1),pre=HIDE)+full(name+'_dim',mk('#8A8A8A','#2C2C2C',.62),' alpha="0"',SHOW)
# Ring's panel is centred on x = 128 and the rows end at 389, so that together they line up with the edges of the time.
def cap(body,x=53,w=150,col=WH,low=True): return text(x,302,w,34,24,M_,col,'CENTER',body,auto=True,low=low,pre=HIDE)
F1='(([DAY_OF_WEEK] + 5) % 7 - ([DAY] - 1) + 35) % 7'
# Week number as on European calendars (ISO 8601): the number of the week's Thursday. [WEEK_IN_YEAR] counts from 1 January instead.
THU='([DAY_OF_YEAR] - ([DAY_OF_WEEK] + 5) % 7 + 3)'
WEEK=f'round(floor((({THU} < 1 ? {THU} + (([YEAR] - 1) % 4 == 0 ? 366 : 365) : ({THU} > ([YEAR] % 4 == 0 ? 366 : 365) ? 1 : {THU})) - 1) / 7) + 1)'
month=both('month',lambda a,b,k:field(80,217,7,6,16,12*k,(f'({F1})',f'({F1}) + [DAY] - 2'),(f'({F1}) + [DAY]',f'({F1}) + [DAYS_IN_MONTH] - 1'),f'({F1}) + [DAY] - 1',a,b,A0,14*k,k))+cap(tmpl('week %s',WEEK))
day=both('day',lambda a,b,k:field(73,226,6,4,22,15*k,('0','[HOUR_0_23] - 1'),('[HOUR_0_23] + 1','23'),'[HOUR_0_23]',a,b,A0,17*k,k))+cap(tmpl('day %s%%','round(floor(([HOUR_0_23] * 60 + [MINUTE]) / 14.4))'))
# The position is a decimal from 0 to 28, such as 15.917. The font has one image per whole number.
def moonp(f,pre,al): return f'<PartText x="78" y="206" width="100" height="100" alpha="{al}">{pre}<Text align="CENTER" maxLines="1"><BitmapFont family="{f}" size="100">{tmpl("%s","round([MOON_PHASE_POSITION])")}</BitmapFont></Text></PartText>'
def pick(src,names):
    e=f'"{names[-1]}"'
    for i in range(len(names)-2,-1,-1): e=f'{src} == {i} ? "{names[i]}" : ({e})'
    return e
moon_=moonp('moon',HIDE,255)+moonp('moon_dim',SHOW,0)+cap(tmpl('%s',pick('[MOON_PHASE_TYPE]',['new moon','crescent','quarter','waxing','full moon','waning','quarter','crescent'])))
def track(x,k): return f'<PartImage x="{x-6}" y="214" width="12" height="90"><Image resource="track"/></PartImage>' if k==1 else draw(dline(x,298,x,298-77.2,11,8*k,'#1E1E1E'))
def vbar(x,lo,hi,c,k): # dots lo to hi of a column, counted from 0
    if k==1: return btext(x-6,214,12,90,90,'bar',tmpl('%s',f'round({hi} - {lo} + 1)'),c,pre='' if lo=='0' else tr('y',f'214 - 11 * {lo}'))
    return draw(dline(x,298,x,297.8,11,9*k,c,('' if lo=='0' else tr('startY',f'298 - 11 * {lo}'))+tr('endY',f'297.8 - 11 * {hi}')))
T=['[WEATHER.TEMPERATURE]']+[f'[WEATHER.HOURS.{i}.TEMPERATURE]' for i in range(1,6)]
def mm(a,b,s): return f'(({a}) {s} ({b}) ? ({a}) : ({b}))'
def ext(s): return mm(mm(mm(T[0],T[1],s),mm(T[2],T[3],s),s),mm(T[4],T[5],s),s)
HI,LO=ext('>'),ext('<')
def hcols(a,b,k,lit=True):
    o=''.join(track(70+i*23,k) for i in range(6))
    if lit: o+=''.join(vbar(70+i*23,'0',f'(1 + round(({t} - {LO}) * 6 / ({HI} - {LO} + 0.001)))',A0 if i==0 else a,k) for i,t in enumerate(T))
    return o
OKH=' && '.join(['[WEATHER.IS_AVAILABLE]']+[f'[WEATHER.HOURS.{i}.IS_AVAILABLE]' for i in range(1,6)])
# coldest to warmest of the six columns
RL,RH=f'round({LO})',f'round({HI})'
def span(lo,hi): return cond([(f'{lo} == {hi}',cap(tmpl('%s°',lo)))],cond([(f'{lo} < 0',cap(tmpl('%s to %s°',lo,hi)))],cap(tmpl('%s–%s°',lo,hi))))
HCAP=span(RL,RH)
hrs=cond([(OKH,full('hours_ok',both('hours',lambda a,b,k:hcols(a,b,k))+HCAP))],full('hours_none',both('hours_empty',lambda a,b,k:hcols(a,b,k,False))+cap('no data',col=GY)))
NODATA=lambda name,mk:full(name,both(name+'_e',mk)+cap('no data',col=GY))
# ---------- days ahead: the watch may supply fewer than five, so each day has its own check and is left out when missing
DAYOK=lambda i:'[WEATHER.IS_AVAILABLE]' if i==0 else f'[WEATHER.DAYS.{i}.IS_AVAILABLE]'
# Forecast: lowest to highest temperature, coloured by the weather. Today is the first column.
SUN,RAIN,CLOUD,SNOW,STORM,NIGHT='#FFD23F','#4DA3FF','#A8A8A8','#F4F4F4','#B48CFF','#BBD0FF' # NIGHT: clear, after dark
SKY=[(SUN,(1,8)),(RAIN,(4,6,12)),(SNOW,(5,7,10,11)),(STORM,(9,))] # condition numbers; all others are CLOUD
DLO=['[WEATHER.DAY_TEMPERATURE_LOW]']+[f'[WEATHER.DAYS.{i}.TEMPERATURE_LOW]' for i in range(1,5)]
DHI=['[WEATHER.DAY_TEMPERATURE_HIGH]']+[f'[WEATHER.DAYS.{i}.TEMPERATURE_HIGH]' for i in range(1,5)]
DCO=['[WEATHER.CONDITION]']+[f'[WEATHER.DAYS.{i}.CONDITION_DAY]' for i in range(1,5)]
FLO,FHI=DLO[0],DHI[0]
for i in range(1,5): # clamp works as min and max
    FLO=f'clamp({FLO}, 0 - 200, ({DAYOK(i)} ? {DLO[i]} : {DLO[0]}))';FHI=f'clamp({FHI}, ({DAYOK(i)} ? {DHI[i]} : {DHI[0]}), 200)'
def sky(v,bar,dim=lambda c:c,day=None): # one bar in the colour of the weather; day: the source that says whether it is light
    body=bar(dim(CLOUD))
    for c,ids in SKY: body=cond([(' || '.join(f'{v} == {n}' for n in ids),cond([(f'!{day}',bar(dim(NIGHT)))],bar(dim(c))) if c==SUN and day else bar(dim(c)))],body)
    return body
def fcols(a,b,k):
    o=''
    for i in range(5):
        x=72+i*28;row_=lambda t:f'round(({t} - {FLO}) * 7 / ({FHI} - {FLO} + 0.001))'
        bar=lambda c:vbar(x,row_(DLO[i]),row_(DHI[i]),c,k)
        body=bar(CLOUD)
        dim=lambda c:c if k==1 else '#'+''.join(f'{int(int(c[j:j+2],16)*.6):02X}' for j in(1,3,5))
        body=sky(DCO[i],bar,dim)
        o+=cond([(DAYOK(i),track(x,k)+body)])
    return o
# A letter for each day: today in the accent colour
DAYL=''.join(cond([(DAYOK(i),cap(tmpl('%s',pick(f'(([DAY_OF_WEEK] + {i-1}) % 7)' if i else '([DAY_OF_WEEK] - 1)',list('SMTWTFS'))),x=72+i*28-13,w=26,col=A0 if i==0 else GY,low=False))]) for i in range(5))
forecast=cond([('[WEATHER.IS_AVAILABLE] && [WEATHER.DAYS.1.IS_AVAILABLE]',full('fc_ok',both('fc',fcols)+DAYL))],NODATA('fc_none',lambda a,b,k:''.join(track(72+i*28,k) for i in range(5))))
# The watch gives one chance for all precipitation. The word comes from the conditions: whichever of rain and snow comes first,
# now or in the next five hours. Sleet counts as snow.
SNOWS,RAINS=(5,7,10,11),(4,6,9,12)
def among(v,ids): return '('+' || '.join(f'{v} == {n}' for n in ids)+')'
WET='"rain"'
for i in range(5,-1,-1):
    v='[WEATHER.CONDITION]' if i==0 else f'[WEATHER.HOURS.{i}.CONDITION]';ok='[WEATHER.IS_AVAILABLE]' if i==0 else f'[WEATHER.HOURS.{i}.IS_AVAILABLE]'
    WET=f'({ok} && {among(v,SNOWS)}) ? "snow" : (({ok} && {among(v,RAINS)}) ? "rain" : ({WET}))'
# Rain: chance today and the next five days. A dry day has no lit dots. Later days are white for snow, blue for rain.
RP=['[WEATHER.CHANCE_OF_PRECIPITATION]']+[f'[WEATHER.DAYS.{i}.CHANCE_OF_PRECIPITATION]' for i in range(1,6)]
def rcols(a,b,k):
    o=''
    for i,q in enumerate(RP):
        x=70+i*23;bar=lambda c:vbar(x,'0',f'(clamp(round({q} * 8 / 100), 1, 8) - 1)',c,k)
        body=bar(A0) if i==0 else bar(a) if k<1 else cond([(among(f'[WEATHER.DAYS.{i}.CONDITION_DAY]',SNOWS),bar(SNOW))],bar(RAIN))
        o+=cond([(DAYOK(i),track(x,k)+cond([(f'{q} > 0',body)]))])
    return o
rain=cond([('[WEATHER.IS_AVAILABLE] && [WEATHER.DAYS.1.IS_AVAILABLE]',full('rn_ok',both('rn',rcols)+cap(tmpl('%s %s%%',WET,RP[0]))))],NODATA('rn_none',lambda a,b,k:''.join(track(70+i*23,k) for i in range(6))))
# Steps: 40 dots are the daily goal. The next dot to earn is "now"; at the goal, all are lit.
SN='floor([STEP_PERCENT] * 40 / 100)'
def sdots(done): return both('steps_d' if done else 'steps_n',lambda a,b,k:field(72,226,8,5,16,12*k,('0','39' if done else f'{SN} - 1'),('39','0') if done else (f'{SN} + 1','39'),'39' if done else SN,a,b,a if done else A0,(12 if done else 14)*k,k))
# The goal is never below 1000, so 0 means that the watch has not sent any step data yet.
steps=cond([('[STEP_GOAL] > 0',full('st_ok',cond([('[STEP_PERCENT] >= 100',sdots(True))],sdots(False))+cap(tmpl('goal %s%%','[STEP_PERCENT]'))))],NODATA('st_none',lambda a,b,k:draw(''.join(dline(72,226+r*16,72+112.2,226+r*16,16,12*k,'#333333' if k==1 else '#1E1E1E') for r in range(5)))))
# ---------- tap areas: the face draws these parts itself, so they need their own action. Slots bring theirs.
WEATHER='com.google.android.apps.weather/com.google.android.wearable.weather.pixel.ui.activity.WeatherActivity' # Pixel Watch; WFF has no weather shortcut
HEALTH='com.fitbit.FitbitMobile/com.google.android.wearable.fitbit.mainapp.today.TodayMainActivity' # Pixel Watch: what the watch's own steps slot opens
def tap(name,x,y,w,h,target): return f'<PartDraw name="tap_{name}" x="{x}" y="{y}" width="{w}" height="{h}"><Launch target="{target}"/><Rectangle x="0" y="0" width="{w}" height="{h}"><Fill color="#00000000"/></Rectangle></PartDraw>'
def ptap(name,target): return tap(name,54,206,144,130,target)
# ---------- ring layout
def ringrow(y,v,l,c): return full('row',text(203,y-2,84,36,27,B_,c,'END',v,True)+text(297,y-2,92,36,22,M_,GY,'START',l,True))
def stackrow(y,v,l,c): return full('row',text(324,y,100,36,27,B_,c,'START',v,True)+text(324,y+31,100,28,21,M_,GY,'START',l,True)) # Giant
def brow(y,val,lab,ok,none,place=ringrow,fmt='%s'): # built-in row
    return cond([(ok,place(y,tmpl(fmt,val),tmpl('%s',lab),WH))],place(y,'--',none,GY))
WX=pick('[WEATHER.CONDITION]',['weather','clear','cloudy','fog','rain','snow','rain','snow','sunny','storm','sleet','snow','rain','mist','cloudy','windy','weather'])
# When it is dry now, the word tells when rain or snow starts, up to five hours ahead.
SOON=WX
for i in range(5,0,-1):
    v=f'[WEATHER.HOURS.{i}.CONDITION]';ok=f'[WEATHER.HOURS.{i}.IS_AVAILABLE]'
    SOON=f'({ok} && {among(v,SNOWS)}) ? "snow {i}h" : (({ok} && {among(v,RAINS)}) ? "rain {i}h" : ({SOON}))'
# When it is wet now, it tells when that stops.
WETNOW=among('[WEATHER.CONDITION]',SNOWS+RAINS)
STOP=WX
for i in range(5,0,-1): STOP=f'([WEATHER.HOURS.{i}.IS_AVAILABLE] && !{among(f"[WEATHER.HOURS.{i}.CONDITION]",SNOWS+RAINS)}) ? "dry {i}h" : ({STOP})'
SOON=f'{WETNOW} ? ({STOP}) : ({SOON})'
# The row above then names the rain or snow, so the chance row does not repeat it.
LATER=f'!{WETNOW} && ('+' || '.join(f'([WEATHER.HOURS.{i}.IS_AVAILABLE] && {among(f"[WEATHER.HOURS.{i}.CONDITION]",SNOWS+RAINS)})' for i in range(1,6))+')'
# Wet now and for the next five hours, as far as the watch knows: a chance says nothing then, so the row shows today's high.
STAYS=f'{WETNOW} && [WEATHER.HOURS.1.IS_AVAILABLE] && !('+' || '.join(f'([WEATHER.HOURS.{i}.IS_AVAILABLE] && !{among(f"[WEATHER.HOURS.{i}.CONDITION]",SNOWS+RAINS)})' for i in range(1,6))+')'
CHANCE=f'({LATER}) ? "chance" : ({WET})'
def brow_w(y,place=ringrow): return brow(y,'[WEATHER.TEMPERATURE]',SOON,'[WEATHER.IS_AVAILABLE]','weather',place,'%s°')
def brow_p(y,place=ringrow): return brow(y,'[WEATHER.CHANCE_OF_PRECIPITATION]',CHANCE,'[WEATHER.IS_AVAILABLE]','rain',place,'%s%%')
# When no rain or snow is near, the row shows something more useful: a high UV index, or today's high if the chance is 0%.
def brow_r(y,place=ringrow):
    dry=f'[WEATHER.IS_AVAILABLE] && !{WETNOW} && !({LATER})'
    one=lambda fmt,v,l:brow(y,v,l,'[WEATHER.IS_AVAILABLE]','rain',place,fmt)
    return cond([(f'{dry} && [WEATHER.UV_INDEX] >= 6',one('%s','[WEATHER.UV_INDEX]','"UV"'))],cond([(f'({STAYS}) || ([WEATHER.IS_AVAILABLE] && !{WETNOW} && [WEATHER.CHANCE_OF_PRECIPITATION] == 0)',one('%s°','[WEATHER.DAY_TEMPERATURE_HIGH]','"high"'))],brow_p(y,place)))
RR=217 # radius of the seconds ring: as wide as fits, with the 15 px second dot 3 px from the edge of the screen
# A Pixel Watch shows unread notifications as a small bar below the ring at 6 o'clock. The ring opens there (seconds 29 to 31)
# to point at it. Do Not Disturb and airplane mode cover the dot at 12 o'clock: a face can't detect those, so the ring stays whole there.
ICONS='[UNREAD_NOTIFICATION_COUNT] > 0'
gap=cond([(ICONS,draw('<Rectangle x="0" y="0" width="68" height="38"><Fill color="#000000"/></Rectangle>',194,418,68,38))])
seconds=full('seconds',draw(darc(228,228,RR,60,359.5,8,'#333333'))+draw(darc(228,228,RR,60,1,8,WH,tr('endAngle','[SECOND] * 6 + 1')))+draw(dot(228,228-RR,15,A0),attr=' pivotX="0.5" pivotY="0.5"',pre=tr('angle','[SECOND] * 6'))+gap,pre=HIDE)
ring=full('ring',seconds+date(49)+clock(98)+grp('panel',0,4,456,456,lst('panel',[('month',full('p_month',month+ptap('month','CALENDAR'))),('day',full('p_day',day+ptap('day','CALENDAR'))),('moon',full('p_moon',moon_+ptap('moon',WEATHER))),('hours',full('p_hours',hrs+ptap('hours',WEATHER))),('forecast',full('p_forecast',forecast+ptap('forecast',WEATHER))),('rain',full('p_rain',rain+ptap('rain',WEATHER))),('steps',full('p_steps',steps+ptap('steps',HEALTH)))]))+full('ring_rows',brow_w(210)+brow_r(245)+tap('weather',203,208,186,68,WEATHER),pre=HIDE))
# ---------- modules layout
def dateline(n,y): # date and temperature
    b=lambda body,c=WH:text(78,y,300,34,25,M_,c,'CENTER',body)
    return full(n,cond([('[WEATHER.IS_AVAILABLE]',b(tmpl('%s %s %s %s°','[DAY_OF_WEEK_S]','[DAY]','[MONTH_S]','[WEATHER.TEMPERATURE]')))],b(DATE)),pre=HIDE)+full(n+'_dim',b(DATE,'#8A8A8A'),' alpha="0"',SHOW)
mdate=dateline('m_date',46)
modules=full('modules',draw('<RoundRectangle x="44" y="96" width="368" height="118" cornerRadiusX="59" cornerRadiusY="59"><Fill color="#1E1E20"/></RoundRectangle>',pre=HIDE)+mdate+clock(109)+tap('m_date',78,40,300,54,WEATHER))
def awake(f): return f('',HIDE,'')+f('_dim',SHOW,' alpha="0"') # a normal and an always-on version
# ---------- matrix layout: everything sits on one grid, with dots at 8 + 10 n
def mx_date(v,pre,at): # three letters, a gap and one or two digits, centred on the grid
    day,num=tmpl('%s','[DAY_OF_WEEK_S]'),tmpl('%s','[DAY]');tint='' if v else '#B4B4B4'
    two=btext(118,38,120,60,60,'mid'+v,day,tint,True)+btext(258,38,80,60,60,'mid'+v,num,tint)
    one=btext(138,38,120,60,60,'mid'+v,day,tint,True)+btext(278,38,40,60,60,'mid'+v,num,tint)
    return full('mx_date'+v,cond([('[DAY] >= 10',two)],one),at,pre)
def mx_time(v,pre,at):
    c=lambda fmt,hf:f'<DigitalClock x="95" y="108" width="266" height="80"><TimeText x="0" y="0" width="266" height="80" format="{fmt}" hourFormat="{hf}" align="CENTER"><BitmapFont family="mtime{v}" size="80"/></TimeText></DigitalClock>'
    return full('mx_time'+v,cond([('[IS_24_HOUR_MODE]',c('hh:mm','24'))],c('h:mm','12')),at,pre)
# The second: a dot of the grid that goes round the edge. Its place is snapped to the grid, so it only covers a dot that is there.
# Drawn after the slots, or the battery's dots would hide it.
SNAP=lambda f,sign:f'3 + 10 * round((220 {sign} 211 * {f}(rad([SECOND] * 6))) / 10)'
mx_sec=draw('<Ellipse x="0" y="0" width="10" height="10"><Fill color="'+A0+'"/></Ellipse>',0,0,10,10,pre=HIDE+tr('x',SNAP('sin','+'))+tr('y',SNAP('cos','-')))
matrix=full('matrix',full('mx_bg','<PartImage x="0" y="0" width="456" height="456"><Image resource="matrix_bg"/></PartImage>',pre=HIDE)+awake(mx_date)+awake(mx_time)+full('mx_w',cond([('[WEATHER.IS_AVAILABLE]',text(134,200,188,36,24,M_,WH,'CENTER',tmpl('%s° %s','[WEATHER.TEMPERATURE]',SOON),True))],text(134,200,188,36,24,M_,GY,'CENTER','no weather'))+tap('mx_w',134,196,188,42,WEATHER),pre=HIDE)+tap('mx_date',108,40,240,60,'CALENDAR'))
# ---------- giant layout: hours above minutes, minutes in the accent colour
def giant_t(v,pre,at):
    dg=lambda x,y,w,src,tint='':btext(x,y,w,148,148,'giant'+v,tmpl('%s',src),tint,alpha=196 if v and tint else 255) # dimmed like the hours in always-on: the accent is the largest lit area there
    hrs_=cond([('[IS_24_HOUR_MODE]',dg(60,65,254,'[HOUR_0_23_Z]'))],cond([('[HOUR_1_12] >= 10',dg(60,65,254,'[HOUR_1_12]'))],dg(186,65,128,'[HOUR_1_12]')))
    return full('g_time'+v,hrs_+dg(60,233,254,'[MINUTE_Z]',A0),at,pre)
GLOW='[BATTERY_PERCENT] <= 15 && ![BATTERY_CHARGING_STATUS]'
def ggauge(c): # the face draws this battery itself: slot 2 would cover the minutes
    n='(clamp(round([BATTERY_PERCENT] / 10), 1, 10) - 1)'
    return draw(dline(149,412,257.1,412,12,9,'#4B4B4E')+dline(149,412,149.1,412,12,9,c,tr('endX',f'149.1 + {n} * 12')))+text(271,395,70,34,23,B_,c,'START',tmpl('%s%%','[BATTERY_PERCENT]'))
giant=full('giant',date(28)+awake(giant_t)+full('g_rows',brow_w(92,stackrow)+brow_r(314,stackrow)+cond([(GLOW,ggauge(A0))],ggauge(WH))+tap('g_w',318,90,110,64,WEATHER)+tap('g_r',318,334,100,44,WEATHER)+tap('g_date',128,30,200,34,'CALENDAR')+tap('g_batt',140,392,190,42,'BATTERY_STATUS'),pre=HIDE))
# ---------- hourly layout: now and the next eight hours, the most that the watch supplies. Hours that are missing are left out.
HOK=lambda i:'[WEATHER.IS_AVAILABLE]' if i==0 else f'[WEATHER.HOURS.{i}.IS_AVAILABLE]'
HT=['[WEATHER.TEMPERATURE]']+[f'[WEATHER.HOURS.{i}.TEMPERATURE]' for i in range(1,9)]
HC=['[WEATHER.CONDITION]']+[f'[WEATHER.HOURS.{i}.CONDITION]' for i in range(1,9)]
HD=['[WEATHER.IS_DAY]']+[f'[WEATHER.HOURS.{i}.IS_DAY]' for i in range(1,9)]
QLO=QHI=HT[0]
for i in range(1,9): QLO=f'clamp({QLO}, 0 - 200, ({HOK(i)} ? {HT[i]} : {HT[0]}))';QHI=f'clamp({QHI}, ({HOK(i)} ? {HT[i]} : {HT[0]}), 200)'
def htrack(x,k): return draw(dline(x,276,x,276-77.2,11,8*k,'#333333' if k==1 else '#1E1E1E'))
def hchart(a,b,k):
    o='';dim=lambda c:c if k==1 else '#'+''.join(f'{int(int(c[j:j+2],16)*.6):02X}' for j in(1,3,5))
    for i in range(9):
        x=84+i*36;bar=lambda c:draw(dline(x,276,x,275.8,11,9*k,c,tr('endY',f'275.8 - 11 * (1 + round(({HT[i]} - {QLO}) * 6 / ({QHI} - {QLO} + 0.001)))')))
        o+=cond([(HOK(i),htrack(x,k)+sky(HC[i],bar,dim,HD[i]))])
    return o
HL=lambda i:f'round([IS_24_HOUR_MODE] ? ([HOUR_0_23] + {i}) % 24 : ([HOUR_0_23] + {i+11}) % 12 + 1)'
hlabels=full('h_lab',''.join(cond([(HOK(i),text(66+i*36,283,36,28,20,M_,A0 if i==0 else GY,'CENTER',tmpl('%s',HL(i))))]) for i in range(9)),pre=HIDE)
chart=cond([('[WEATHER.IS_AVAILABLE] && [WEATHER.HOURS.1.IS_AVAILABLE]',full('h_ok',both('h_chart',hchart)+hlabels))],full('h_none',both('h_empty',lambda a,b,k:''.join(htrack(84+i*36,k) for i in range(9)))+text(128,283,200,30,22,M_,GY,'CENTER','no weather data',pre=HIDE)))
hourly=full('hourly',dateline('h_date',30)+clock(75)+chart+tap('h_date',98,28,260,38,'CALENDAR')+tap('h_chart',62,190,332,120,WEATHER))
# ---------- complications
TX,TI,IC='[COMPLICATION.TEXT]','[COMPLICATION.TITLE]','[COMPLICATION.MONOCHROMATIC_IMAGE]'
VAL={'SHORT_TEXT':TX,'RANGED_VALUE':f'{TX} != null ? {TX} : round([COMPLICATION.RANGED_VALUE_VALUE])','GOAL_PROGRESS':f'{TX} != null ? {TX} : round([COMPLICATION.GOAL_PROGRESS_VALUE])'}
RV,RA,RB='[COMPLICATION.RANGED_VALUE_VALUE]','[COMPLICATION.RANGED_VALUE_MIN]','[COMPLICATION.RANGED_VALUE_MAX]'
GV,GT='[COMPLICATION.GOAL_PROGRESS_VALUE]','[COMPLICATION.GOAL_PROGRESS_TARGET_VALUE]'
FR={'RANGED_VALUE':f'(clamp({RV}, {RA}, {RB}) - {RA}) / ({RB} - {RA})','GOAL_PROGRESS':f'clamp({GV}, 0, {GT}) / {GT}'}
def img(x,y,s,tint,res=IC): return f'<PartImage x="{x}" y="{y}" width="{s}" height="{s}"{f" tintColor={chr(34)}{tint}{chr(34)}" if tint else ""}><Image resource="{res}"/></PartImage>'
S=lambda e:tmpl('%s',e)
# Steps come as text, and the watch has sent "6482", "6,482" and "6 482" (with one of several kinds of space). The separator is left out:
# five characters with one in second place, or six with one in third place. The rest must look like three digits: "6 May", "3 / 5" and
# "1, 23" stay as they are.
SEPS=', \u00a0\u202f\u2009'
def among_(e,i,cs): return '('+' || '.join(f'subText({e}, {i}, {i+1}) == "{c}"' for c in cs)+')'
def sep(e,n): return f'textLength({e}) == {n+4} && {among_(e,n,SEPS)} && {among_(e,n+3,"0123456789")} && {among_(e,n+2,"0123456789")} && subText({e}, {n+1}, {n+2}) != " " && subText({e}, {n+1}, {n+2}) != "-"' # separator after n digits
def ex(t_): return TX if VAL[t_]==TX else f'({VAL[t_]})'
def SV(t_): # a slot's value without the separator
    if t_=='RANGED_VALUE' or VAL[t_]!=TX: return S(VAL[t_]) # steps do not come as this type, and a plain number has no separator
    e=ex(t_);return tmpl('%s%s',f'({sep(e,1)}) ? subText({e}, 0, 1) : (({sep(e,2)}) ? subText({e}, 0, 2) : {e})',f'({sep(e,1)}) ? subText({e}, 2, 5) : (({sep(e,2)}) ? subText({e}, 3, 6) : "")')
def upto(t_,n): # is the value at most n characters long, without the separator?
    e=ex(t_)
    if t_=='RANGED_VALUE' or VAL[t_]!=TX or n not in(4,5): return f'textLength({e}) <= {n}'
    return f'textLength({e}) <= {n} || ({sep(e,n-3)})'
# Goal reached: the watch's own goal, or 10,000 when it does not share one, told by the length: five digits or more.
GOAL=f'([STEP_GOAL] > 0 && [STEP_PERCENT] >= 100) || ([STEP_GOAL] <= 0 && (textLength({TX}) >= 6 || (textLength({TX}) == 5 && !{among_(TX,1,SEPS+".")})))'
def crow(t_,w,split,col,word,hit=None,zv=27,zl=22): # value + label row, h 36
    row_=lambda n,lab,c=col:grp(n,0,0,w,36,text(0,0,split-10,36,zv,B_,c,'END',SV(t_),True)+lab)
    words=lambda n,b,c=col:row_(n,text(split,0,w-split,36,zl,M_,GY,'START',b,True,True),c)
    named=cond([(hit,words('vg',word,A0))],words('vw',word)) if hit else words('vw',word)
    # A Pixel Watch sends steps and heart rate with an icon and no title. The face can't see which app fills a slot, so "Row labels" decides.
    icon_=grp('labels',0,0,w,36,lst('labels',[('words',grp('named',0,0,w,36,named)),('icons',row_('vi',img(split,7,22,GY)))]))
    return cond([(f'{TI} != null',words('vt',S(TI)))],cond([(f'{IC} != null',icon_)],text(6,0,w-6,36,zv,B_,col,'START',SV(t_),True)))
def label(x,y,w,h,z,al,word,s=24): # title, else the word for the default app, else the app's icon
    ix=x if al=='START' else x+(w-s)//2;im=img(ix,y+2,s,GY);t=lambda b:text(x,y,w,h,z,M_,GY,al,b,True,True)
    named=grp('labels',0,0,x+w,y+h,lst('labels',[('words',t(word)),('icons',im)])) if word else im
    return cond([(f'{TI} != null',t(S(TI)))],cond([(f'{IC} != null',named)]))
def hitcol(hit,f,c): # the accent at the goal, but only where the row says "steps": the face can't tell which app is in the slot
    return cond([(f'{TI} == null && {IC} != null && ({hit})',grp('labels_hit',0,0,456,456,lst('labels',[('words',f(A0)),('icons',f(c))])))],f(c)) if hit else f(c)
def goal_(t_): return GOAL if t_=='SHORT_TEXT' else '[STEP_GOAL] > 0 && [STEP_PERCENT] >= 100'
def stack(t_,w,h,x,y,word,hit=None): # Giant: value above label
    return grp('stack',0,0,w,h,hitcol(hit,lambda c:text(x,y,w-x,36,27,B_,c,'START',SV(t_),True),WH)+label(x,y+31,w-x,27,21,'START',word))
def mdots(t_,w,h,cx,y,fam,most,size,word,col,ly,hit=None): # Matrix: value in dots, or in letters when it is too long, above a label
    bw=2*min(cx,w-cx);tw=min(bw,108) # letters: no wider than the hole for the label, so that slots 1 and 3 stay apart
    val=lambda c:cond([(upto(t_,most),btext(cx-bw//2,y,bw,size,size,fam,SV(t_),c,True))],text(cx-tw//2,y+(size-36)//2,tw,36,26,B_,c,'CENTER',SV(t_),True,minsize=16))
    return grp('mdots',0,0,w,h,hitcol(hit,val,col)+label(cx-50,ly,100,28,20,'CENTER',word))
NUM={'RANGED_VALUE':'round([COMPLICATION.RANGED_VALUE_VALUE])','GOAL_PROGRESS':'round([COMPLICATION.GOAL_PROGRESS_VALUE])'}
def texted(i,t_,w,h,bodies): # the app's text, or its number when it sends none. One check around it all keeps the expressions short (faster to load).
    if t_ not in NUM or i==2: return bodies(t_)
    old=VAL[t_];VAL[t_]=TX;a=bodies(t_);VAL[t_]=NUM[t_];b=bodies(t_);VAL[t_]=old
    return grp('has_text',0,0,w,h,cond([(f'{TX} != null',a)],b))
def slot(i,name,x,y,w,h,bound,types,dflt,bodies):
    dp=f'<DefaultProviderPolicy defaultSystemProvider="{dflt[0]}" defaultSystemProviderType="{dflt[1]}"/>'
    return f'<ComplicationSlot slotId="{i}" name="{name}" displayName="slot_{name}" x="{x}" y="{y}" width="{w}" height="{h}" supportedTypes="{" ".join(types)} EMPTY">{dp}{bound}{HIDE}'+''.join(f'<Complication type="{t_}">{texted(i,t_,w,h,bodies)}</Complication>' for t_ in types)+'</ComplicationSlot>'
TXT=['SHORT_TEXT','RANGED_VALUE','GOAL_PROGRESS'];IMG=['MONOCHROMATIC_IMAGE','SMALL_IMAGE']
def imgbody(t_,x,y,s,tint): return img(x,y,s,tint) if t_=='MONOCHROMATIC_IMAGE' else img(x,y,s,'','[COMPLICATION.SMALL_IMAGE]')
def layouts(r_=None,m=None,w=144,h=124,**more): return grp('by_layout',0,0,w,h,lst('layout',[(k,b) for k,b in(('ring',r_),('modules',m),*more.items()) if b]))
def s1(t_): # 144 x 124, centre x 72
    disc=draw(oval(72,66,58,A2),0,0,144,124)
    if t_ in IMG:
        return layouts(grp('if_panel',0,0,144,124,lst('panel',[('complication',grp('big_i',0,0,144,124,imgbody(t_,42,20,60,A0)))])),grp('disc',0,0,144,124,disc+imgbody(t_,46,40,52,A3)),matrix=grp('mx_i',0,0,144,124,imgbody(t_,50,30,48,A0)))
    ln=lambda n:upto(t_,n)
    num=cond([(ln(2),btext(0,0,144,84,84,'big',SV(t_),A0,True)),(ln(3),btext(0,14,144,56,56,'big',SV(t_),A0,True)),(ln(5),btext(0,24,144,32,32,'big',SV(t_),A0,True))],text(4,18,136,48,36,B_,A0,'CENTER',SV(t_),True))
    lab=cond([(f'{TI} != null',text(0,88,144,34,24,M_,GY,'CENTER',S(TI),True,True)),(f'{IC} != null',img(58,94,26,GY))])
    mod=cond([(f'{IC} != null',grp('d_i',0,0,144,124,img(56,20,32,A3)+text(22,58,100,42,32,B_,A3,'CENTER',SV(t_),True))),(f'{TI} != null',grp('d_t',0,0,144,124,text(22,28,100,42,32,B_,A3,'CENTER',SV(t_),True)+text(26,70,92,28,20,M_,A3,'CENTER',S(TI),True,True)))],text(18,44,108,44,32,B_,A3,'CENTER',SV(t_),True))
    return layouts(grp('if_panel',0,0,144,124,lst('panel',[('complication',grp('big_n',0,5,144,119,num+lab))])),grp('disc',0,0,144,124,disc+mod),matrix=mdots(t_,144,124,74,24,'mid',3,60,'bpm',A0,82))
def circ(t_,word=None): # 100 x 100
    side=dict(giant=stack(t_,100,100,19,10,word,goal_(t_) if t_ in TXT else None)) if word and t_ in TXT else dict(giant=imgbody(t_,19,18,40,WH)) if word else {}
    side['matrix']=grp('mx_ci',0,0,100,100,imgbody(t_,30,18,40,WH)) if t_ in IMG else mdots(t_,100,100,50,23,'half',5,30,word,WH,66,goal_(t_) if word else None)
    disc=draw(oval(50,50,50,'#1E1E20'),0,0,100,100)
    if t_ in IMG: return layouts(w=100,h=100,m=grp('c_i',0,0,100,100,disc+imgbody(t_,26,26,48,WH)),**side)
    if t_=='SHORT_TEXT':
        b=cond([(f'{TI} != null',grp('c_t',0,0,100,100,text(6,18,88,36,26,B_,WH,'CENTER',SV(t_),True,minsize=16)+text(10,50,80,28,20,M_,'#B4B4B8','CENTER',S(TI),True,True,16))),(f'{IC} != null',grp('c_ic',0,0,100,100,img(37,16,26,'#B4B4B8')+text(6,42,88,38,26,B_,WH,'CENTER',SV(t_),True,minsize=16)))],text(6,31,88,38,26,B_,WH,'CENTER',SV(t_),True,minsize=16))
        return layouts(w=100,h=100,m=grp('c_s',0,0,100,100,disc+b),**side)
    rg=draw(darc(50,50,42,20,359,7,'#4B4B4E'),0,0,100,100)+draw(darc(50,50,42,20,1,7,WH,tr('endAngle',f'1 + 18 * (clamp(round({FR[t_]} * 20), 1, 20) - 1)')),0,0,100,100)
    return layouts(w=100,h=100,m=grp('c_r',0,0,100,100,disc+rg+text(15,33,70,34,22,B_,WH,'CENTER',SV(t_),True,minsize=16)),**side)
def bottom(t_): # 248 x 72 at 104,350. Modules draws in the top 54; Ring draws the gauge 18 lower, halfway between the rows and the seconds ring
    v=VAL[t_];pill=draw('<RoundRectangle x="0" y="0" width="248" height="54" cornerRadiusX="27" cornerRadiusY="27"><Fill color="#1E1E20"/></RoundRectangle>',0,0,248,54)
    if t_=='SHORT_TEXT':
        row=lambda c:cond([(f'{TI} != null',grp('b_t',0,0,248,54,text(20,9,112,36,26,B_,c,'END',S(v),True)+text(142,9,92,36,22,M_,GY,'START',S(TI),True,True))),(f'{IC} != null',grp('b_i',0,0,248,54,text(20,9,112,36,26,B_,c,'END',S(v),True)+img(142,15,24,GY)))],text(20,9,208,36,26,B_,c,'CENTER',S(v),True))
        return layouts(w=248,h=72,hourly=grp('b_h',0,8,248,54,row(WH)),matrix=grp('b_x',0,8,248,54,row(WH)),r_=grp('b_r',0,8,248,54,row(WH)),m=grp('b_m',0,0,248,54,pill+row(WH)))
    n=f'(clamp(round({FR[t_]} * 10), 1, 10) - 1)'
    # The battery sends plain "84". Add the sign to a bare whole number on a 0-100 scale that is close to the
    # battery level: the two can update at different moments.
    B='[BATTERY_PERCENT]';batt=f'{RA} == 0 && {RB} == 100 && {RV} - {B} <= 5 && {B} - {RV} <= 5 && {TX} != null'
    bare=f'{batt} && textLength({TX}) == ({RV} >= 100 ? 3 : ({RV} >= 10 ? 2 : 1))';LOW=f'{B} <= 15 && ![BATTERY_CHARGING_STATUS]' # when battery saver turns on by itself; a face can't detect the saver
    def val(x,y,w,h,z,f_,c,al,word): # when the battery is low, the number takes the accent colour, and says so where there is room
        plain=text(x,y,w,h,z,f_,c,al,S(v),True)
        if t_!='RANGED_VALUE': return plain
        # Nested, not a flat list: when an earlier case stops being true, Wear OS shows the default, not a later case that is still true.
        lo=lambda fmt:cond([(LOW,text(x,y,w,h,z,f_,A0,al,tmpl(fmt+word,TX),True))],text(x,y,w,h,z,f_,c,al,tmpl(fmt,TX),True))
        norm=cond([(bare,lo('%s%%'))],lo('%s'))
        if word:
            ch=lambda f:text(x-20,y,w+40,h,z,f_,c,al,tmpl(f+' chg',TX),True)
            norm=cond([('[BATTERY_CHARGING_STATUS]',cond([(bare,ch('%s%%'))],ch('%s')))],norm)
        return cond([(batt,norm)],plain)
    def g(x,y,p,d,c,u): return draw(dline(x,y,x+9*p+.1,y,p,d,u)+dline(x,y,x+.1,y,p,d,c,tr('endX',f'{x+.1:g} + {n} * {p}')),0,0,248,54)
    ringv=lambda n_:grp(n_,0,18,248,54,g(56,10,15,10,A0,A1)+val(44,19,160,35,25,B_,WH,'CENTER',' low'))
    # Matrix: dots at 8 + 10 n of the face, 23 of them for the gauge
    mt=lambda c:cond([(bare if t_=='RANGED_VALUE' else '1 == 2',btext(4,-2,240,60,60,'mid',tmpl('%s%%',TX),c,True))],cond([(f'textLength({"("+v+")"}) <= 5',btext(4,-2,240,60,60,'mid',S(v),c,True))],text(4,10,240,36,26,B_,c,'CENTER',S(v),True)))
    mbar=draw(dline(14,68,234.1,68,10,8,'#555555')+dline(14,68,14.1,68,10,8,'#FFFFFF',tr('endX',f'14.1 + (clamp(round({FR[t_]} * 23), 1, 23) - 1) * 10')),0,0,248,72)
    mxv=grp('g_x',0,0,248,72,(cond([(f'{batt}',cond([(LOW,mt(A0))],mt('#B4B4B4')))],mt('#B4B4B4')) if t_=='RANGED_VALUE' else mt('#B4B4B4'))+mbar)
    return layouts(w=248,h=72,hourly=ringv('g_h'),matrix=mxv,r_=ringv('g_r'),m=grp('g_m',0,0,248,54,pill+g(38,27,12,9,WH,'#4B4B4E')+val(160,9,76,36,27,B_,WH,'START','')))
box=lambda w,h,m=2:f'<BoundingRoundBox x="{m}" y="{m}" width="{w-2*m}" height="{h-2*m}" cornerRadius="10" outlinePadding="2"/>'
ov=lambda w,h:f'<BoundingOval x="0" y="0" width="{w}" height="{h}" outlinePadding="2"/>'
# Drawing is clipped to the bounds, so they must hold the whole shape (slot 1's disc reaches y 124).
# The system step provider only offers SHORT_TEXT.
slots=slot(1,'left',54,214,144,124,box(144,124,0),TXT+IMG,('HEART_RATE','SHORT_TEXT'),s1)\
 +slot(2,'bottom',104,350,248,72,'<BoundingRoundBox x="0" y="0" width="248" height="72" cornerRadius="8" outlinePadding="2"/>',['RANGED_VALUE','GOAL_PROGRESS','SHORT_TEXT'],('WATCH_BATTERY','RANGED_VALUE'),bottom)\
 +slot(3,'middle',197,230,100,100,ov(100,100),TXT+IMG,('SUNRISE_SUNSET','SHORT_TEXT'),circ)\
 +slot(4,'right',305,230,100,100,ov(100,100),['GOAL_PROGRESS','RANGED_VALUE','SHORT_TEXT']+IMG,('STEP_COUNT','SHORT_TEXT'),lambda t_:circ(t_,'steps'))\
 +slot(5,'lower_row',203,313,186,36,box(186,36),TXT,('HEART_RATE','SHORT_TEXT'),lambda t_:layouts(crow(t_,186,94,A0,'bpm'),w=186,h=36,hourly=crow(t_,186,133,A0,'bpm',None,24,20)))\
 +slot(6,'upper_row',203,278,186,36,box(186,36),TXT,('STEP_COUNT','SHORT_TEXT'),lambda t_:layouts(crow(t_,186,94,WH,'steps',GOAL if t_=='SHORT_TEXT' else '[STEP_GOAL] > 0 && [STEP_PERCENT] >= 100'),w=186,h=36))\
 +slot(7,'lower_left',48,313,155,36,box(155,36),TXT,('STEP_COUNT','SHORT_TEXT'),lambda t_:layouts(w=155,h=36,hourly=crow(t_,155,92,WH,'steps',goal_(t_),24,20)))\
 +slot(8,'side',324,166,100,58,box(100,58),TXT,('HEART_RATE','SHORT_TEXT'),lambda t_:layouts(w=100,h=58,giant=stack(t_,100,58,0,0,'bpm')))
# ---------- settings
TH=[('red','Red','#FF3B30 #4A1A17 #D6281F #FFFFFF'),('amber','Amber','#FFB020 #4A3508 #FFB020 #000000'),('green','Green','#4BE38A #123F26 #4BE38A #000000'),('blue','Blue','#5AB0FF #16324D #5AB0FF #000000'),('white','White','#F4F4F4 #4A4A4A #F4F4F4 #000000'),('purple','Purple','#B57BFF #33204F #B57BFF #000000'),('pink','Pink','#FF6FB5 #4A1B33 #FF6FB5 #000000'),('teal','Teal','#2FD6C8 #0D3D39 #2FD6C8 #000000')]
strings={'app_name':'Dots','set_colour':'Colour','set_layout':'Layout','set_panel':'Panel','set_labels':'Row labels','labels_words':'Words','labels_icons':'Icons','layout_ring':'Ring','layout_modules':'Modules','layout_matrix':'Matrix','layout_giant':'Giant','layout_hourly':'Hourly','preset_everyday':'Everyday','preset_widgets':'Widgets','preset_matrix':'Matrix','preset_giant':'Giant','preset_hourly':'Hourly',
 'slot_lower_left':'Lower left','slot_side':'Side',
 'slot_left':'Left','slot_bottom':'Bottom','slot_middle':'Middle','slot_right':'Right','slot_lower_row':'Lower row','slot_upper_row':'Upper row'}
conf='<ColorConfiguration id="accent" displayName="set_colour" defaultValue="red">'
for i,n,c in TH: strings['colour_'+i]=n;conf+=f'<ColorOption id="{i}" displayName="colour_{i}" colors="{c}"/>'
# Only one setting may list complicationSlotIds: Wear OS 7 rejects the whole face if Layout and Panel both do.
conf+='</ColorConfiguration><ListConfiguration id="layout" displayName="set_layout" defaultValue="ring"><ListOption id="ring" displayName="layout_ring" icon="icon_ring" childSettingIds="panel labels" complicationSlotIds="1 2 5 6"/><ListOption id="modules" displayName="layout_modules" icon="icon_modules" complicationSlotIds="1 2 3 4"/><ListOption id="matrix" displayName="layout_matrix" icon="icon_matrix" childSettingIds="labels" complicationSlotIds="1 2 3 4"/><ListOption id="giant" displayName="layout_giant" icon="icon_giant" childSettingIds="labels" complicationSlotIds="4 8"/><ListOption id="hourly" displayName="layout_hourly" icon="icon_hourly" childSettingIds="labels" complicationSlotIds="2 5 7"/></ListConfiguration>'
conf+='<ListConfiguration id="panel" displayName="set_panel" defaultValue="forecast">'
for q in PN:
    k=q.lower();strings['panel_'+k]=q;conf+=f'<ListOption id="{k}" displayName="panel_{k}" icon="icon_panel_{k}"/>'
conf+='</ListConfiguration><ListConfiguration id="labels" displayName="set_labels" defaultValue="words"><ListOption id="words" displayName="labels_words"/><ListOption id="icons" displayName="labels_icons"/></ListConfiguration><Flavors defaultValue="everyday">'
for f,l in(('everyday','ring'),('widgets','modules'),('matrix','matrix'),('giant','giant'),('hourly','hourly')): conf+=f'<Flavor id="{f}" displayName="preset_{f}" icon="icon_{l}"><Configuration id="accent" optionId="red"/><Configuration id="layout" optionId="{l}"/><Configuration id="panel" optionId="forecast"/><Configuration id="labels" optionId="words"/></Flavor>'
conf+='</Flavors>'
xml='<?xml version="1.0" encoding="UTF-8"?>\n<WatchFace width="456" height="456" clipShape="CIRCLE">\n<Metadata key="CLOCK_TYPE" value="DIGITAL"/>\n<Metadata key="PREVIEW_TIME" value="11:24:38"/>\n<UserConfigurations>'+conf+'</UserConfigurations>\n<BitmapFonts>\n'+''.join(fonts)+'</BitmapFonts>\n<Scene backgroundColor="#ff000000">'+lst('layout',[('ring',ring),('modules',modules),('matrix',matrix),('giant',giant),('hourly',hourly)])+slots+lst('layout',[('matrix',mx_sec)])+'</Scene>\n</WatchFace>\n'
from lxml import etree
doc=etree.fromstring(xml.encode(),etree.XMLParser(remove_blank_text=True,strip_cdata=False));etree.indent(doc,'  ')
for f in doc.iter('Font','BitmapFont'):
    if f.getparent().tag=='BitmapFonts': continue
    for e in f.iter():
        if e.text and not e.text.strip(): e.text=None
        if e is not f and e.tail and not e.tail.strip(): e.tail=None
open(RES+'/raw/watchface.xml','wb').write(etree.tostring(doc,xml_declaration=True,encoding='UTF-8',pretty_print=True))
open(RES+'/values/strings.xml','w').write('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n'+''.join(f'    <string name="{k}">{v}</string>\n' for k,v in strings.items())+'</resources>\n')
open(RES+'/xml/watch_face_info.xml','w').write('<?xml version="1.0" encoding="utf-8"?>\n<WatchFaceInfo>\n    <Preview value="@drawable/preview" />\n    <MultipleInstancesAllowed value="true" />\n    <Editable value="true" />\n    <FlavorsSupported value="true" />\n</WatchFaceInfo>\n')
for w in('Medium','Bold'): shutil.copy(f'{HERE}/fonts/JetBrainsMono-{w}.ttf',f'{RES}/font/jetbrains_mono_{w.lower()}.ttf')
# Icons and the preview are the face itself, drawn by sim.py, so they can't go out of date. sim.py uses the fonts in design/fonts.
import sim,datetime
from PIL import Image,ImageDraw
def icon(n,size,**cfg):
    f=sim.R(sim.X,datetime.datetime(2026,12,25,11,24,38),{'accent':'red','layout':'ring','panel':'forecast',**cfg},sim.DEF).sf
    f.write_to_png(f'{RES}/drawable-nodpi/{n}.png');im=Image.open(f'{RES}/drawable-nodpi/{n}.png').convert('RGBA')
    m=Image.new('L',(912,912));ImageDraw.Draw(m).ellipse((0,0,911,911),fill=255);im.putalpha(m.resize((456,456)))
    MADE.add(n);im.resize((size,size),Image.LANCZOS).save(f'{RES}/drawable-nodpi/{n}.png')
for q in('ring','modules','matrix','giant','hourly'): icon('icon_'+q,200,layout=q)
for q in PN: icon('icon_panel_'+q.lower(),200,panel=q.lower())
icon('preview',456)
for f in os.listdir(f'{RES}/drawable-nodpi'):
    if f[:-4] not in MADE: os.remove(f'{RES}/drawable-nodpi/{f}');print('deleted old image',f)
print(len(xml),'chars;',len(os.listdir(RES+'/drawable-nodpi')),'images')
