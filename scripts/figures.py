# Draws the three figures as SVG. Run from the repository root after scripts/tails.py: python3 scripts/figures.py
import json, math
W,H=1200,675
INK="#1c2430"; MUTED="#5a6472"; RULE="#dde2e8"; WASH="#f3f5f8"; GREEN="#2f6b4f"; BLUE="#2148b8"; PAPER="#ffffff"
FONT="'Source Serif 4', 'Source Serif Pro', Georgia, serif"
def svg(body, title):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{title}" font-family="{FONT}">
<rect width="{W}" height="{H}" fill="{PAPER}"/>
{body}
</svg>'''
def text(x,y,s,size=22,fill=INK,anchor="start",weight=400,style="normal"):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}" font-style="{style}">{s}</text>'

# ---------- Figure 1: Erdős 252 tails ----------
d=json.load(open('scripts/tails.json'))
rows=[r for r in d["all"] if r["N"]>=6]
L,R,T,B=120,330,150,95
pw,ph=W-L-R,H-T-B
x0,x1=6,60
X=lambda n: L+(n-x0)/(x1-x0)*pw
Y=lambda v: T+(1-v)*ph
b=[]
b.append(text(60,62,"Erdős 252, k = 0: the tail T is a whole number, yet always below 1",30,INK,weight=650))
b.append(text(60,100,"Computed exactly for N = 6 to 60. Choosing N + 1 prime makes the bound so small that no extra lemma is needed.",20,MUTED))
for v in [0,0.25,0.5,0.75,1]:
    b.append(f'<line x1="{L}" x2="{L+pw}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{RULE}" stroke-width="1"/>')
    b.append(text(L-14,Y(v)+7,f"{v:g}",18,MUTED,"end"))
b.append(f'<line x1="{L}" x2="{L+pw}" y1="{Y(1):.1f}" y2="{Y(1):.1f}" stroke="{INK}" stroke-width="2"/>')
for n in [10,20,30,40,50,60]:
    b.append(text(X(n),T+ph+30,str(n),18,MUTED,"middle"))
b.append(text(L+pw/2,T+ph+62,"N (multiply the sum by N!)",19,MUTED,"middle"))
# first proof bound (all N)
pts=" ".join(f"{X(r['N']):.1f},{Y(r['first_bound']):.1f}" for r in rows)
b.append(f'<polyline points="{pts}" fill="none" stroke="{MUTED}" stroke-width="2.5" stroke-dasharray="7 6"/>')
# short bound (N+1 prime)
pr=[r for r in rows if r["np1_prime"]]
pts=" ".join(f"{X(r['N']):.1f},{Y(r['short_bound']):.1f}" for r in pr)
b.append(f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="2.5"/>')
for r in pr:
    b.append(f'<circle cx="{X(r["N"]):.1f}" cy="{Y(r["short_bound"]):.1f}" r="3.5" fill="{BLUE}"/>')
# actual tails
for r in rows:
    if r["np1_prime"]:
        b.append(f'<circle cx="{X(r["N"]):.1f}" cy="{Y(r["T"]):.1f}" r="6" fill="{GREEN}"/>')
    else:
        b.append(f'<circle cx="{X(r["N"]):.1f}" cy="{Y(r["T"]):.1f}" r="5" fill="{PAPER}" stroke="{MUTED}" stroke-width="2"/>')
# labels at right
lx=L+pw+18
b.append(text(lx,Y(1)+7,"1, the next whole number",19,INK))
fb=rows[-1]["first_bound"]
b.append(text(lx,Y(fb)-4,"First proof's bound",19,MUTED))
b.append(text(lx,Y(fb)+20,"1/2 + 1/(N+1) + 1/N",17,MUTED,style="italic"))
sb=pr[-1]["short_bound"]
b.append(text(lx,Y(sb)-38,"Shorter proof's bound",19,BLUE))
b.append(text(lx,Y(sb)-14,"2/(N+1) + 1/N, N+1 prime",17,BLUE,style="italic"))
b.append(f'<circle cx="{lx+8}" cy="{Y(0.30):.1f}" r="6" fill="{GREEN}"/>')
b.append(text(lx+22,Y(0.30)+6,"tail T, N+1 prime",18,INK))
b.append(f'<circle cx="{lx+8}" cy="{Y(0.22):.1f}" r="5" fill="{PAPER}" stroke="{MUTED}" stroke-width="2"/>')
b.append(text(lx+22,Y(0.22)+6,"tail T, other N",18,MUTED))
open('figures/fig-erdos252-tails.svg','w').write(svg("\n".join(b),"Tail values for Erdős problem 252, k = 0"))

# ---------- Figure 2: Axiom ERH dependency schema ----------
b=[]
b.append(text(60,62,"What Lean checked in Axiom's ERH claim, and what it assumed",30,INK,weight=650))
b.append(text(60,100,"Dashed boxes are axioms: published results Lean takes on trust. Solid boxes are proved in Lean.",20,MUTED))
def box(x,y,w,h,lines,dashed=False,fill=PAPER,stroke=INK,bold_first=True,size=19):
    s=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="2"' + (' stroke-dasharray="8 6"' if dashed else '') + '/>'
    ty=y+30
    for i,l in enumerate(lines):
        s+=text(x+16,ty,l,size if i else size+1,INK if i==0 else MUTED,weight=650 if (i==0 and bold_first) else 400)
        ty+=26
    return s
def arrow(x1,y1,x2,y2,color=INK):
    ang=math.atan2(y2-y1,x2-x1); a=12
    p1=(x2-a*math.cos(ang-0.4),y2-a*math.sin(ang-0.4)); p2=(x2-a*math.cos(ang+0.4),y2-a*math.sin(ang+0.4))
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="2"/><polygon points="{x2},{y2} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{color}"/>'
bw,bh,by=255,132,140
xs=[60,335,610,885]
sub=lambda base,sb: f"{base}<tspan baseline-shift='sub' font-size='72%'>{sb}</tspan>"
b.append(box(xs[0],by,bw,bh,["Axiom 1","Yuan–Zhang:","averaged Colmez formula","Annals of Math., 2018"],True,size=18))
b.append(box(xs[1],by,bw,bh,["Axiom 2","Dasgupta–Kakde:","Brumer–Stark away from 2","Annals of Math., 2023"],True,size=18))
b.append(box(xs[2],by,bw,bh,["Axiom 3","Dasgupta–Kakde–","Silliman–Wang: at 2","arXiv preprint, 2023"],True,stroke="#b26a00",size=18))
b.append(box(xs[3],by,bw,bh,["Proved in Lean","Cureton–Thorner:","no zeros, Re s > 31/32","(entry #3)"],size=18))
my=330; mh=112
b.append(box(60,my,1080,mh,["The Lean deduction","2,612 files, about 1.33 million lines, Lean 4 with Mathlib. refkit: no sorry, no other axioms.","Not yet built by us; Axiom reports that it builds."],False,fill=WASH))
for x in xs:
    b.append(arrow(x+bw/2,by+bh,x+bw/2,my-4))
oy=505; oh=112
b.append(box(60,oy,460,oh,["Totally real fields k",sub("ζ","k")+"(s) ≠ 0, L(s, χ∘N) ≠ 0, uniform-","sign characters: all for Re s > 1/2"],size=18))
b.append(box(740,oy,400,oh,["CM fields K",sub("ζ","K")+"(s) ≠ 0 and L(s, χ∘N) ≠ 0","for Re s > 1/2"],size=18))
b.append(arrow(290,my+mh,290,oy-4))
b.append(arrow(520,oy+oh/2,736,oy+oh/2))
b.append(text(628,oy+oh/2-14,sub("ζ","K")+" = "+sub("ζ","K⁺")+" · L(s, η)",19,INK,"middle",style="italic"))
open('figures/fig-axiom-erh-schema.svg','w').write(svg("\n".join(b),"Dependency schema of Axiom's ERH claim"))

# ---------- Figure 3: critical strip ----------
b=[]
b.append(text(60,62,"Where the zeros of a Dedekind zeta function cannot be",30,INK,weight=650))
b.append(text(60,100,"The right edge of the critical strip, zoomed in. Shaded bands are proved zero-free; the dashed line is the Riemann hypothesis.",20,MUTED))
L,R,T,B=90,290,140,95
pw,ph=W-L-R,H-T-B
sx0,sx1=0.45,1.02
X=lambda s: L+(s-sx0)/(sx1-sx0)*pw
t1=60
Y=lambda t: T+ph-(t/t1)*ph
# strip background up to Re s = 1
b.append(f'<rect x="{X(sx0)}" y="{T}" width="{X(1)-X(sx0):.1f}" height="{ph}" fill="{WASH}"/>')
# 7/8 band (Dirichlet only): hatched blue light
b.append(f'<defs><pattern id="hatch" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="10" stroke="{BLUE}" stroke-width="2" opacity="0.35"/></pattern></defs>')
b.append(f'<rect x="{X(7/8):.1f}" y="{T}" width="{X(31/32)-X(7/8):.1f}" height="{ph}" fill="url(#hatch)"/>')
# 31/32 band: green
b.append(f'<rect x="{X(31/32):.1f}" y="{T}" width="{X(1)-X(31/32):.1f}" height="{ph}" fill="{GREEN}" opacity="0.85"/>')
# classical region curve (schematic, large field)
c=0.03
pts=[]
for i in range(0,121):
    t=i*t1/120
    pts.append(f"{X(1-c/math.log(t+3)):.1f},{Y(t):.1f}")
b.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{PAPER}" stroke-width="2.5" stroke-dasharray="5 4"/>')
# Re s = 1 line, 1/2 line
b.append(f'<line x1="{X(1):.1f}" x2="{X(1):.1f}" y1="{T}" y2="{T+ph}" stroke="{INK}" stroke-width="2"/>')
b.append(f'<line x1="{X(0.5):.1f}" x2="{X(0.5):.1f}" y1="{T}" y2="{T+ph}" stroke="{INK}" stroke-width="2" stroke-dasharray="8 7"/>')
b.append(f'<line x1="{L}" x2="{L+pw}" y1="{T+ph}" y2="{T+ph}" stroke="{INK}" stroke-width="1.5"/>')
for s,lab in [(0.5,"1/2"),(7/8,"7/8"),(31/32,"31/32"),(1,"1")]:
    b.append(f'<line x1="{X(s):.1f}" x2="{X(s):.1f}" y1="{T+ph}" y2="{T+ph+8}" stroke="{INK}" stroke-width="1.5"/>')
anch={0.5:"middle",7/8:"end",31/32:"end",1:"start"}
offs={0.5:0,7/8:-2,31/32:-6,1:6}
for s,lab in [(0.5,"1/2"),(7/8,"7/8"),(31/32,"31/32"),(1,"1")]:
    b.append(text(X(s)+offs[s],T+ph+32,lab,19,INK,anch[s]))
b.append(text(L+pw/2,T+ph+64,"Re s (real part)",19,MUTED,"middle"))
b.append(text(L-12,T+12,"Im s",18,MUTED,"end"))
# Siegel zero marker on real axis
sz=1-0.012
b.append(f'<g stroke="{PAPER}" stroke-width="3"><line x1="{X(sz)-8:.1f}" y1="{T+ph-20}" x2="{X(sz)+8:.1f}" y2="{T+ph-4}"/><line x1="{X(sz)-8:.1f}" y1="{T+ph-4}" x2="{X(sz)+8:.1f}" y2="{T+ph-20}"/></g>')
# labels on the right
lx=X(1.02)+16
def lab(y,lines,color=INK,indent=28):
    out=""
    for i,l in enumerate(lines):
        out+=text(lx+indent,y+i*24,l,18 if i else 19,color if i==0 else MUTED,weight=650 if i==0 else 400)
    return out
b.append(f'<rect x="{lx}" y="{T+6}" width="16" height="16" fill="{GREEN}"/>')
b.append(lab(T+20,["Cureton–Thorner, 2026","every number field","(Re s > 31/32)"]))
b.append(f'<rect x="{lx}" y="{T+116}" width="16" height="16" fill="url(#hatch)" stroke="{BLUE}" stroke-width="1"/>')
b.append(lab(T+130,["OpenAI, 2026 (claimed)","Dirichlet L-functions","only (Re s > 7/8)"]))
b.append(f'<line x1="{lx}" x2="{lx+16}" y1="{T+234}" y2="{T+234}" stroke="{INK}" stroke-width="2.5" stroke-dasharray="5 4"/>')
b.append(lab(T+240,["Classical region","hugs Re s = 1, thinner","as Im s grows (schematic)"]))
b.append(f'<g stroke="{INK}" stroke-width="3"><line x1="{lx+1}" y1="{T+328}" x2="{lx+15}" y2="{T+342}"/><line x1="{lx+1}" y1="{T+342}" x2="{lx+15}" y2="{T+328}"/></g>')
b.append(lab(T+340,["Siegel zero","a real zero this close","to 1 is now ruled out"]))
b.append(text(X(0.5)+10,T+30,"Riemann hypothesis: all zeros",18,INK))
b.append(text(X(0.5)+10,T+54,"on this line (open)",18,INK))
open('figures/fig-zero-free-regions.svg','w').write(svg("\n".join(b),"Zero-free regions for Dedekind zeta functions"))
print("ok")

# ---------- Figure 4: Erdős 436, the construction ----------
e=json.load(open('scripts/erdos436.json'))
b=[]
b.append(text(60,62,"Erdős 436: a prime that blocks every third number",30,INK,weight=650))
b.append(text(60,100,"Squares modulo p for two primes chosen as in the short proof. Up to N + 2, every number ≡ 2 (mod 3) is forced to be a non-square.",20,MUTED))
L=235; n_cells=45; cw=(W-L-40)/n_cells; ch=46
def row(y,data,N,label1,label2):
    s=text(60,y+20,label1,20,INK,weight=650)+text(60,y+44,label2,16,MUTED)
    sq=set(data["squares"]); ms=set(data["ms"]); fr=data["first_run"]
    for n in range(1,n_cells+1):
        x=L+(n-1)*cw
        fill=GREEN if n in sq else PAPER
        s+=f'<rect x="{x+1:.1f}" y="{y}" width="{cw-2:.1f}" height="{ch}" rx="3" fill="{fill}" stroke="{RULE if n in sq else MUTED}" stroke-width="1.5"/>'
        if n in ms:
            s+=f'<circle cx="{x+cw/2:.1f}" cy="{y+ch/2:.1f}" r="5" fill="{INK}"/>'
        if n==1 or n%5==0:
            s+=text(x+cw/2,y+ch+22,str(n),15,MUTED,"middle")
    xb=L+(N+2)*cw
    s+=f'<line x1="{xb:.1f}" x2="{xb:.1f}" y1="{y-14}" y2="{y+ch+6}" stroke="{INK}" stroke-width="2.5"/>'
    s+=f'<line x1="{xb:.1f}" x2="{xb:.1f}" y1="{y+ch+6}" y2="{y+ch+34}" stroke="{INK}" stroke-width="1" stroke-dasharray="3 3"/>'
    s+=text(xb,y+ch+50,"N + 2",15,INK,"middle")
    x0=L+(fr-1)*cw; x1=L+(fr+2)*cw
    s+=f'<path d="M{x0+2:.1f},{y-8} L{x0+2:.1f},{y-16} L{x1-2:.1f},{y-16} L{x1-2:.1f},{y-8}" fill="none" stroke="{BLUE}" stroke-width="2.5"/>'
    s+=text((x0+x1)/2,y-24,f"first run of three: {fr}",15,BLUE,"middle")
    return s
d10=e["10"]; d22=e["22"]
b.append(row(190,d10,10,"N = 10",f"p = {d10['p']:,}"))
b.append(row(360,d22,22,"N = 22",f"p = {d22['p']:,}"))
ly=520
b.append(f'<rect x="{L}" y="{ly}" width="22" height="22" rx="3" fill="{GREEN}"/>'+text(L+32,ly+17,"a square modulo p",18,INK))
b.append(f'<rect x="{L+260}" y="{ly}" width="22" height="22" rx="3" fill="{PAPER}" stroke="{MUTED}" stroke-width="1.5"/>'+text(L+292,ly+17,"not a square",18,INK))
b.append(f'<circle cx="{L+491}" cy="{ly+11}" r="5" fill="{INK}"/>'+text(L+506,ly+17,"forced non-square: m ≡ 2 (mod 3), m ≤ N + 2",18,INK))
b.append(text(L,ly+62,"p is the first prime with p ≡ 3 modulo 4 × (product of those m). Then the Jacobi symbol (m | p) = (m | 3) = (2 | 3) = −1.",17,MUTED))
b.append(text(L,ly+88,"Any three consecutive numbers contain one ≡ 2 (mod 3), so no run of three squares, or of three even powers, starts at N or below.",17,MUTED))
open('figures/fig-erdos436-blocks.svg','w').write(svg("\n".join(b),"Squares modulo two primes chosen as in the proof of Erdős 436"))
print("fig4 ok")
