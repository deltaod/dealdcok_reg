import json,html
B=json.load(open('../brief.json'))['slides']
G,V,D,L,S,C,P,O="#B7D594","#6638D0","#241E23","#F5F1F7","#BCD8ED","#C63459","#F2D5C3","#FF7A1A"
DEFS='''<defs>
<filter id="sh" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="0" dy="3" stdDeviation="2" flood-color="#1a1020" flood-opacity=".28"/><feDropShadow dx="0" dy="20" stdDeviation="17" flood-color="#1a1020" flood-opacity=".27"/></filter>
<filter id="s1" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="0" dy="5" stdDeviation="4" flood-color="#1a1020" flood-opacity=".30"/></filter>
<linearGradient id="red" x1="0" x2="1"><stop offset="0" stop-color="#8f1f3d"/><stop offset=".28" stop-color="#dd5475"/><stop offset=".6" stop-color="#C63459"/><stop offset="1" stop-color="#861b38"/></linearGradient>
<linearGradient id="dk" x1="0" x2="1"><stop offset="0" stop-color="#191418"/><stop offset=".3" stop-color="#584b56"/><stop offset=".65" stop-color="#332a31"/><stop offset="1" stop-color="#151014"/></linearGradient>
<linearGradient id="li" x1="0" x2="1"><stop offset="0" stop-color="#b9abc6"/><stop offset=".35" stop-color="#ffffff"/><stop offset="1" stop-color="#b3a4c1"/></linearGradient>
<linearGradient id="vi" x1="0" x2="1"><stop offset="0" stop-color="#43209a"/><stop offset=".3" stop-color="#8d66ea"/><stop offset="1" stop-color="#4c25ab"/></linearGradient>
<pattern id="mesh" width="22" height="22" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="22" height="22" fill="#3a3038"/><rect width="13" height="13" x="4" y="4" rx="3" fill="#8d7f8b"/></pattern>
<symbol id="pic" viewBox="0 0 600 420" preserveAspectRatio="none"><rect width="600" height="420" fill="#BCD8ED"/>
<circle cx="430" cy="125" r="62" fill="#F2D5C3" filter="url(#s1)"/><path d="M60 110q30-42 72-20q40-30 72 12q34 0 34 30H40q-6-22 20-22z" fill="#fff" filter="url(#s1)"/>
<path d="M-20 300L150 150L260 245L370 130L640 330V440H-20z" fill="#8a68dd" filter="url(#s1)"/><path d="M370 130L320 183l32 22 26-20 34 28 22-34z" fill="#F5F1F7"/>
<path d="M-20 330Q140 235 320 318T640 290V440H-20z" fill="#8fb96a" filter="url(#s1)"/><path d="M-20 390Q200 310 640 385V440H-20z" fill="#4f7d48" filter="url(#s1)"/></symbol>
</defs>'''
def photo(w,h,extra='',op=1):
    return f'<g filter="url(#sh)"><rect width="{w}" height="{h}" rx="10" fill="#fffdfb"/><use href="#pic" x="30" y="30" width="{w-60}" height="{h-110}" opacity="{op}"/>{extra}</g>'
def s1():
    return f'''<g transform="translate(395 790) rotate(9)">{photo(600,500,op=.42)}</g><g transform="translate(75 800) rotate(-7)">{photo(600,500)}</g>
<g transform="translate(548 640) rotate(8)"><g filter="url(#sh)"><rect x="30" y="432" width="380" height="34" rx="8" fill="{O}"/><rect x="0" y="330" width="440" height="108" rx="22" fill="url(#dk)"/><rect x="22" y="342" width="396" height="8" rx="4" fill="#fff" opacity=".22"/></g>
<g filter="url(#sh)"><path d="M108 334Q190 300 176 190H264Q250 300 332 334z" fill="url(#red)"/><ellipse cx="220" cy="118" rx="112" ry="104" fill="url(#red)"/><ellipse cx="180" cy="72" rx="42" ry="24" fill="#fff" opacity=".28" transform="rotate(-28 180 72)"/><rect x="168" y="204" width="104" height="22" rx="11" fill="#6f152d" opacity=".55"/></g></g>'''
def s2():
    sc=''.join(f'<circle cx="{x}" cy="{y}" r="31" fill="url(#red)" filter="url(#s1)"/><circle cx="{x}" cy="{y}" r="12" fill="{P}"/>' for x,y in [(i*72.5+20,20) for i in range(11)]+[(i*72.5+20,580) for i in range(11)]+[(20,i*70+20) for i in range(1,8)]+[(745,i*70+20) for i in range(1,8)])
    import math
    tk=''.join(f'<line x1="{118*math.cos(a):.1f}" y1="{118*math.sin(a):.1f}" x2="{98*math.cos(a):.1f}" y2="{98*math.sin(a):.1f}" stroke="{D}" stroke-width="8" stroke-linecap="round"/>' for a in [math.pi*(.8+i*.2) for i in range(8)])
    return f'''<g transform="translate(135 700) rotate(-4)"><g filter="url(#sh)"><rect width="765" height="600" rx="24" fill="{C}"/></g>{sc}<rect x="58" y="58" width="649" height="484" rx="6" fill="#fffdfb" filter="url(#s1)"/><use href="#pic" x="76" y="76" width="613" height="448"/>
<g transform="translate(382 270) rotate(-24)" opacity=".5"><rect x="-190" y="-38" width="380" height="76" rx="38" fill="none" stroke="#fff" stroke-width="9"/><circle cx="-142" cy="0" r="17" fill="#fff"/><rect x="-108" y="-9" width="250" height="18" rx="9" fill="#fff"/></g>
<g filter="url(#s1)"><rect x="172" y="428" width="420" height="64" rx="14" fill="{D}"/><rect x="198" y="447" width="215" height="10" rx="5" fill="#fff"/><rect x="198" y="467" width="335" height="10" rx="5" fill="#fff" opacity=".7"/></g>
<g transform="translate(-52 34) rotate(-38)" filter="url(#s1)"><rect width="230" height="66" fill="{P}" opacity=".93"/></g></g>
<g transform="translate(885 1160)"><circle r="150" fill="#fffdfb" filter="url(#sh)"/><circle r="132" fill="{S}"/>{tk}<g filter="url(#s1)"><path d="M-12 10L62 -78L14 14z" fill="{C}"/><circle r="22" fill="{D}"/></g></g>'''
def s3():
    return f'''<g transform="translate(528 800)"><g filter="url(#sh)"><rect x="0" y="0" width="450" height="800" rx="22" fill="#fffdfb"/></g>
<g filter="url(#s1)"><rect x="52" y="290" width="88" height="400" rx="10" fill="{G}"/></g><g filter="url(#s1)"><rect x="180" y="190" width="88" height="500" rx="10" fill="#8a68dd"/></g><g filter="url(#s1)"><rect x="308" y="80" width="88" height="600" rx="10" fill="{C}"/></g></g>
<g transform="translate(120 700) rotate(-8)"><g filter="url(#sh)"><rect x="128" y="395" width="104" height="420" rx="26" fill="url(#dk)"/><path d="M62 330H298L262 440H98z" fill="url(#dk)"/></g><g filter="url(#sh)"><rect x="30" y="0" width="300" height="350" rx="148" fill="url(#mesh)"/><rect x="30" y="0" width="300" height="350" rx="148" fill="url(#dk)" opacity=".42"/><rect x="18" y="205" width="324" height="50" rx="25" fill="url(#vi)"/><ellipse cx="118" cy="88" rx="30" ry="58" fill="#fff" opacity=".17" transform="rotate(24 118 88)"/></g><circle cx="180" cy="520" r="17" fill="{O}" filter="url(#s1)"/></g>
<g transform="translate(415 1290) rotate(-24)" filter="url(#sh)"><rect x="0" y="-46" width="400" height="92" rx="18" fill="url(#red)"/><rect x="0" y="-46" width="400" height="92" rx="18" fill="{C}" opacity=".72"/><rect x="12" y="-34" width="376" height="14" rx="7" fill="#fff" opacity=".3"/><rect x="285" y="-46" width="20" height="92" fill="#fffdfb"/><path d="M400 -32L462 -20V20L400 32z" fill="{D}"/><path d="M462 -14L502 -4V12L462 14z" fill="#8f1f3d"/></g>'''
def piece(r,c,s,R=2,N=3):
    def edge(p,q,sg):
        if sg==0: return f'L{q[0]:.1f} {q[1]:.1f}'
        ux,uy=q[0]-p[0],q[1]-p[1]; nx,ny=uy*sg,-ux*sg
        f=lambda t,h:f'{p[0]+ux*t+nx*h:.1f} {p[1]+uy*t+ny*h:.1f}'
        return f'L{f(.37,0)}C{f(.43,.0)} {f(.42,.05)} {f(.39,.09)}C{f(.31,.27)} {f(.69,.27)} {f(.61,.09)}C{f(.58,.05)} {f(.57,0)} {f(.63,0)}L{f(1,0)}'
    x,y=c*s,r*s;a,b,d,e=(x,y),(x+s,y),(x+s,y+s),(x,y+s)
    h=lambda r,c:1 if (r+c)%2 else -1
    v=lambda r,c:1 if (r*2+c)%2 else -1
    return f'M{x} {y}'+edge(a,b,0 if r==0 else -h(r-1,c))+edge(b,d,0 if c==N-1 else v(r,c))+edge(d,e,0 if r==R-1 else h(r,c))+edge(e,a,0 if c==0 else -v(r,c-1))+'Z'
def s4():
    s=285;o=''
    for r in range(2):
        for c in range(3):
            if (r,c)==(1,1): continue
            p=piece(r,c,s);o+=f'<clipPath id="c{r}{c}"><path d="{p}"/></clipPath><g filter="url(#s1)"><path d="{p}" fill="#fff"/><use href="#pic" width="{3*s}" height="{2*s}" clip-path="url(#c{r}{c})"/><path d="{p}" fill="none" stroke="#fff" stroke-width="3" opacity=".65"/></g>'
    p=piece(1,1,s)
    return f'''<g transform="translate(112 640)"><g filter="url(#sh)"><rect x="-22" y="-22" width="{3*s+44}" height="{2*s+44}" rx="20" fill="#6f9dbd"/></g><rect width="{3*s}" height="{2*s}" fill="#40647d"/>{o}
<g transform="translate(160 88) rotate(13 {1.5*s} {1.5*s})" filter="url(#sh)"><path d="{p}" transform="translate(5 9)" fill="#871c39"/><path d="{p}" fill="{C}"/><path d="{p}" fill="none" stroke="#fff" stroke-width="4" opacity=".5"/></g></g>'''
def s5():
    import math
    cx,cy=490,1240;o=''
    cols=[C,"#e0899f",P,"#d5e6bf",G]
    def pt(a,r): return f'{cx+r*math.cos(a):.1f} {cy+r*math.sin(a):.1f}'
    for i,k in enumerate(cols):
        a=math.pi*(1+i*.2)+.025;b=math.pi*(1+(i+1)*.2)-.025
        o+=f'<path d="M{pt(a,372)}A372 372 0 0 1 {pt(b,372)}L{pt(b,232)}A232 232 0 0 0 {pt(a,232)}Z" fill="{k}" stroke="{k}" stroke-width="10" stroke-linejoin="round" filter="url(#s1)"/>'
    a=math.pi*1.7;n=a+math.pi/2
    q=lambda sg:f'{cx+26*sg*math.cos(n):.1f} {cy+26*sg*math.sin(n):.1f}'
    return f'''<g filter="url(#sh)"><path d="M55 1560V{cy}A435 435 0 0 1 925 {cy}V1560z" fill="#fffdfb"/></g><path d="M82 1560V{cy}A408 408 0 0 1 898 {cy}V1560z" fill="#ece4f1"/>{o}
<g filter="url(#sh)"><path d="M{q(1)}L{pt(a,318)}L{q(-1)}z" fill="{D}"/><circle cx="{cx}" cy="{cy}" r="58" fill="url(#dk)"/><circle cx="{cx}" cy="{cy}" r="19" fill="{O}"/></g>
<g transform="translate(872 850) rotate(7)" filter="url(#sh)"><path d="M0 0H136V390L68 325L0 390z" fill="url(#vi)"/><path d="M0 0H136V390L68 325L0 390z" fill="{V}" opacity=".55"/><path d="M14 0V350M122 0V350" stroke="#fff" stroke-width="3" stroke-dasharray="12 10" opacity=".55"/></g>'''
ART=[s1,s2,s3,s4,s5]
CSS='''@font-face{font-family:IT;src:url(font/inter-tight-latin-wght-normal.woff2);font-weight:100 900}
*{box-sizing:border-box;margin:0}body{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:IT}
svg.a,svg.g{position:absolute;inset:0}.t{position:absolute;left:90px;top:88px;width:900px}.b{display:flex;gap:14px;margin-bottom:46px}.b i{width:78px;height:14px;border-radius:9px;background:currentColor;opacity:.2}.b i.on{background:#FF7A1A;opacity:1}
h1{font-weight:560;letter-spacing:-.034em;line-height:1.02;text-wrap:balance}p{font-weight:450;font-size:47px;line-height:1.26;letter-spacing:-.012em;margin-top:26px;text-wrap:pretty}p.s{font-weight:620;margin-top:20px}'''
for i,s in enumerate(B):
    ink='#fff' if i in(1,4) else D; sz=[98,104,136,112,104][i]
    bd=s['body'].split('\n') if s['body'] else []
    ps=''.join(f'<p class="{"s" if j else ""}">{html.escape(t)}</p>' for j,t in enumerate(bd))
    open(f's{i+1}.html','w').write(f'''<!doctype html><meta charset=utf-8><style>{CSS}</style><body style="background:{s['background']};color:{ink}"><svg class=a width=1080 height=1350 viewBox="0 0 1080 1350">{DEFS}<g transform="{['','','translate(-62 -165) scale(1.12)','translate(0 -8)','translate(-30 -165) scale(1.07)'][i]}">{ART[i]()}</g></svg>
<svg class=g width=1080 height=1350 style="mix-blend-mode:soft-light;opacity:.55"><filter id=n><feTurbulence type=fractalNoise baseFrequency=.75 numOctaves=3 seed={i+3} /><feColorMatrix type=saturate values=0 /></filter><rect width=1080 height=1350 filter=url(#n) /></svg>
<div class=t><div class=b>{''.join(f'<i class="{"on" if k==i else ""}"></i>' for k in range(5))}</div><h1 style="font-size:{sz}px">{html.escape(s['headline'])}</h1>{ps}</div>''')
