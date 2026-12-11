"""Draws the Earth and Moon waiting animation as an SVG: an orthographic Earth with a graticule and
hand-placed continent outlines, a Moon with maria and craters, a dotted figure-eight path and a
spacecraft that follows it. Writes demo.svg (for pasting into a slide) and static.svg (to look at).
No dependencies.

    python earth_moon.py
"""
import math
E0=(420,570); R=150; M0=(1500,470); RM=62
lon0=math.radians(-45); lat0=math.radians(18)
def proj(lon,lat):
    l=math.radians(lon)-lon0; p=math.radians(lat)
    c=math.sin(lat0)*math.sin(p)+math.cos(lat0)*math.cos(p)*math.cos(l)
    x=math.cos(p)*math.sin(l); y=math.cos(lat0)*math.sin(p)-math.sin(lat0)*math.cos(p)*math.cos(l)
    return E0[0]+R*x, E0[1]-R*y, c
def poly(pts,closed=True,step=2.0):
    if closed: pts=pts+[pts[0]]
    dense=[]
    for (a,b),(c,d) in zip(pts,pts[1:]):
        n=max(1,int(max(abs(c-a),abs(d-b))/step))
        for i in range(n): dense.append((a+(c-a)*i/n,b+(d-b)*i/n))
    dense.append(pts[-1])
    runs=[];cur=[]
    for lo,la in dense:
        x,y,c=proj(lo,la)
        if c>0.02: cur.append((x,y))
        else:
            if len(cur)>1: runs.append(cur)
            cur=[]
    if len(cur)>1: runs.append(cur)
    return ''.join('M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in r)+' ' for r in runs)
NA=[(-168,66),(-157,71),(-128,70),(-110,68),(-95,69),(-85,66),(-93,58),(-80,52),(-78,62),(-65,60),(-56,52),(-66,45),(-70,42),(-75,36),(-81,31),(-80,25),(-83,29),(-90,30),(-97,26),(-97,20),(-91,19),(-87,21),(-88,16),(-83,10),(-78,8),(-85,11),(-94,16),(-105,20),(-110,24),(-115,31),(-120,34),(-124,41),(-124,48),(-135,58),(-150,60),(-160,56),(-165,60)]
SA=[(-78,8),(-72,12),(-62,10),(-50,1),(-35,-6),(-39,-15),(-48,-26),(-58,-38),(-65,-45),(-68,-54),(-74,-50),(-72,-35),(-70,-18),(-80,-5),(-78,2)]
GR=[(-45,60),(-22,70),(-20,80),(-40,83),(-65,80),(-55,70)]
AF=[(-17,15),(-16,22),(-6,35),(10,37),(32,31),(43,12),(51,11),(40,-3),(40,-16),(33,-26),(20,-35),(13,-20),(9,2),(-8,5)]
EU=[(-9,37),(-9,43),(-1,43),(-5,48),(3,51),(9,54),(11,59),(5,60),(12,66),(25,71),(40,67),(45,50),(28,41),(23,37),(12,44),(3,43),(0,39),(-5,36)]
UK=[(-5,50),(1,51),(-2,56),(-5,58),(-6,55)]
CU=[(-85,22),(-75,20),(-74,20.5),(-80,23)]
land=''.join(poly(p) for p in (NA,SA,GR,AF,EU,UK,CU))
grat=''
for lat in range(-60,61,30): grat+=poly([(lo,lat) for lo in range(-180,181,4)],closed=False)
for lon in range(-180,180,30): grat+=poly([(lon,la) for la in range(-90,91,4)],closed=False)
mx,my=M0
def blob(cx,cy,rx,ry,k=0.18,ph=0.0,n=10):
    pts=[]
    for i in range(n):
        a=2*math.pi*i/n
        r=1+k*math.sin(3*a+ph)+0.5*k*math.sin(5*a+2*ph)
        pts.append((mx+RM*(cx+rx*r*math.cos(a)),my+RM*(cy+ry*r*math.sin(a))))
    d=f'M{pts[0][0]:.1f} {pts[0][1]:.1f} '
    for i in range(n):
        p0=pts[i-1];p1=pts[i];p2=pts[(i+1)%n];p3=pts[(i+2)%n]
        c1=(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6);c2=(p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6)
        d+=f'C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f} '
    return d+'Z '
maria=blob(-0.38,-0.42,0.30,0.26,ph=0.5)+blob(0.20,-0.38,0.17,0.17,ph=1.7)+blob(0.42,-0.08,0.20,0.16,ph=2.9)+blob(-0.62,0.02,0.17,0.34,ph=4.0)+blob(-0.18,0.28,0.20,0.14,ph=5.2)+blob(0.66,-0.40,0.10,0.09,ph=0.9)
cr=[(-0.14,0.72,0.07),(-0.33,-0.02,0.06),(0.3,0.5,0.05),(0.55,0.35,0.04),(0.05,0.1,0.03),(-0.5,0.62,0.04),(0.1,0.52,0.03)]
craters=''.join(f'<circle cx="{mx+RM*a:.1f}" cy="{my+RM*b:.1f}" r="{RM*r:.1f}"/>' for a,b,r in cr)
rays=''.join(f'<line x1="{mx+RM*(-0.14+0.1*math.cos(t)):.1f}" y1="{my+RM*(0.72+0.1*math.sin(t)):.1f}" x2="{mx+RM*(-0.14+0.3*math.cos(t)):.1f}" y2="{my+RM*(0.72+0.3*math.sin(t)):.1f}"/>' for t in (-2.6,-2.0,-1.4,-0.8,-0.2))
ship='''<g stroke="#ffffff" stroke-width="2" fill="#000000" stroke-linejoin="round">
<polygon points="-30,-5 -42,-8 -42,8 -30,5"/><rect x="-30" y="-9" width="30" height="18"/><line x1="-20" y1="-9" x2="-20" y2="9"/>
<polygon points="0,-9 12,-3 12,3 0,9"/>
<polygon points="12,-5 16,-10 26,-10 30,-6 30,6 26,10 16,10 12,5"/>
<rect x="30" y="-11" width="13" height="22"/>
<path d="M32 -11 L48 -21 M43 -8 L48 -21 M32 11 L48 21 M43 8 L48 21 M45 -24 L51 -18 M45 24 L51 18" fill="none"/>
</g>'''
traj="M420 380 C800 380 1150 640 1430 600 C1570 580 1660 530 1640 450 C1620 350 1500 350 1410 385 C1150 490 800 760 420 760 C170 760 170 380 420 380 Z"
dots=''.join(f'<tspan><animate attributeName="opacity" values="{v}" keyTimes="0;0.25;0.5;0.75;1" dur="2s" repeatCount="indefinite" calcMode="discrete"/>.</tspan>' for v in ("0;1;1;1;0","0;0;1;1;0","0;0;0;1;0"))
def svg(static=False):
    mot='transform="translate(900,470) rotate(20)"' if static else ''
    anim='' if static else '<animateMotion dur="20s" repeatCount="indefinite" rotate="auto"><mpath href="#traj"/></animateMotion>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="position:absolute;inset:0;width:1920px;height:1080px" fill="none" stroke="#ffffff" stroke-width="3">
<path id="traj" d="{traj}" stroke="#9a9a9a" stroke-width="2" stroke-dasharray="3 13"/>
<circle cx="{E0[0]}" cy="{E0[1]}" r="{R}" fill="#000000"/>
<path d="{grat}" stroke="#5a5a5a" stroke-width="1"/>
<path d="{land}" stroke-width="2" stroke-linejoin="round"/>
<circle cx="{mx}" cy="{my}" r="{RM}" fill="#000000"/>
<g stroke-width="1.5"><path d="{maria}"/>{craters}<g stroke-width="1">{rays}</g></g>
<g {mot}><g transform="scale(1.4)">{ship}</g>{anim}</g>
<text x="960" y="985" text-anchor="middle" font-family="'Courier Prime','Courier New',monospace" font-size="44" fill="#ffffff" stroke="none">LIVE DEMO LOADING{dots}</text>
</svg>
'''
open('demo.svg','w').write(svg())
open('static.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080"><rect width="1920" height="1080" fill="#000"/>'+svg(True).replace('style="position:absolute;inset:0;width:1920px;height:1080px"','')+'</svg>')
