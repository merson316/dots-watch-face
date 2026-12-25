from sim import *
n=datetime.datetime(2026,12,25,11,24,38)
c=lambda l='ring',p='month',a='red':dict(accent=a,layout=l,panel=p)
k=[(p,dict(now=n,cfg=c(p=p),comp=DEF)) for p in('month','day','moon','hours','forecast','rain','steps','complication')]+[('mod',dict(now=n,cfg=c('modules'),comp=DEF))]
k+=[('a'+p,dict(now=n,cfg=c(p=p),comp=DEF,ambient=True)) for p in('month','day','moon','hours','forecast','rain','steps','complication')]+[('amod',dict(now=n,cfg=c('modules'),comp=DEF,ambient=True))]
sheet(k,'layouts.png',9)
