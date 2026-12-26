"""Small WFF renderer for checking geometry and expressions (not Google's renderer)."""
import os,re,math,calendar,datetime,tempfile
from lxml import etree
HERE=os.path.dirname(os.path.abspath(__file__))
# Use the fonts in design/fonts, whatever is installed on the system. Must be set before cairo loads.
for f in('Bold','Medium'): assert os.path.exists(f'{HERE}/fonts/JetBrainsMono-{f}.ttf'),'design/fonts is not complete'
_fc=tempfile.NamedTemporaryFile('w',suffix='.conf',delete=False);_fc.write(f'<?xml version="1.0"?><!DOCTYPE fontconfig SYSTEM "fonts.dtd"><fontconfig><dir>{HERE}/fonts</dir><cachedir>{tempfile.gettempdir()}/dots-fontcache</cachedir></fontconfig>');_fc.close()
os.environ['FONTCONFIG_FILE']=_fc.name
import cairocffi as C
RES=os.path.dirname(HERE)+'/watchface/src/main/res'
TOK=re.compile(r'\s*(\[[^\]]+\]|\d+\.?\d*|"[^"]*"|[A-Za-z_]\w*|&&|\|\||[=!<>]=|[-+*/%()<>?:,!])')
class P:
    def __init__(s,e,env): s.t=TOK.findall(e);assert re.sub(r'\s','',''.join(s.t))==re.sub(r'\s','',e),e;s.i=0;s.v=env
    def pk(s): return s.t[s.i] if s.i<len(s.t) else None
    def nx(s): s.i+=1;return s.t[s.i-1]
    def run(s): r=s.tern();assert s.pk() is None,s.t[s.i:];return r
    def tern(s):
        c=s.bin(0)
        if s.pk()=='?': s.nx();a=s.tern();assert s.nx()==':';b=s.tern();return a if c else b
        return c
    L=[['||'],['&&'],['==','!='],['<','>','<=','>='],['+','-'],['*','/','%']]
    def bin(s,l):
        if l==6: return s.un()
        a=s.bin(l+1)
        while s.pk() in s.L[l]:
            o=s.nx();b=s.bin(l+1)
            if o in('+','-','*','/','%'):
                if a is None or b is None: a=0;continue
            a={'||':lambda:bool(a or b),'&&':lambda:bool(a and b),'==':lambda:a==b,'!=':lambda:a!=b,'<':lambda:a<b,'>':lambda:a>b,'<=':lambda:a<=b,'>=':lambda:a>=b,'+':lambda:a+b,'-':lambda:a-b,'*':lambda:a*b,'/':lambda:a/b,'%':lambda:math.fmod(a,b)}[o]()
        return a
    def un(s):
        x=s.nx()
        if x=='-': return -s.un()
        if x=='!': return not s.un()
        if x=='(': r=s.tern();assert s.nx()==')';return r
        if x[0]=='[': return s.v(x[1:-1])
        if x[0]=='"': return x[1:-1]
        if x[0].isdigit(): return float(x) if '.' in x else int(x)
        if x=='null': return None
        assert s.nx()=='(';a=[s.tern()]
        while s.pk()==',': s.nx();a.append(s.tern())
        assert s.nx()==')'
        return {'sin':math.sin,'cos':math.cos,'rad':math.radians,'round':lambda a:int(math.floor(a+.5)),'floor':lambda a:int(math.floor(a)),'clamp':lambda v,l,h:max(l,min(h,v)),'textLength':lambda a:len(str(a)),'subText':lambda a,i,j:str(a)[i:j]}[x](*a)
class R:
    def __init__(s,xml,now,cfg,comp,ambient=False,wx=True,h24=True,moon=16,temps=(7,8,8,7,6,5,4,4,3),unread=0,charging=False,battery=84,steps=65,days=((2,8,2,30),(1,6,12,40),(-1,4,11,70),(3,9,8,90),(5,11,9,60),(4,8,1,0)),hourly=(2,2,2,2,2,2,2,2),chance=30,uv=1):
        s.t=etree.parse(xml).getroot();s.cfg=cfg={'labels':'words',**cfg};s.comp=comp;s.amb=ambient;s.cur=None;s.now=now
        moond={0:0,7:2,14:4,21:6}.get(moon,1 if moon<7 else 3 if moon<14 else 5 if moon<21 else 7)
        s.e=dict(UNREAD_NOTIFICATION_COUNT=unread,BATTERY_CHARGING_STATUS=charging,BATTERY_PERCENT=battery,DAY=now.day,DAY_OF_WEEK=now.isoweekday()%7+1,DAYS_IN_MONTH=calendar.monthrange(now.year,now.month)[1],WEEK_IN_YEAR=(now.timetuple().tm_yday-1)//7+1,HOUR_0_23=now.hour,MINUTE=now.minute,SECOND=now.second,DAY_OF_WEEK_S=now.strftime('%a'),MONTH_S=now.strftime('%b'),IS_24_HOUR_MODE=h24,MOON_PHASE_POSITION=moon,MOON_PHASE_TYPE=moond)
        s.e.update({'WEATHER.IS_AVAILABLE':wx,'WEATHER.TEMPERATURE':temps[0],'WEATHER.CONDITION':2,'WEATHER.CHANCE_OF_PRECIPITATION':chance,'WEATHER.UV_INDEX':uv})
        s.e.update({'STEP_PERCENT':steps or 0,'STEP_GOAL':0 if steps is None else 10000,'WEATHER.CONDITION':days[0][2],'WEATHER.DAY_TEMPERATURE_LOW':days[0][0],'WEATHER.DAY_TEMPERATURE_HIGH':days[0][1]})
        for i in range(1,6):
            g=f'WEATHER.DAYS.{i}.';s.e[g+'IS_AVAILABLE']=ok=wx and i<len(days)
            s.e.update({g+a:days[i][j] if ok else None for j,a in enumerate(('TEMPERATURE_LOW','TEMPERATURE_HIGH','CONDITION_DAY','CHANCE_OF_PRECIPITATION'))})
        s.e.update(YEAR=now.year,DAY_OF_YEAR=now.timetuple().tm_yday);s.e['WEATHER.IS_DAY']=7<=now.hour<18;s.e.update(HOUR_0_23_Z=f'{now.hour:02d}',HOUR_1_12=now.hour%12 or 12,MINUTE_Z=f'{now.minute:02d}')
        for i in range(1,9): ok=wx and i<len(temps) and i<=len(hourly);s.e[f'WEATHER.HOURS.{i}.IS_AVAILABLE']=ok;s.e[f'WEATHER.HOURS.{i}.TEMPERATURE']=temps[i] if ok else None;s.e[f'WEATHER.HOURS.{i}.IS_DAY']=7<=(now.hour+i)%24<18;s.e[f'WEATHER.HOURS.{i}.CONDITION']=hourly[i-1] if ok else None
        s.col={o.get('id'):o.get('colors').split() for o in s.t.iter('ColorOption')}
        s.bf={f.get('name'):{c.get('name'):c for c in f} for f in s.t.find('BitmapFonts')}
        s.slots=set();allr=set()
        for lc in s.t.find('UserConfigurations').findall('ListConfiguration'):
            for o in lc:
                ids=(o.get('complicationSlotIds') or '').split();allr|=set(ids)
                if cfg[lc.get('id')]==o.get('id') and (lc.get('id')!='panel' or cfg['layout']=='ring'): s.slots|=set(ids)
        s.sf=C.ImageSurface(C.FORMAT_ARGB32,456,456);s.c=C.Context(s.sf);s.c.set_source_rgb(0,0,0);s.c.paint()
        s.overflow=[]
        for ch in s.t.find('Scene'): s.node(ch,1.0,None)
    def var(s,n):
        if n.startswith('CONFIGURATION.'): k=n.split('.');return s.col[s.cfg['accent']][int(k[2])]
        if n.startswith('COMPLICATION.'): return s.cur.get(n[13:])
        return s.e[n]
    def ev(s,e): return P(e,s.var).run()
    def color(s,v): 
        if v.startswith('['): v=s.var(v[1:-1])
        v=v[-6:];return [int(v[i:i+2],16)/255 for i in(0,2,4)]
    def at(s,n):
        a=dict(n.attrib)
        for x in n.findall('Transform'): a[x.get('target')]=s.ev(x.get('value'))
        for x in n.findall('Variant'):
            if s.amb: a[x.get('target')]=float(x.get('value')) if x.getparent() is n and not n.findall('Transform') or x.get('target')!='alpha' else a.get('alpha',255)*float(x.get('value'))/255
        return a
    def node(s,n,al,tint):
        g=n.tag
        if g in('Variant','Transform','DefaultProviderPolicy','Expressions') or g.startswith('Bounding'): return
        c=s.c
        if g=='ListConfiguration':
            for o in n:
                if o.get('id')==s.cfg[n.get('id')]: [s.node(k,al,tint) for k in o]
            return
        if g=='Condition':
            ex={e.get('name'):e.text for e in n.find('Expressions')}
            for k in n.findall('Compare'):
                if s.ev(ex[k.get('expression')].strip()): [s.node(q,al,tint) for q in k];return
            d=n.find('Default');[s.node(q,al,tint) for q in (d if d is not None else [])];return
        a=s.at(n);al*=float(a.get('alpha',255))/255
        if g=='ComplicationSlot':
            if a['slotId'] not in s.slots or a['slotId'] not in s.comp: return
            ty,s.cur=s.comp[a['slotId']];assert ty in a['supportedTypes'].split(),(a['slotId'],ty)
        if al<=0: return
        x,y,w,h=(float(a[k]) for k in('x','y','width','height'))
        c.save();c.translate(x,y)
        if a.get('angle'): c.translate(w/2,h/2);c.rotate(math.radians(float(a['angle'])));c.translate(-w/2,-h/2)
        c.rectangle(0,0,w,h);c.clip();tint=a.get('tintColor',tint)
        if g=='ComplicationSlot': [s.node(k,al,tint) for q in n.findall('Complication') if q.get('type')==ty for k in q]
        elif g=='Group': [s.node(k,al,tint) for k in n]
        elif g=='PartDraw': [s.shape(k,al,tint) for k in n if k.tag not in('Variant','Transform')]
        elif g=='PartImage':
            res=n.find('Image').get('resource')
            if res[0]!='[': c.set_source_surface(C.ImageSurface.create_from_png(f'{RES}/drawable-nodpi/{res}.png'),0,0);c.paint_with_alpha(al);c.restore();return
            c.set_source_rgba(*s.color(tint or '#FFFFFF'),al);c.set_line_width(2);c.arc(w/2,h/2,w/2-2,0,7);c.stroke();c.move_to(w/2,h/2);c.line_to(w/2,h*.25);c.stroke()
        elif g=='PartText': s.text(n.find('Text'),w,h,al,tint)
        elif g=='DigitalClock':
            for q in n.findall('TimeText'):
                hr=s.now.hour if q.get('hourFormat')=='24' else (s.now.hour%12 or 12)
                st=(f'{hr:02d}' if q.get('format').startswith('hh') else str(hr))+f':{s.now.minute:02d}';b=q.find('BitmapFont');s.bitmap(b.get('family'),float(b.get('size')),st,float(q.get('width')),float(q.get('height')),al,tint)
        else: raise Exception(g)
        c.restore()
    def shape(s,n,al,tint):
        c=s.c;a=s.at(n);f=n.find('Fill');k=n.find('Stroke');F=lambda q:float(a[q]);c.new_path()
        if n.tag=='Ellipse': c.save();c.translate(F('x')+F('width')/2,F('y')+F('height')/2);c.scale(F('width')/2,F('height')/2);c.arc(0,0,1,0,2*math.pi);c.restore()
        elif n.tag=='Rectangle':
            if f.get('color')=='#00000000': return # tap areas
            c.rectangle(F('x'),F('y'),F('width'),F('height'))
        elif n.tag=='RoundRectangle':
            x,y,w,h,r_=F('x'),F('y'),F('width'),F('height'),F('cornerRadiusX')
            for cx,cy,st in((x+w-r_,y+r_,-90),(x+w-r_,y+h-r_,0),(x+r_,y+h-r_,90),(x+r_,y+r_,180)): c.arc(cx,cy,r_,math.radians(st),math.radians(st+90))
            c.close_path()
        elif n.tag=='Line': c.move_to(F('startX'),F('startY'));c.line_to(F('endX'),F('endY'))
        elif n.tag=='Arc': c.arc(F('centerX'),F('centerY'),F('width')/2,math.radians(F('startAngle')-90),math.radians(F('endAngle')-90))
        if f is not None: c.set_source_rgba(*s.color(tint or f.get('color')),al);c.fill()
        if k is not None:
            c.set_source_rgba(*s.color(tint or k.get('color')),al);c.set_line_width(float(k.get('thickness')));c.set_line_cap(C.LINE_CAP_ROUND);d=[float(q) for q in k.get('dashIntervals').split()];c.set_dash(d);c.stroke();c.set_dash([])
    def string(s,n):
        if n.tag=='Upper': return ''.join([n.text or '']+[s.string(k) for k in n]).upper()
        if n.tag=='Lower': return ''.join([n.text or '']+[s.string(k) for k in n]).lower()
        if n.tag=='Template': return (n.text or '')%tuple(s.ev(p.get('expression')) for p in n)
        return (n.text or '').strip()+''.join(s.string(k) for k in n)
    def bitmap(s,fam,size,st,w,h,al,tint,align='CENTER'):
        b=s.bf[fam];items=[b[st]] if st in b else [b[ch] for ch in st if ch in b];k=size/float(items[0].get('height'));tw=sum(float(i.get('width')) for i in items)*k;x=0 if align=='START' else (w-tw)/2
        if tw>w+.5: s.overflow.append((st,tw,w))
        for i in items:
            im=C.ImageSurface.create_from_png(f'{RES}/drawable-nodpi/{i.get("resource")}.png');s.c.save();s.c.translate(x,(h-size)/2);s.c.scale(k,k)
            if tint: s.c.set_source_rgba(*s.color(tint),al);s.c.mask_surface(im,0,0)
            else: s.c.set_source_surface(im,0,0);s.c.paint_with_alpha(al)
            s.c.restore();x+=float(i.get('width'))*k
    def text(s,t,w,h,al,tint):
        b=t.find('BitmapFont')
        if b is not None: return s.bitmap(b.get('family'),float(b.get('size')),s.string(b),w,h,al,tint,t.get('align'))
        f=t.find('Font');st=s.string(f);c=s.c;z=float(f.get('size'));mn=float(f.get('minSize'));c.select_font_face('JetBrains Mono' if 'bold' in f.get('family') else 'JetBrains Mono Medium',0,1 if 'bold' in f.get('family') else 0)
        while True:
            c.set_font_size(z);adv=c.text_extents(st)[4];hh=1.32*z
            if (adv<=w and hh<=h+.6) or t.get('isAutoSize')!='TRUE' or z<=mn: break
            z-=.5
        if adv>w+.5:
            s.overflow.append((st,round(adv),w))
            while c.text_extents(st+'…')[4]>w: st=st[:-1]
            st+='…';adv=c.text_extents(st)[4]
        if hh>h+2: s.overflow.append(('tall',st,z,h))
        x={'START':0,'CENTER':(w-adv)/2,'END':w-adv}[t.get('align')];c.move_to(x,h/2-hh/2+1.02*z);c.set_source_rgba(*s.color(tint or f.get('color')),al);c.show_text(st)
X=RES+'/raw/watchface.xml'
DEF={'1':('SHORT_TEXT',dict(TEXT='68',TITLE='bpm')),'2':('RANGED_VALUE',dict(TEXT='84%',RANGED_VALUE_VALUE=84,RANGED_VALUE_MIN=0,RANGED_VALUE_MAX=100)),'3':('SHORT_TEXT',dict(TEXT='15:54',TITLE='Sunset')),'4':('GOAL_PROGRESS',dict(TEXT='6482',MONOCHROMATIC_IMAGE='i',GOAL_PROGRESS_VALUE=6482,GOAL_PROGRESS_TARGET_VALUE=10000)),'5':('SHORT_TEXT',dict(TEXT='68',MONOCHROMATIC_IMAGE='i')),'6':('SHORT_TEXT',dict(TEXT='6482',MONOCHROMATIC_IMAGE='i')),'7':('SHORT_TEXT',dict(TEXT='6482',MONOCHROMATIC_IMAGE='i')),'8':('SHORT_TEXT',dict(TEXT='68',MONOCHROMATIC_IMAGE='i'))}
def sheet(cases,out,cols=4):
    s=C.ImageSurface(C.FORMAT_ARGB32,cols*470,((len(cases)-1)//cols+1)*470);c=C.Context(s);c.set_source_rgb(.35,.35,.35);c.paint()
    for i,(nm,k) in enumerate(cases):
        r=R(X,**k);c.save();c.translate(i%cols*470+7,i//cols*470+7);c.arc(228,228,228,0,7);c.clip();c.set_source_surface(r.sf,0,0);c.paint();c.restore()
        if r.overflow: print(nm,r.overflow)
    s.write_to_png(out)
