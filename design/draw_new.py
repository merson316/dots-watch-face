"""Matrix, Giant and Hourly: normal, always-on and edge cases."""
from sim import *
D_=datetime.datetime;n=D_(2026,12,25,11,24,38);H=(4,4,2,8,1,1,2,9);ST=lambda t,ti=None,ic='i':('SHORT_TEXT',dict(TEXT=t,TITLE=ti,MONOCHROMATIC_IMAGE=ic))
low=('RANGED_VALUE',dict(TEXT='9',RANGED_VALUE_VALUE=9,RANGED_VALUE_MIN=0,RANGED_VALUE_MAX=100));full_=('RANGED_VALUE',dict(TEXT='100',RANGED_VALUE_VALUE=100,RANGED_VALUE_MIN=0,RANGED_VALUE_MAX=100))
k=[]
for l in('matrix','giant','hourly'):
    c=dict(accent='red',layout=l,panel='forecast')
    k+=[(l,dict(now=n,cfg=c,comp=DEF,hourly=H)),(l+' always-on',dict(now=n,cfg=c,comp=DEF,hourly=H,ambient=True)),
    (l+' wide',dict(now=D_(2026,9,30,20,58,1),cfg={**c,'accent':'blue'},comp={**DEF,'2':full_,**{i:ST('12482') for i in '47'},**{i:ST('142') for i in '158'}},battery=100,hourly=H,steps=100,temps=(-12,-11,-9,-5,-2,0,1,1,2),days=((-12,2,5,90),)*6)),
    (l+' 12h low',dict(now=D_(2026,8,2,21,5,1),cfg={**c,'accent':'green'},comp={**DEF,'2':low},battery=9,h24=False,hourly=(2,2,2),chance=0)),
    (l+' text',dict(now=n,cfg={**c,'labels':'icons'},comp={**{i:ST('Team sync','14:00') for i in '134578'},'2':ST('Dentist 3pm','Next')},wx=False)),
    (l+' empty',dict(now=n,cfg=c,comp={},wx=False))]
sheet(k,'new_layouts.png',6)
