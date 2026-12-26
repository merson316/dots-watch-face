"""Draws the face with the system icons where a real Pixel Watch 5 shows them. The emulator shows them elsewhere.
Measured on screenshots of 480 x 480, in the 456 units of the face. Status icons (one at a time, airplane mode first):
a disc at x 216-240, y 7-31. Unread notifications: a bar at x 213-243, y 447-456.
At a Glance, measured on published pictures: a disc at x 199-257, y 381-441, or with text a band along the bottom edge."""
from sim import *
n=datetime.datetime(2026,12,26,22,53,38)
def status(c): # Do Not Disturb. Airplane mode uses the same place.
    c.set_source_rgb(0,0,0);c.arc(228,19,14,0,7);c.fill();c.set_source_rgb(1,1,1);c.arc(228,19,12,0,7);c.fill()
    c.set_source_rgb(0,0,0);c.set_line_width(2.5);c.move_to(222,19);c.line_to(234,19);c.stroke()
def bar(c): c.set_source_rgb(1,1,1);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(8);c.move_to(217,451.5);c.line_to(239,451.5);c.stroke()
def glance(c):
    c.set_source_rgb(.29,.31,.37);c.arc(228,411,29,0,7);c.fill();c.set_source_rgb(.37,.55,1);c.arc(228,411,22,0,7);c.fill()
low=dict(DEF);low['2']=('RANGED_VALUE',dict(TEXT='9',RANGED_VALUE_VALUE=9,RANGED_VALUE_MIN=0,RANGED_VALUE_MAX=100))
cases=[('ring',{},()),('ring',dict(unread=1),(bar,)),('ring',{},(status,)),('ring',dict(unread=1),(status,bar)),('ring',dict(battery=9,comp=low),()),('modules',dict(unread=1,battery=9,comp=low),(status,bar))]+[(l,{},(glance,)) for l in('ring','modules','matrix','giant','hourly')]
s=C.ImageSurface(C.FORMAT_ARGB32,3*470,4*470);c=C.Context(s);c.set_source_rgb(.35,.35,.35);c.paint()
for i,(l,k,icons) in enumerate(cases):
    r=R(X,n,dict(accent='red',layout=l,panel='month'),**{'comp':DEF,**k})
    for f in icons: r.c.identity_matrix();r.c.reset_clip();r.c.new_path();f(r.c)
    c.save();c.translate(i%3*470+7,i//3*470+7);c.arc(228,228,228,0,7);c.clip();c.set_source_surface(r.sf,0,0);c.paint();c.restore()
s.write_to_png('watch_icons.png')
