from sim import *
D_=datetime.datetime
c=lambda l='ring',p='month',a='red':dict(accent=a,layout=l,panel=p)
def comp(**k): d=dict(DEF);d.update({q[1:]:v for q,v in k.items()});return d
n=D_(2026,12,25,11,24,38)
ST=lambda t,ti=None,ic=None:('SHORT_TEXT',dict(TEXT=t,TITLE=ti,MONOCHROMATIC_IMAGE=ic))
k=[('feb1 00:05 s0',dict(now=D_(2027,2,1,0,5,0),cfg=c(),comp=DEF)),('aug31 s59',dict(now=D_(2026,8,31,23,59,59),cfg=c(a='amber'),comp=DEF)),
('12h 9:05',dict(now=D_(2026,8,2,9,5,1),cfg=c(a='green'),comp=DEF,h24=False)),('day midnight',dict(now=D_(2026,1,1,0,30,5),cfg=c(p='day',a='blue'),comp=DEF)),('day 23',dict(now=D_(2026,1,31,23,30,5),cfg=c(p='day',a='white'),comp=DEF)),
('nowx hours',dict(now=n,cfg=c(p='hours'),comp=DEF,wx=False)),('flat hours',dict(now=n,cfg=c(p='hours'),comp=DEF,temps=(-12,-12,-12,-12,-12,-12))),('warming',dict(now=n,cfg=c(p='hours'),comp=DEF,temps=(2,3,5,8,11,12))),
('142',dict(now=n,cfg=c(p='complication'),comp=comp(_1=ST('142','bpm'),_5=ST('142',None,'i')))),('6482',dict(now=n,cfg=c(p='complication'),comp=comp(_1=ST('6,482','Steps'),_6=ST('Dentist 3pm'),_2=('SHORT_TEXT',dict(TEXT='84%',TITLE='Battery'))))),
('text',dict(now=n,cfg=c(p='complication'),comp=comp(_1=ST('Team sync','14:00'),_6=ST('Extraordinarily long text','Untitled event'),_5=ST('--','bpm'),_2=('RANGED_VALUE',dict(RANGED_VALUE_VALUE=0,RANGED_VALUE_MIN=0,RANGED_VALUE_MAX=100))))),
('new moon',dict(now=n,cfg=c(p='moon'),comp=DEF,moon=0)),('moon4',dict(now=n,cfg=c(p='moon'),comp={},moon=4)),('moon28',dict(now=n,cfg=c(p='moon'),comp=DEF,moon=28)),
('mod icons',dict(now=D_(2026,9,30,20,58,38),cfg=c('modules',a='amber'),comp=comp(_1=ST('68',None,'i'),_3=ST('3',None,'i'),_4=('MONOCHROMATIC_IMAGE',{'MONOCHROMATIC_IMAGE':'i'}),_2=ST('Dentist 3pm','Next')))),
('mod blue',dict(now=n,cfg=c('modules',a='blue'),comp=comp(_1=ST('Team sync','14:00'),_4=('GOAL_PROGRESS',dict(TEXT='12,482',GOAL_PROGRESS_VALUE=12482,GOAL_PROGRESS_TARGET_VALUE=10000)),_3=ST('Wednesday')))),
('fc none',dict(now=n,cfg=c(p='forecast'),comp=DEF,wx=False)),('fc 3 days',dict(now=n,cfg=c(p='forecast'),comp=DEF,days=((-12,-4,5,10),(-9,-2,1,0),(-15,-8,3,100)))),('fc flat',dict(now=n,cfg=c(p='forecast'),comp=DEF,days=((7,7,8,0),)*6)),('rain 3',dict(now=n,cfg=c(p='rain'),comp=DEF,days=((1,2,4,100),(1,2,4,0),(1,2,4,3)))),('steps 0',dict(now=n,cfg=c(p='steps'),comp=DEF,steps=0)),('steps none',dict(now=n,cfg=c(p='steps'),comp=DEF,steps=None)),('steps 100',dict(now=n,cfg=c(p='steps'),comp=DEF,steps=100)),('snow now',dict(now=n,cfg=c(p='rain'),comp=DEF,days=((-2,1,7,100),(1,2,5,80),(1,2,4,50),(1,2,10,30)))),('snow later',dict(now=n,cfg=c(p='rain'),comp=DEF,hourly=(2,2,11,4,4))),('rain first',dict(now=n,cfg=c(p='rain'),comp=DEF,hourly=(2,6,11,11,11))),('mod empty',dict(now=n,cfg=c('modules'),comp={},wx=False)),('ring empty',dict(now=n,cfg=c(),comp={}))]
sheet(k,'edge_cases.png',6)
