"""Generates the Dots watch face project (Ring + Modules)."""
import sys,os,math,io,shutil,re
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
from L import D as DG,path,moon,mini,PN
import cairosvg
ROOT=os.path.dirname(HERE);RES=ROOT+'/watchface/src/main/res'
for d in('drawable-nodpi','font','raw','values','xml'): os.makedirs(f'{RES}/{d}',exist_ok=True)
def png(name,w,h,inner,scale=1):
    cairosvg.svg2png(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" fill="none" stroke-linecap="round">{inner}</svg>'.encode(),write_to=f'{RES}/drawable-nodpi/{name}.png',scale=scale)
# ---------- glyphs
G={k:DG[k].split() for k in '0123456789'}
rows=dict(A='01110 10001 10001 11111 10001 10001 10001',B='11110 10001 10001 11110 10001 10001 11110',C='01110 10001 10000 10000 10000 10001 01110',D='11110 10001 10001 10001 10001 10001 11110',E='11111 10000 10000 11110 10000 10000 11111',F='11111 10000 10000 11110 10000 10000 10000',G='01110 10001 10000 10111 10001 10001 01110',H='10001 10001 10001 11111 10001 10001 10001',I='111 010 010 010 010 010 111',J='00111 00010 00010 00010 00010 10010 01100',K='10001 10010 10100 11000 10100 10010 10001',L='10000 10000 10000 10000 10000 10000 11111',M='10001 11011 10101 10101 10001 10001 10001',N='10001 11001 10101 10011 10001 10001 10001',O='01110 10001 10001 10001 10001 10001 01110',P='11110 10001 10001 11110 10000 10000 10000',Q='01110 10001 10001 10001 10101 10010 01101',R='11110 10001 10001 11110 10100 10010 10001',S='01111 10000 10000 01110 00001 00001 11110',T='11111 00100 00100 00100 00100 00100 00100',U='10001 10001 10001 10001 10001 10001 01110',V='10001 10001 10001 10001 10001 01010 00100',W='10001 10001 10001 10101 10101 11011 10001',X='10001 10001 01010 00100 01010 10001 10001',Y='10001 10001 01010 00100 00100 00100 00100',Z='11111 00001 00010 00100 01000 10000 11111')
G.update({k:v.split() for k,v in rows.items()})
G.update({'-':'000 000 000 111 000 000 000'.split(),'.':'0 0 0 0 0 0 1'.split(),',':'00 00 00 00 01 01 10'.split(),':':'0 0 1 0 1 0 0'.split(),'%':'11001 11001 00010 00100 01000 10011 10011'.split(),'°':'11 11 00 00 00 00 00'.split(),'/':'00001 00001 00010 00100 01000 10000 10000'.split(),'+':'00000 00100 00100 11111 00100 00100 00000'.split()})
RN={'-':'dash','.':'dot',',':'comma',':':'colon','%':'pct','°':'deg','/':'slash','+':'plus'}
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
def btext(x,y,w,h,size,fam,body,tint='',up=False,pre=''):
    if up: body=f'<Upper>{body}</Upper>'
    return f'<PartText x="{x}" y="{y}" width="{w}" height="{h}"{f" tintColor={chr(34)}{tint}{chr(34)}" if tint else ""}>{pre}<Text align="CENTER" maxLines="1"><BitmapFont family="{fam}" size="{size}">{body}</BitmapFont></Text></PartText>'
def cond(cases,default=''):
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
def field(x0,y0,cols,nrows,p,d,past,fut,now,cp,cf,cn,dn):
    """past/fut = (first,last) cell expressions; now = cell expression"""
    o=''
    for r in range(nrows):
        a,b=cols*r,cols*r+cols-1
        for (f,l),c in((past,cp),(fut,cf)):
            if not c: continue
            s=f'clamp({f},{a},{b})';e=f'clamp({l},{a},{b})'
            o+=draw(dline(x0,y0+r*p,x0+1,y0+r*p,p,d,c,tr('startX',f'{x0} + ({s} - {a}) * {p}')+tr('endX',f'{x0}.2 + ({e} - {a}) * {p}')),
                    pre=tr('alpha',f'({l}) >= ({f}) && ({f}) <= {b} && ({l}) >= {a} ? 255 : 0'))
    return o+draw(dot(x0,y0,dn,cn,tr('x',f'{x0-dn/2:g} + (({now}) % {cols}) * {p}')+tr('y',f'{y0-dn/2:g} + floor(({now}) / {cols}) * {p}')))
def both(name,mk):
    """interactive + always-on versions"""
    return full(name+'_on',mk(WH,'#4A4A4A',1),pre=HIDE)+full(name+'_dim',mk('#8A8A8A','#2C2C2C',.62),' alpha="0"',SHOW)
# Ring's panel is centred on x = 128 and the rows end at 389, so that together they line up with the edges of the time.
def cap(body,x=53,w=150,col=WH): return text(x,302,w,34,24,M_,col,'CENTER',body,auto=True,low=True,pre=HIDE)
F1='(([DAY_OF_WEEK] + 5) % 7 - ([DAY] - 1) + 35) % 7'
month=both('month',lambda a,b,k:field(80,217,7,6,16,12*k,(f'({F1})',f'({F1}) + [DAY] - 2'),(f'({F1}) + [DAY]',f'({F1}) + [DAYS_IN_MONTH] - 1'),f'({F1}) + [DAY] - 1',a,b,A0,14*k))+cap(tmpl('week %s','[WEEK_IN_YEAR]'))
day=both('day',lambda a,b,k:field(73,226,6,4,22,15*k,('0','[HOUR_0_23] - 1'),('[HOUR_0_23] + 1','23'),'[HOUR_0_23]',a,b,A0,17*k))+cap(tmpl('day %s%%','round(([HOUR_0_23] * 60 + [MINUTE]) / 14.4)'))
# The position is a decimal from 0 to 28, such as 15.917. The font has one image per whole number.
def moonp(f,pre,al): return f'<PartText x="78" y="206" width="100" height="100" alpha="{al}">{pre}<Text align="CENTER" maxLines="1"><BitmapFont family="{f}" size="100">{tmpl("%s","round([MOON_PHASE_POSITION])")}</BitmapFont></Text></PartText>'
def pick(src,names):
    e=f'"{names[-1]}"'
    for i in range(len(names)-2,-1,-1): e=f'{src} == {i} ? "{names[i]}" : ({e})'
    return e
moon_=moonp('moon',HIDE,255)+moonp('moon_dim',SHOW,0)+cap(tmpl('%s',pick('[MOON_PHASE_TYPE]',['new moon','crescent','quarter','waxing','full moon','waning','quarter','crescent'])))
T=['[WEATHER.TEMPERATURE]']+[f'[WEATHER.HOURS.{i}.TEMPERATURE]' for i in range(1,6)]
def mm(a,b,s): return f'(({a}) {s} ({b}) ? ({a}) : ({b}))'
def ext(s): return mm(mm(mm(T[0],T[1],s),mm(T[2],T[3],s),s),mm(T[4],T[5],s),s)
HI,LO=ext('>'),ext('<')
def hcols(a,b,k,lit=True):
    o=draw(''.join(dline(70.5+i*23,298,70.5+i*23,298-77.2,11,8*k,'#333333' if k==1 else '#1E1E1E') for i in range(6)))
    if lit: o+=draw(''.join(dline(70.5+i*23,298,70.5+i*23,297.8,11,9*k,A0 if i==0 else a,tr('endY',f'297.8 - 11 * (1 + round(({t} - {LO}) * 6 / ({HI} - {LO} + 0.001)))')) for i,t in enumerate(T)))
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
def track(x,k): return draw(dline(x,298,x,298-77.2,11,8*k,'#333333' if k==1 else '#1E1E1E'))
# Forecast: lowest to highest temperature, coloured by the weather. Today is the first column.
SUN,RAIN,CLOUD,SNOW,STORM='#FFD23F','#4DA3FF','#A8A8A8','#F4F4F4','#B48CFF'
SKY=[(SUN,(1,8)),(RAIN,(4,6,12)),(SNOW,(5,7,10,11)),(STORM,(9,))] # condition numbers; all others are CLOUD
DLO=['[WEATHER.DAY_TEMPERATURE_LOW]']+[f'[WEATHER.DAYS.{i}.TEMPERATURE_LOW]' for i in range(1,5)]
DHI=['[WEATHER.DAY_TEMPERATURE_HIGH]']+[f'[WEATHER.DAYS.{i}.TEMPERATURE_HIGH]' for i in range(1,5)]
DCO=['[WEATHER.CONDITION]']+[f'[WEATHER.DAYS.{i}.CONDITION_DAY]' for i in range(1,5)]
FLO,FHI=DLO[0],DHI[0]
for i in range(1,5): # clamp works as min and max
    FLO=f'clamp({FLO}, 0 - 200, ({DAYOK(i)} ? {DLO[i]} : {DLO[0]}))';FHI=f'clamp({FHI}, ({DAYOK(i)} ? {DHI[i]} : {DHI[0]}), 200)'
def fcols(a,b,k):
    o=''
    for i in range(5):
        x=72+i*28;row_=lambda t:f'round(({t} - {FLO}) * 7 / ({FHI} - {FLO} + 0.001))'
        bar=lambda c:draw(dline(x,298,x,297.8,11,9*k,c,tr('startY',f'298 - 11 * {row_(DLO[i])}')+tr('endY',f'297.8 - 11 * {row_(DHI[i])}')))
        body=bar(CLOUD)
        dim=lambda c:c if k==1 else '#'+''.join(f'{int(int(c[j:j+2],16)*.6):02X}' for j in(1,3,5))
        body=bar(dim(CLOUD))
        for c,ids in SKY: c=dim(c);body=cond([(' || '.join(f'{DCO[i]} == {n}' for n in ids),bar(c))],body)
        o+=cond([(DAYOK(i),track(x,k)+body)])
    return o
# A letter for each day: today in the accent colour
DAYL=''.join(cond([(DAYOK(i),cap(tmpl('%s',pick(f'(([DAY_OF_WEEK] + {i-1}) % 7)' if i else '([DAY_OF_WEEK] - 1)',list('SMTWTFS'))),x=72+i*28-13,w=26,col=A0 if i==0 else GY).replace('<Lower>','').replace('</Lower>',''))]) for i in range(5))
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
        x=70.5+i*23;bar=lambda c:draw(dline(x,298,x,297.8,11,9*k,c,tr('endY',f'297.8 - 11 * (clamp(round({q} * 8 / 100), 1, 8) - 1)')))
        body=bar(A0) if i==0 else bar(a) if k<1 else cond([(among(f'[WEATHER.DAYS.{i}.CONDITION_DAY]',SNOWS),bar(SNOW))],bar(RAIN))
        o+=cond([(DAYOK(i),track(x,k)+cond([(f'{q} > 0',body)]))])
    return o
rain=cond([('[WEATHER.IS_AVAILABLE] && [WEATHER.DAYS.1.IS_AVAILABLE]',full('rn_ok',both('rn',rcols)+cap(tmpl('%s %s%%',WET,RP[0]))))],NODATA('rn_none',lambda a,b,k:''.join(track(70.5+i*23,k) for i in range(6))))
# Steps: 40 dots are the daily goal. The next dot to earn is "now"; at the goal, all are lit.
SN='floor([STEP_PERCENT] * 40 / 100)'
def sdots(done): return both('steps_d' if done else 'steps_n',lambda a,b,k:field(72,226,8,5,16,12*k,('0','39' if done else f'{SN} - 1'),('39','0') if done else (f'{SN} + 1','39'),'39' if done else SN,a,b,a if done else A0,(12 if done else 14)*k))
# The goal is never below 1000, so 0 means that the watch has not sent any step data yet.
steps=cond([('[STEP_GOAL] > 0',full('st_ok',cond([('[STEP_PERCENT] >= 100',sdots(True))],sdots(False))+cap(tmpl('goal %s%%','[STEP_PERCENT]'))))],NODATA('st_none',lambda a,b,k:draw(''.join(dline(72,226+r*16,72+112.2,226+r*16,16,12*k,'#333333' if k==1 else '#1E1E1E') for r in range(5)))))
# ---------- tap areas: the face draws these parts itself, so they need their own action. Slots bring theirs.
WEATHER='com.google.android.apps.weather/com.google.android.wearable.weather.pixel.ui.activity.WeatherActivity' # Pixel Watch; WFF has no weather shortcut
def tap(name,x,y,w,h,target): return f'<PartDraw name="tap_{name}" x="{x}" y="{y}" width="{w}" height="{h}"><Launch target="{target}"/><Rectangle x="0" y="0" width="{w}" height="{h}"><Fill color="#00000000"/></Rectangle></PartDraw>'
def ptap(name,target): return tap(name,54,206,144,130,target)
# ---------- ring layout
def brow(y,val,lab,ok,none): # built-in row
    def r_(v,l,c): return full('row',text(203,y-2,84,36,27,B_,c,'END',v,True)+text(297,y-2,92,36,22,M_,GY,'START',l,True))
    return cond([(ok,r_(tmpl('%s',val),tmpl('%s',lab),WH))],r_('--',none,GY))
WX=pick('[WEATHER.CONDITION]',['weather','clear','cloudy','fog','rain','snow','rain','snow','sunny','storm','sleet','snow','rain','mist','cloudy','windy'])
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
CHANCE=f'({LATER}) ? "chance" : ({WET})'
def brow_w(y): return brow(y,'[WEATHER.TEMPERATURE]',SOON,'[WEATHER.IS_AVAILABLE]','weather').replace('<Template>%s<Parameter expression="[WEATHER.TEMPERATURE]"/>','<Template>%s°<Parameter expression="[WEATHER.TEMPERATURE]"/>')
def brow_p(y): return brow(y,'[WEATHER.CHANCE_OF_PRECIPITATION]',CHANCE,'[WEATHER.IS_AVAILABLE]','rain').replace('<Template>%s<Parameter expression="[WEATHER.CHANCE_OF_PRECIPITATION]"/>','<Template>%s%%<Parameter expression="[WEATHER.CHANCE_OF_PRECIPITATION]"/>')
# When no rain or snow is near, the row shows something more useful: a high UV index, or today's high if the chance is 0%.
def brow_r(y):
    dry=f'[WEATHER.IS_AVAILABLE] && !{WETNOW} && !({LATER})'
    one=lambda fmt,v,l:brow(y,v,l,'[WEATHER.IS_AVAILABLE]','rain').replace(f'<Template>%s<Parameter expression="{v}"/>',f'<Template>{fmt}<Parameter expression="{v}"/>')
    return cond([(f'{dry} && [WEATHER.UV_INDEX] >= 6',one('%s','[WEATHER.UV_INDEX]','"UV"'))],cond([(f'{dry} && [WEATHER.CHANCE_OF_PRECIPITATION] == 0',one('%s°','[WEATHER.DAY_TEMPERATURE_HIGH]','"high"'))],brow_p(y)))
RR=217 # radius of the seconds ring: as wide as fits, with the 15 px second dot 3 px from the edge of the screen
# A Pixel Watch shows unread notifications as a small bar below the ring at 6 o'clock. The ring opens there (seconds 29 to 31)
# to point at it. Do Not Disturb and airplane mode cover the dot at 12 o'clock: a face can't detect those, so the ring stays whole there.
ICONS='[UNREAD_NOTIFICATION_COUNT] > 0'
gap=cond([(ICONS,draw('<Rectangle x="0" y="0" width="68" height="38"><Fill color="#000000"/></Rectangle>',194,418,68,38))])
seconds=full('seconds',draw(darc(228,228,RR,60,359.5,8,'#333333'))+draw(darc(228,228,RR,60,1,8,WH,tr('endAngle','[SECOND] * 6 + 1')))+draw(dot(228,228-RR,15,A0),attr=' pivotX="0.5" pivotY="0.5"',pre=tr('angle','[SECOND] * 6'))+gap,pre=HIDE)
ring=full('ring',seconds+date(49)+clock(98)+grp('panel',0,4,456,456,lst('panel',[('month',full('p_month',month+ptap('month','CALENDAR'))),('day',full('p_day',day+ptap('day','CALENDAR'))),('moon',full('p_moon',moon_+ptap('moon',WEATHER))),('hours',full('p_hours',hrs+ptap('hours',WEATHER))),('forecast',full('p_forecast',forecast+ptap('forecast',WEATHER))),('rain',full('p_rain',rain+ptap('rain',WEATHER))),('steps',full('p_steps',steps))]))+full('ring_rows',brow_w(210)+brow_r(245)+tap('weather',203,208,186,68,WEATHER),pre=HIDE))
# ---------- modules layout
mdate=full('m_date',cond([('[WEATHER.IS_AVAILABLE]',text(78,46,300,34,25,M_,WH,'CENTER',tmpl('%s %s %s %s°','[DAY_OF_WEEK_S]','[DAY]','[MONTH_S]','[WEATHER.TEMPERATURE]')))],text(78,46,300,34,25,M_,WH,'CENTER',DATE)),pre=HIDE)+full('m_date_dim',text(78,46,300,34,25,M_,'#8A8A8A','CENTER',DATE),' alpha="0"',SHOW)
modules=full('modules',draw('<RoundRectangle x="44" y="96" width="368" height="118" cornerRadiusX="59" cornerRadiusY="59"><Fill color="#1E1E20"/></RoundRectangle>',pre=HIDE)+mdate+clock(109)+tap('m_date',78,40,300,54,WEATHER))
# ---------- complications
TX,TI,IC='[COMPLICATION.TEXT]','[COMPLICATION.TITLE]','[COMPLICATION.MONOCHROMATIC_IMAGE]'
VAL={'SHORT_TEXT':TX,'RANGED_VALUE':f'{TX} != null ? {TX} : round([COMPLICATION.RANGED_VALUE_VALUE])','GOAL_PROGRESS':f'{TX} != null ? {TX} : round([COMPLICATION.GOAL_PROGRESS_VALUE])'}
RV,RA,RB='[COMPLICATION.RANGED_VALUE_VALUE]','[COMPLICATION.RANGED_VALUE_MIN]','[COMPLICATION.RANGED_VALUE_MAX]'
GV,GT='[COMPLICATION.GOAL_PROGRESS_VALUE]','[COMPLICATION.GOAL_PROGRESS_TARGET_VALUE]'
FR={'RANGED_VALUE':f'(clamp({RV}, {RA}, {RB}) - {RA}) / ({RB} - {RA})','GOAL_PROGRESS':f'clamp({GV}, 0, {GT}) / {GT}'}
def img(x,y,s,tint,res=IC): return f'<PartImage x="{x}" y="{y}" width="{s}" height="{s}"{f" tintColor={chr(34)}{tint}{chr(34)}" if tint else ""}><Image resource="{res}"/></PartImage>'
S=lambda e:tmpl('%s',e)
# Goal reached: the watch's own goal, or 10,000 when it does not share one. A slot's number is text, so 10,000 is told by its length:
# five digits, or six characters with a separator. "6,482" also has five, so the second character must not be a separator.
SEP2=' || '.join(f'subText({TX}, 1, 2) == "{c}"' for c in ',. ')
GOAL=f'([STEP_GOAL] > 0 && [STEP_PERCENT] >= 100) || ([STEP_GOAL] <= 0 && (textLength({TX}) >= 6 || (textLength({TX}) == 5 && !({SEP2}))))'
def crow(t_,w,split,col,word,hit=None): # value + label row, h 36
    v=VAL[t_]
    row_=lambda n,lab,c=col:grp(n,0,0,w,36,text(0,0,split-10,36,27,B_,c,'END',S(v),True)+lab)
    words=lambda n,b,c=col:row_(n,text(split,0,w-split,36,22,M_,GY,'START',b,True,True),c)
    named=cond([(hit,words('vg',word,A0))],words('vw',word)) if hit else words('vw',word)
    # A Pixel Watch sends steps and heart rate with an icon and no title. The face can't see which app fills a slot, so "Row labels" decides.
    icon_=grp('labels',0,0,w,36,lst('labels',[('words',grp('named',0,0,w,36,named)),('icons',row_('vi',img(split,7,22,GY)))]))
    return cond([(f'{TI} != null',words('vt',S(TI)))],cond([(f'{IC} != null',icon_)],text(6,0,w-6,36,27,B_,col,'START',S(v),True)))
def slot(i,name,x,y,w,h,bound,types,dflt,bodies):
    dp=f'<DefaultProviderPolicy defaultSystemProvider="{dflt[0]}" defaultSystemProviderType="{dflt[1]}"/>'
    return f'<ComplicationSlot slotId="{i}" name="{name}" displayName="slot_{name}" x="{x}" y="{y}" width="{w}" height="{h}" supportedTypes="{" ".join(types)} EMPTY">{dp}{bound}{HIDE}'+''.join(f'<Complication type="{t_}">{bodies(t_)}</Complication>' for t_ in types)+'</ComplicationSlot>'
TXT=['SHORT_TEXT','RANGED_VALUE','GOAL_PROGRESS'];IMG=['MONOCHROMATIC_IMAGE','SMALL_IMAGE']
def imgbody(t_,x,y,s,tint): return img(x,y,s,tint) if t_=='MONOCHROMATIC_IMAGE' else img(x,y,s,'','[COMPLICATION.SMALL_IMAGE]')
def layouts(r_=None,m=None,w=144,h=124): return grp('by_layout',0,0,w,h,lst('layout',[(k,b) for k,b in(('ring',r_),('modules',m)) if b]))
def s1(t_): # 144 x 124, centre x 72
    disc=draw(oval(72,66,58,A2),0,0,144,124)
    if t_ in IMG:
        return layouts(grp('if_panel',0,0,144,124,lst('panel',[('complication',grp('big_i',0,0,144,124,imgbody(t_,42,20,60,A0)))])),grp('disc',0,0,144,124,disc+imgbody(t_,46,40,52,A3)))
    v=VAL[t_]
    ln=lambda n:f'textLength({v if t_=="SHORT_TEXT" else "("+v+")"}) <= {n}'
    num=cond([(ln(2),btext(0,0,144,84,84,'big',S(v),A0,True)),(ln(3),btext(0,14,144,56,56,'big',S(v),A0,True)),(ln(5),btext(0,24,144,32,32,'big',S(v),A0,True))],text(4,18,136,48,36,B_,A0,'CENTER',S(v),True))
    lab=cond([(f'{TI} != null',text(0,88,144,34,24,M_,GY,'CENTER',S(TI),True,True)),(f'{IC} != null',img(58,94,26,GY))])
    mod=cond([(f'{IC} != null',grp('d_i',0,0,144,124,img(56,20,32,A3)+text(22,58,100,42,32,B_,A3,'CENTER',S(v),True))),(f'{TI} != null',grp('d_t',0,0,144,124,text(22,28,100,42,32,B_,A3,'CENTER',S(v),True)+text(26,70,92,28,20,M_,A3,'CENTER',S(TI),True,True)))],text(18,44,108,44,32,B_,A3,'CENTER',S(v),True))
    return layouts(grp('if_panel',0,0,144,124,lst('panel',[('complication',grp('big_n',0,5,144,119,num+lab))])),grp('disc',0,0,144,124,disc+mod))
def circ(t_): # 100 x 100
    disc=draw(oval(50,50,50,'#1E1E20'),0,0,100,100)
    if t_ in IMG: return layouts(w=100,h=100,m=grp('c_i',0,0,100,100,disc+imgbody(t_,26,26,48,WH)))
    v=VAL[t_]
    if t_=='SHORT_TEXT':
        b=cond([(f'{TI} != null',grp('c_t',0,0,100,100,text(6,18,88,36,26,B_,WH,'CENTER',S(v),True,minsize=16)+text(10,50,80,28,20,M_,'#B4B4B8','CENTER',S(TI),True,True,16))),(f'{IC} != null',grp('c_ic',0,0,100,100,img(37,16,26,'#B4B4B8')+text(6,42,88,38,26,B_,WH,'CENTER',S(v),True,minsize=16)))],text(6,31,88,38,26,B_,WH,'CENTER',S(v),True,minsize=16))
        return layouts(w=100,h=100,m=grp('c_s',0,0,100,100,disc+b))
    rg=draw(darc(50,50,42,20,359,7,'#4B4B4E'),0,0,100,100)+draw(darc(50,50,42,20,1,7,WH,tr('endAngle',f'1 + 18 * (clamp(round({FR[t_]} * 20), 1, 20) - 1)')),0,0,100,100)
    return layouts(w=100,h=100,m=grp('c_r',0,0,100,100,disc+rg+text(15,33,70,34,22,B_,WH,'CENTER',S(v),True,minsize=16)))
def bottom(t_): # 248 x 66 at 104,350. Modules draws in the top 54; Ring draws the gauge 18 lower, halfway between the rows and the seconds ring
    v=VAL[t_];pill=draw('<RoundRectangle x="0" y="0" width="248" height="54" cornerRadiusX="27" cornerRadiusY="27"><Fill color="#1E1E20"/></RoundRectangle>',0,0,248,54)
    if t_=='SHORT_TEXT':
        row=lambda c:cond([(f'{TI} != null',grp('b_t',0,0,248,54,text(20,9,112,36,26,B_,c,'END',S(v),True)+text(142,9,92,36,22,M_,GY,'START',S(TI),True,True))),(f'{IC} != null',grp('b_i',0,0,248,54,text(20,9,112,36,26,B_,c,'END',S(v),True)+img(142,15,24,GY)))],text(20,9,208,36,26,B_,c,'CENTER',S(v),True))
        return layouts(w=248,h=72,r_=grp('b_r',0,8,248,54,row(WH)),m=grp('b_m',0,0,248,54,pill+row(WH)))
    n=f'(clamp(round({FR[t_]} * 10), 1, 10) - 1)'
    # The battery sends plain "84". Add the sign to a bare whole number on a 0-100 scale that is close to the
    # battery level: the two can update at different moments.
    B='[BATTERY_PERCENT]';batt=f'{RA} == 0 && {RB} == 100 && {RV} - {B} <= 2 && {B} - {RV} <= 2 && {TX} != null'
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
    return layouts(w=248,h=72,r_=grp('g_r',0,18,248,54,g(56,10,15,10,A0,A1)+val(44,19,160,35,25,B_,WH,'CENTER',' low')),m=grp('g_m',0,0,248,54,pill+g(38,27,12,9,WH,'#4B4B4E')+val(160,9,76,36,27,B_,WH,'START','')))
box=lambda w,h,m=2:f'<BoundingRoundBox x="{m}" y="{m}" width="{w-2*m}" height="{h-2*m}" cornerRadius="10" outlinePadding="2"/>'
ov=lambda w,h:f'<BoundingOval x="0" y="0" width="{w}" height="{h}" outlinePadding="2"/>'
# Drawing is clipped to the bounds, so they must hold the whole shape (slot 1's disc reaches y 124).
# The system step provider only offers SHORT_TEXT.
slots=slot(1,'left',54,214,144,124,box(144,124,0),TXT+IMG,('HEART_RATE','SHORT_TEXT'),s1)\
 +slot(2,'bottom',104,350,248,72,'<BoundingRoundBox x="0" y="0" width="248" height="72" cornerRadius="27" outlinePadding="2"/>',['RANGED_VALUE','GOAL_PROGRESS','SHORT_TEXT'],('WATCH_BATTERY','RANGED_VALUE'),bottom)\
 +slot(3,'middle',197,230,100,100,ov(100,100),TXT+IMG,('SUNRISE_SUNSET','SHORT_TEXT'),circ)\
 +slot(4,'right',305,230,100,100,ov(100,100),['GOAL_PROGRESS','RANGED_VALUE','SHORT_TEXT']+IMG,('STEP_COUNT','SHORT_TEXT'),circ)\
 +slot(5,'lower_row',203,313,186,36,box(186,36),TXT,('HEART_RATE','SHORT_TEXT'),lambda t_:layouts(crow(t_,186,94,A0,'bpm'),w=186,h=36))\
 +slot(6,'upper_row',203,278,186,36,box(186,36),TXT,('STEP_COUNT','SHORT_TEXT'),lambda t_:layouts(crow(t_,186,94,WH,'steps',GOAL if t_=='SHORT_TEXT' else '[STEP_GOAL] > 0 && [STEP_PERCENT] >= 100'),w=186,h=36))
# ---------- settings
TH=[('red','Red','#FF3B30 #4A1A17 #D6281F #FFFFFF'),('amber','Amber','#FFB020 #4A3508 #FFB020 #000000'),('green','Green','#4BE38A #123F26 #4BE38A #000000'),('blue','Blue','#5AB0FF #16324D #5AB0FF #000000'),('white','White','#F4F4F4 #4A4A4A #F4F4F4 #000000')]
strings={'app_name':'Dots','set_colour':'Colour','set_layout':'Layout','set_panel':'Panel','set_labels':'Row labels','labels_words':'Words','labels_icons':'Icons','layout_ring':'Ring','layout_modules':'Modules','preset_everyday':'Everyday','preset_widgets':'Widgets',
 'slot_left':'Left','slot_bottom':'Bottom','slot_middle':'Middle','slot_right':'Right','slot_lower_row':'Lower row','slot_upper_row':'Upper row'}
conf='<ColorConfiguration id="accent" displayName="set_colour" defaultValue="red">'
for i,n,c in TH: strings['colour_'+i]=n;conf+=f'<ColorOption id="{i}" displayName="colour_{i}" colors="{c}"/>'
# Only one setting may list complicationSlotIds: Wear OS 7 rejects the whole face if Layout and Panel both do.
conf+='</ColorConfiguration><ListConfiguration id="layout" displayName="set_layout" defaultValue="ring"><ListOption id="ring" displayName="layout_ring" icon="icon_ring" childSettingIds="panel labels" complicationSlotIds="1 2 5 6"/><ListOption id="modules" displayName="layout_modules" icon="icon_modules" complicationSlotIds="1 2 3 4"/></ListConfiguration>'
conf+='<ListConfiguration id="panel" displayName="set_panel" defaultValue="forecast">'
for q in PN:
    k=q.lower();strings['panel_'+k]=q;conf+=f'<ListOption id="{k}" displayName="panel_{k}" icon="icon_panel_{k}"/>'
conf+='</ListConfiguration><ListConfiguration id="labels" displayName="set_labels" defaultValue="words"><ListOption id="words" displayName="labels_words"/><ListOption id="icons" displayName="labels_icons"/></ListConfiguration><Flavors defaultValue="everyday">'
for f,l in(('everyday','ring'),('widgets','modules')): conf+=f'<Flavor id="{f}" displayName="preset_{f}" icon="icon_{l}"><Configuration id="accent" optionId="red"/><Configuration id="layout" optionId="{l}"/><Configuration id="panel" optionId="forecast"/><Configuration id="labels" optionId="words"/></Flavor>'
conf+='</Flavors>'
def icon(n,svg,s): cairosvg.svg2png(svg.replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" ').encode(),write_to=f'{RES}/drawable-nodpi/{n}.png',output_width=s,output_height=s)
icon('icon_ring',mini('Ring',456,p='Forecast'),200);icon('icon_modules',mini('Modules',456),200);icon('preview',mini('Ring',456,p='Forecast'),456)
for q in PN: icon('icon_panel_'+q.lower(),mini('Ring',456,p=q),200)
xml='<?xml version="1.0" encoding="UTF-8"?>\n<WatchFace width="456" height="456" clipShape="CIRCLE">\n<Metadata key="CLOCK_TYPE" value="DIGITAL"/>\n<Metadata key="PREVIEW_TIME" value="11:24:38"/>\n<UserConfigurations>'+conf+'</UserConfigurations>\n<BitmapFonts>\n'+''.join(fonts)+'</BitmapFonts>\n<Scene backgroundColor="#ff000000">'+lst('layout',[('ring',ring),('modules',modules)])+slots+'</Scene>\n</WatchFace>\n'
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
print(len(xml),'chars;',len(os.listdir(RES+'/drawable-nodpi')),'images')
