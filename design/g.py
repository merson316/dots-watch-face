import json,math,re
P=HERE+'/out/'
def t(x,y,w,s,z,c='#ffffff',wt=600,a='left',e=''):
    return f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w}px; text-align: {a}; font-size: {z}px; line-height: {round(z*1.2)}px; font-weight: {wt}; color: {c}; white-space: nowrap{"; "+e if e else ""}">{s}</div>'
def r(x,y,w,h,c,rad=0): return f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; background: {c}; border-radius: {rad}px"></div>'
def page(f,title,font,css,body,bg='#000000'):
    open(P+f+'.dc.html','w').write(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family={css}&amp;display=swap">
<style>
body{{margin:0}}
</style>
</helmet>
<div style="position: relative; width: 456px; height: 456px; overflow: hidden; background: {bg}; color: #ffffff; font-family: {font}">
{chr(10).join(body)}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":456,"height":456}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
''')
C='center';R='right'
# 1 AOD
page('OrbitAOD','Orbit, always-on','Sora, sans-serif','Sora:wght@300;400;600',[
 t(98,112,260,'Fri 25 Dec',26,'#8d959c',400,C),t(48,150,360,'11:24',124,'#c9d0d6',300,C,'letter-spacing: -5px'),t(78,290,300,'7° Cloudy',26,'#8d959c',400,C)])
# 2 Bento
F=('Outfit, sans-serif','Outfit:wght@300;400;500;600;700')
page('Bento','Bento',*F,[
 r(0,0,224,112,'#17365c',18),r(232,0,224,112,'#541f3c',18),r(0,120,456,184,'#d8ccff',18),
 r(0,312,148,144,'#5c1f1b',18),r(156,312,144,144,'#12442f',18),r(308,312,148,144,'#4c3d08',18),
 t(90,30,120,'7°',42,'#cfe6ff',600,R),t(90,76,120,'Cloudy',22,'#cfe6ff',500,R),
 t(246,30,120,'25',42,'#ffd0e2',600),t(246,76,120,'Friday',22,'#ffd0e2',500),
 t(0,110,456,'11:24',168,'#1f1147',600,C,'letter-spacing: -6px'),
 t(40,322,100,'68',42,'#ffcdc7',600,R),t(40,368,100,'bpm',22,'#ffcdc7',500,R),
 t(156,322,144,'6,482',42,'#b4f5d3',600,C),t(156,368,144,'steps',22,'#b4f5d3',500,C),
 r(178,406,100,10,'#0b2a1d',5),r(178,406,65,10,'#4be3a8',5),
 t(318,322,100,'84%',42,'#ffe58a',600),t(318,368,100,'battery',22,'#ffe58a',500)])
page('BentoAOD','Bento, always-on',*F,[
 t(90,76,120,'7°',22,'#8fa3b8',400,R),t(246,76,120,'Fri 25',22,'#b08a9a',400),
 t(0,110,456,'11:24',168,'#b9addf',300,C,'letter-spacing: -6px'),t(156,322,144,'84%',22,'#a39660',400,C)])
# 3 Stack
F=('Archivo, sans-serif; font-stretch: 62%','Archivo:wdth,wght@62..125,300..900')
B=[t(56,24,214,'11',212,'#ffffff',800,R,'letter-spacing: -2px'),t(56,190,214,'24',212,'#ff5b3a',800,R,'letter-spacing: -2px')]
for i,(v,l) in enumerate([('Fri 25','December'),('7°','Cloudy'),('6,482','steps'),('68','bpm'),('84%','battery')]):
    B+=[t(290,84+i*60,140,v,34,'#ffffff',800),t(290,117+i*60,140,l,22,'#ff9a83',700)]
page('Stack','Stack',*F,B)
page('StackAOD','Stack, always-on',*F,[t(56,24,214,'11',212,'#bdbdbd',300,R),t(56,190,214,'24',212,'#c9543b',300,R),t(290,204,140,'Fri 25',34,'#9a9a9a',700)])
# 4 Terminal
F=("'JetBrains Mono', monospace",'JetBrains+Mono:wght@300;400;600;700')
B=[t(78,58,300,'~ $ status',23,'#8b95a7',400,C),t(38,84,380,'11:24',100,'#f2f5f9',700,C,'letter-spacing: -4px'),t(78,196,300,'2026-12-25 fri',23,'#8b95a7',400,C)]
for i,(k,v,p,c) in enumerate([('stp','6482',6,'#7dffa0'),('bpm','68',4,'#ff8f8f'),('bat','84%',8,'#ffd866'),('rain','30%',3,'#78c8ff'),]):
    y=238+i*36
    B.append(t(62,y,70,k,23,'#8b95a7',400))
    B+=[r(134+j*17,y+4,12,20,c if j<p else '#252a33',2) for j in range(10)]
    B.append(t(312,y,84,v,23,c,700,R))
B+=[t(108,386,240,'7°C cloudy',23,'#c3cad6',400,C)]
page('Terminal','Terminal',*F,B)
page('TerminalAOD','Terminal, always-on',*F,[t(38,84,380,'11:24',100,'#a9d9b6',300,C,'letter-spacing: -4px'),t(78,196,300,'2026-12-25 fri',23,'#7d8696',400,C),t(78,238,300,'bat 84%',23,'#7d8696',400,C)])
# 5 Halves
F=('Archivo, sans-serif','Archivo:wdth,wght@100,300..900')
page('Halves','Halves',*F,[r(0,0,456,242,'#d6ff3d'),
 t(98,46,260,'Fri 25 Dec',28,'#141a00',700,C),t(0,82,456,'11:24',146,'#141a00',800,C,'letter-spacing: -8px'),
 t(24,262,134,'7°',42,'#ffffff',700,C),t(24,312,134,'Cloudy',22,'#b9c0a8',500,C),
 t(158,262,140,'6,482',42,'#ffffff',700,C),t(158,312,140,'steps',22,'#b9c0a8',500,C),
 t(298,262,134,'68',42,'#ffffff',700,C),t(298,312,134,'bpm',22,'#b9c0a8',500,C),
 r(157,268,2,66,'#3a4028'),r(297,268,2,66,'#3a4028'),
 r(118,358,220,14,'#2c3118',7),r(118,358,185,14,'#d6ff3d',7),t(118,382,220,'84% battery',22,'#ffffff',500,C)])
page('HalvesAOD','Halves, always-on',*F,[t(98,46,260,'Fri 25 Dec',28,'#87935a',400,C),t(0,82,456,'11:24',146,'#b3cc55',300,C,'letter-spacing: -8px'),r(118,241,220,2,'#5b6632')])
# 6 Cockpit
F=('Archivo, sans-serif; font-stretch: 62%','Archivo:wdth,wght@62..125,300..900')
def ticks(n,on,off):
    s='<svg width="456" height="456" viewBox="0 0 456 456" style="position: absolute; left: 0; top: 0" role="img" aria-label="Seconds ring">'
    for i in range(60):
        a=math.radians(i*6);ri=200 if i%5==0 else 208
        p=[228+q*f for q,f in((ri,math.sin(a)),(ri,-math.cos(a)),(222,math.sin(a)),(222,-math.cos(a)))]
        s+='<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%d"></line>'%(*p,on if i<=n else off,6 if i%5==0 else 4)
    return s+'</svg>'
A='#ffb02e';G='#a8a193'
B=[ticks(38,A,'#3b3222'),t(128,42,200,'Fri 25 Dec',27,A,600,C),
 t(76,82,148,'Steps',23,G,500,C),t(76,106,148,'6,482',44,'#fff',600,C),t(232,82,148,'Heart',23,G,500,C),t(232,106,148,'68',44,'#fff',600,C),r(227,90,2,62,'#4a4130'),
 r(44,166,368,2,'#4a4130'),t(50,158,284,'11:24',142,'#ffffff',700,C,'letter-spacing: -2px'),t(334,196,76,'38',58,A,600,C),r(44,300,368,2,'#4a4130')]
for x,l,v in((62,'Temp','7°'),(173,'Rain','30%'),(284,'UV','1')): B+=[t(x,304,110,l,23,G,500,C),t(x,326,110,v,40,'#fff',600,C)]
B+=[r(141+j*14,382,10,14,A if j<8 else '#3b3222',1) for j in range(8+2)]+[t(284,373,60,'84%',25,A,600)]
page('Cockpit','Cockpit',*F,B)
page('CockpitAOD','Cockpit, always-on',*F,[t(128,108,200,'Fri 25 Dec',27,'#a37a35',500,C),t(50,158,356,'11:24',142,'#d0c8b8',300,C),t(128,318,200,'84%',27,'#8f887b',500,C)])
# 7 Forecast
F=('Figtree, sans-serif','Figtree:wght@300;400;500;600;700;800')
B=[t(128,34,200,'Fri 25 Dec',24,'#a9bdd4',600,C),t(48,54,360,'11:24',112,'#ffffff',700,C,'letter-spacing: -4px'),t(58,178,340,'7° Cloudy, 30% rain',25,'#ffffff',600,C)]
cols={8:'#ffb45e',7:'#ffd08f',6:'#c9d6e6',5:'#8fc1f5',4:'#5a9ff0'}
for i,v in enumerate([7,8,8,7,6,5,4]):
    x=46+i*53;h=v*9+4;b=330
    B+=[r(x+4,b-h,38,h,cols[v],10),t(x-4,b-h-28,54,f'{v}°',22,'#fff',600,C),t(x-4,336,54,str(12+i),22,'#a9bdd4',500,C)]
B+=[t(68,374,156,'6,482 steps',23,'#8be8bd',600,R),t(242,374,140,'68 bpm',23,'#ff9d94',600),t(128,404,200,'84% battery',23,'#ffe08a',600,C)]
page('Forecast','Forecast',*F,B)
page('ForecastAOD','Forecast, always-on',*F,[t(128,34,200,'Fri 25 Dec',24,'#7f8ea0',400,C),t(48,54,360,'11:24',112,'#bccbdc',300,C,'letter-spacing: -4px'),t(58,178,340,'7° Cloudy',25,'#7f8ea0',400,C)]+[r(46+i*53+4,328-v*9,38,3,'#5d7896') for i,v in enumerate([7,8,8,7,6,5,4])])
# 8 Dots
F=('Doto, monospace','Doto:wght@400;700;900')
def dots(x,y,cn,rn,n,c,o,g=15,d=10): return '<svg width="%d" height="%d" style="position: absolute; left: %dpx; top: %dpx" role="img" aria-label="Step progress, 65 percent">'%(cn*g,rn*g,x,y)+''.join(f'<circle cx="{(i%cn)*g+d/2+1}" cy="{(i//cn)*g+d/2+1}" r="{d/2}" fill="{c if i<n else o}"></circle>' for i in range(cn*rn))+'</svg>'
W='#f4f4f4';K='#ff3b30';M="font-family: 'JetBrains Mono', monospace"
F=('Doto, monospace','Doto:wght@400;700;900&amp;family=JetBrains+Mono:wght@400;500;700')
B=[t(108,50,240,'Fri 25 Dec',26,W,700,C,M),t(28,86,400,'11:24',136,W,900,C,'letter-spacing: -6px'),dots(54,262,11,5,36,W,'#333333'),t(54,340,165,'6,482',30,W,700,C,M),dots(155,396,10,1,8,K,'#4a1a17')]
for i,(v,l,c) in enumerate((('7°','temp',W),('68','bpm',K),('84%','batt',W))): B+=[t(236,256+i*42,76,v,32,c,700,R,M),t(324,262+i*42,80,l,24,'#a8a8a8',500,'left',M)]
page('Dots','Dots',*F,B)
page('DotsAOD','Dots, always-on',*F,[t(108,50,240,'Fri 25 Dec',26,'#8a8a8a',400,C,M),t(28,86,400,'11:24',136,'#c4c4c4',700,C,'letter-spacing: -6px'),dots(155,274,10,1,8,'#a83a33','#331412')])
b={};o=[]
for i,n in enumerate(['Orbit','Bento','Stack','Terminal','Halves','Cockpit','Forecast','Dots']):
    x=(i%4)*536;y=(i//4)*1192
    for f,yy,s in((('Main' if i==0 else n),y,''),(n+'AOD',y+536,', always-on')):
        f+='.dc.html';o.append(f);b[f]=dict(x=x,y=yy,w=456,h=456,radius=228,title=f'{i+1} {n}{s}')
j=json.load(open(P+'canvas.json'));j['boards']=b;j['order']=o;json.dump(j,open(P+'canvas.json','w'))
print(json.dumps([{"as":"project/"+f,"path":P+f} for f in o[1:]+['canvas.json']]))
