"""A deterministic, single-canvas SVG. Decorative motion, no live telemetry."""
import math
import random
from xml.sax.saxutils import escape

W = 1000
FONT = 'ui-monospace, SFMono-Regular, Consolas, Liberation Mono, monospace'

def txt(x,y,value,color,size=20,attrs=''):
    return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" {attrs}>{escape(str(value))}</text>'

def render(c, profile, projects, stack, credentials, repositories, static=False):
    rng=random.Random(12)
    # Adaptive vertical layout keeps configured lists from colliding.
    project_rows=max(1,(len(projects)+1)//2)
    stack_y=765+max(0,project_rows-3)*100
    pulse_y=stack_y+100+len(stack)*48
    cred_y=pulse_y+250
    end_y=cred_y+125+max(1,(len(credentials)+1)//2)*58
    H=end_y+170
    a,m,t=(c[k] for k in ('signal','muted','text'))
    s=[f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc" font-family="{FONT}">
<title id="title">{escape(profile['name'])} — VOID / Living Infrastructure</title>
<desc id="desc">Flowing filaments connect knowledge, infrastructure, operations and credentials. Full readable text and links follow the image in the README. Ambient motion is decorative, not a live system monitor.</desc>
<defs>
<linearGradient id="bg" x1="0" y1="0" x2=".8" y2="1"><stop stop-color="{c['bg']}"/><stop offset=".40" stop-color="{c['deep']}"/><stop offset=".75" stop-color="{c['bg']}"/><stop offset="1" stop-color="{c['end']}"/></linearGradient>
<radialGradient id="blue"><stop stop-color="{c['nebula']}" stop-opacity=".36"/><stop offset="1" stop-color="{c['nebula']}" stop-opacity="0"/></radialGradient>
<radialGradient id="green"><stop stop-color="{c['teal']}" stop-opacity=".32"/><stop offset="1" stop-color="{c['teal']}" stop-opacity="0"/></radialGradient>
<linearGradient id="strand" x1="0" y1="0" x2=".6" y2="1"><stop stop-color="{c['line']}" stop-opacity=".08"/><stop offset=".26" stop-color="{c['line']}" stop-opacity=".75"/><stop offset=".53" stop-color="{a}" stop-opacity=".8"/><stop offset=".82" stop-color="{c['line']}" stop-opacity=".5"/><stop offset="1" stop-color="{a}" stop-opacity=".1"/></linearGradient>
<linearGradient id="leftfade"><stop stop-color="{c['bg']}" stop-opacity=".97"/><stop offset=".55" stop-color="{c['bg']}" stop-opacity=".8"/><stop offset="1" stop-color="{c['bg']}" stop-opacity="0"/></linearGradient>
<linearGradient id="verticalfade" x1="0" y1="0" x2="0" y2="1"><stop offset=".72" stop-color="white"/><stop offset="1" stop-color="white" stop-opacity="0"/></linearGradient>
<mask id="hero-mask"><rect width="660" height="430" fill="url(#verticalfade)"/></mask>
<radialGradient id="halo"><stop stop-color="{a}" stop-opacity=".32"/><stop offset="1" stop-color="{a}" stop-opacity="0"/></radialGradient>
<style>
.flow{{animation:stream 23s linear infinite;stroke-dasharray:4 236;stroke-linecap:round}}.slow{{animation-duration:37s;animation-direction:reverse;stroke-dasharray:12 348}}
.breath{{transform-box:fill-box;transform-origin:center;animation:breathe 13s ease-in-out infinite alternate}}
.ring{{transform-box:fill-box;transform-origin:center;animation:ring 8s ease-out infinite}}
.dust{{animation:twinkle 9s ease-in-out infinite alternate}}
@keyframes stream{{to{{stroke-dashoffset:-720}}}}@keyframes breathe{{from{{opacity:.55;transform:scale(.94)}}to{{opacity:1;transform:scale(1.09)}}}}@keyframes ring{{0%{{opacity:.55;transform:scale(.65)}}85%,100%{{opacity:0;transform:scale(2.5)}}}}@keyframes twinkle{{0%,20%{{opacity:.15}}80%,100%{{opacity:.55}}}}
@media(prefers-reduced-motion:reduce){{.flow,.breath,.ring,.dust{{animation:none!important}}.ring{{opacity:.15}}}}
</style></defs>
<rect width="1000" height="{H}" fill="url(#bg)"/>
''']
    def add(x): s.append(x)
    def label(x,y,v): add(txt(x,y,v,a,14,'letter-spacing="3"'))
    def heading(x,y,v): add(txt(x,y,v,t,36,'font-weight="600" letter-spacing="-1.6"'))
    def node(x,y,i):
        add(f'<circle cx="{x}" cy="{y}" r="26" fill="url(#halo)"/><circle class="ring" cx="{x}" cy="{y}" r="9" fill="none" stroke="{a}" style="animation-delay:-{i*1.3:.1f}s"/><circle cx="{x}" cy="{y}" r="3.5" fill="{a}"/>')
    def curve(d,i,op=.5):
        add(f'<path d="{d}" fill="none" stroke="url(#strand)" stroke-width="{1.25 if i%5==0 else .7}" opacity="{op}"/>')
        if i%4==0: add(f'<path d="{d}" fill="none" stroke="{a}" stroke-width="1.7" opacity=".8" class="flow {"slow" if i%8==0 else ""}" style="animation-delay:-{i*1.1:.1f}s"/>')
    # Atmosphere, stretching down the same canvas.
    for i,(x,y,rx,ry,col) in enumerate([(760,225,370,310,'blue'),(770,430,330,285,'green'),(290,650,420,290,'blue'),(755,stack_y+180,370,350,'green'),(720,pulse_y+130,380,270,'blue'),(500,end_y+25,510,260,'green')]):
        add(f'<ellipse class="breath" cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#{col})" style="animation-delay:-{i*2.7}s"/>')
    # Warped contours, never rigid circles or grids.
    for j in range(23):
        r=32+j*10.8; pts=[]
        for k in range(121):
            theta=2*math.pi*k/120; rr=r*(1+.13*math.sin(3*theta+j*.08)+.06*math.cos(5*theta-j*.07))
            pts.append(f'{760+rr*1.12*math.cos(theta)+.12*rr*math.sin(theta):.1f},{222+rr*.69*math.sin(theta)+.1*rr*math.cos(theta):.1f}')
        add(f'<polyline points="{" ".join(pts)}" fill="none" stroke="url(#strand)" stroke-width="{.55 if j%5 else 1}" opacity="{.30+j*.012:.2f}"/>')
    # A single braided field crosses all sections. Text is laid out in its quieter margins.
    for i in range(31):
        u=i/30; dx=130*u-65
        d=(f'M {1040+dx:.1f} {25+u*240:.1f} C {920+dx:.1f} {45+u*200:.1f} {920+dx:.1f} 280 {755+dx:.1f} 230 '
           f'S {540+dx:.1f} 355 {510+dx:.1f} 445 S {425+dx:.1f} 590 {510+dx:.1f} 670 '
           f'S {900+dx:.1f} {stack_y+60} {890+dx:.1f} {stack_y+180} S {800+dx:.1f} {pulse_y-90} {755+dx:.1f} {pulse_y+10} '
           f'S {465+dx:.1f} {pulse_y+185} {510+dx:.1f} {cred_y+30} S {635+dx:.1f} {end_y-25} {500+dx*.13:.1f} {end_y+95}')
        curve(d,i,.52 if i%5==0 else .30)
    for i in range(145):
        x=rng.uniform(30,970); y=rng.uniform(25,H-25); r=rng.choice([.6,.8,1,1.3]); op=rng.uniform(.08,.30)
        add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{a}" opacity="{op:.2f}" {"class=\"dust\"" if i%10==0 else ""}/>')
    # Hero: a quiet editorial area, not a dashboard header.
    add('<rect width="660" height="430" fill="url(#leftfade)" mask="url(#hero-mask)"/>')
    label(57,55,'00 / VOID — LIVING INFRASTRUCTURE')
    add(txt(49,169,profile['name'],t,88,'font-weight="700" letter-spacing="-6"'))
    add(txt(57,209,profile['role'].upper(),a,20,'letter-spacing="1"'))
    for i,line in enumerate(['Infrastructure that evolves.','Knowledge that circulates.','Technology that stays ours.']): add(txt(57,263+i*29,line,m,20))
    for i,(x,y,l) in enumerate([(694,116,'KNOWLEDGE'),(832,205,'SYSTEMS'),(746,315,'AUTONOMY')]):
        node(x,y,i); add(txt(x+13,y-12,l,m,13,'letter-spacing="1"'))
    # Genesis and ecosystem, tied together with branching topology.
    label(57,398,'01 / GENESIS'); heading(57,443,'Technology with purpose.')
    add(txt(57,479,'Open systems. Privacy by design. Reproducible operations.',m,18))
    label(57,530,'02 / ECOSYSTEM')
    for i,p in enumerate(projects):
        side=i%2; row=i//2; y=570+row*75; x=57 if not side else 635; nx=465 if not side else 600
        # Divergent branches, leaving project labels in open space.
        d=f'M 510 {y-23} Q {nx} {y-38} {nx} {y}'
        curve(d,i,.8); node(nx,y,i+3)
        add(txt(x,y+5,p['name'],t,min(23, int((nx-x-25 if not side else 315)/(max(1,len(p['name']))*.62))),'font-weight="600"'))
        add(txt(x,y+28,p['status'].lower(),m,14))
    # Substrate as sediment-like bands, integrated into the flowing backdrop.
    label(57,stack_y+65,'03 / SUBSTRATE'); heading(57,stack_y+110,'Beneath the surface.')
    for i,layer in enumerate(stack):
        y=stack_y+157+i*48
        d=f'M 45 {y+15} C 245 {y-7} 315 {y+27} 520 {y+15} S 805 {y-13} 955 {y+12}'
        add(f'<path d="{d}" fill="none" stroke="{c["line"]}" stroke-width=".8" opacity=".36"/>')
        add(txt(57,y,layer['layer'].lower(),a,16)); add(txt(290,y,' · '.join(layer['tools']),t,19))
    # Pulse: a small off-axis branch of the field, explicitly decorative.
    for i in range(9):
        y=pulse_y+125+i*10
        d=f'M 715 {y} C 760 {y-42} 805 {y+35} 855 {y-12} S 940 {y+12} 1000 {y-35}'
        curve(d,i,.4)
    # Pulse: never invent measurements. The luminous paths are ambient only.
    label(57,pulse_y+115,'04 / PULSE'); heading(57,pulse_y+160,'Always evolving.')
    latest=max(((v['pushed_at'],k) for k,v in repositories.items()),default=None)
    if latest: add(txt(57,pulse_y+197,f'Last observed public push: {latest[0][:10]} · {latest[1].split("/")[-1]}',m,17))
    else: add(txt(57,pulse_y+197,'Public activity appears after the first successful sync.',m,17))
    add(txt(57,pulse_y+224,'Ambient flow / not live telemetry',m,13,'letter-spacing="1"'))
    # Credentials, a loose constellation rather than cards.
    label(57,cred_y+35,'05 / CONSTELLATION'); heading(57,cred_y+80,'Knowledge, verified.')
    for i,cred in enumerate(credentials):
        x=57 if i%2==0 else 560; y=cred_y+125+(i//2)*58
        curve(f'M 510 {y-35} Q {x+5} {y-45} {x+5} {y-6}',i+1,.32); node(x+5,y-6,i+10); add(txt(x+24,y,cred['name'],t,21,'font-weight="600"')); add(txt(x+24,y+22,cred['issuer'],m,15))
    label(57,end_y+20,'06 / BEYOND')
    add(txt(500,end_y+85,'Stay curious. Stay sovereign.',t,34,'text-anchor="middle" font-weight="600" letter-spacing="-1.4"'))
    add(txt(500,end_y+125,'adenyrr.me',a,18,'text-anchor="middle" letter-spacing="2"'))
    add('</svg>\n'); result='\n'.join(s)
    if static: result=result.replace('</style>', '.flow,.breath,.ring,.dust{animation:none!important}.ring{opacity:.15}</style>')
    return result
