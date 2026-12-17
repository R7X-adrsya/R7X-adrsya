"""Generate the original ADRSYA OS visual assets. No external dependencies."""
from pathlib import Path
from html import escape
import random

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
ASSETS.mkdir(exist_ok=True)
INK="#071018"; PANEL="#101d28"; LINE="#24434a"; MINT="#64f8c7"; CYAN="#65d9ff"; MUTED="#8ba5aa"; WHITE="#e8f6f3"; AMBER="#ffcb73"

def txt(x,y,s,size=14,color=WHITE,weight=400,anchor="start",extra=""):
    return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" {extra}>{escape(s)}</text>'
def rect(x,y,w,h,fill=PANEL,stroke=LINE,rx=8,extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" {extra}/>'
def path(d,stroke=LINE,width=1,extra=""):
    return f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{width}" {extra}/>'
def circle(x,y,r,fill=MINT,extra=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" {extra}/>'
def save(name,w,h,title,desc,body,defs=""):
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">
<title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc>
<defs>{defs}</defs>
<style>text{{font-family:ui-monospace,SFMono-Regular,Consolas,'Liberation Mono',monospace}} @media(prefers-reduced-motion:reduce){{.motion{{display:none}}}}</style>
{rect(0.5,0.5,w-1,h-1,INK,LINE,13)}
{body}
</svg>'''
    (ASSETS/name).write_text(svg+"\n",encoding="utf-8")

# 01 / Signature boot screen. Static wordmark remains visible throughout.
rng=random.Random(73)
b=path("M24 52H876")+txt(26,33,"ADRSYA SYSTEMS  /  PERSONAL SECURITY CONSOLE",13,MINT,700)+txt(873,33,"●  ONLINE",13,MINT,700,"end")
b+='<g clip-path="url(#rain-field)">'
for i in range(33):
    x=26+i*26
    y=rng.randint(63,120)
    chars="".join(rng.choice("01") for _ in range(8))
    b+=f'<g opacity=".16" class="motion"><animateTransform attributeName="transform" type="translate" values="0 -115;0 240" dur="{rng.uniform(3,8):.2f}s" begin="-{rng.uniform(0,8):.2f}s" repeatCount="indefinite"/>'
    for j,c in enumerate(chars): b+=txt(x,y+j*15,c,13,MINT)
    b+="</g>"
b+="</g>"
b+=rect(25,70,850,167,"#09161d","none",8, 'opacity=".48"')
b+=path("M48 101V91H71 M829 91H852V101 M48 204V215H71 M829 215H852V204",MINT,2)
b+=txt(450,103,"IDENTITY RECONSTRUCTED  /  R7X",13,CYAN,700,"middle")
b+=txt(450,160,"ADRSYA",65,"#97b9b4",700,"middle",'letter-spacing="10"')
b+='<g clip-path="url(#reveal)" class="motion">'+txt(450,160,"ADRSYA",65,WHITE,700,"middle",'letter-spacing="10"')+'</g>'
b+=f'<g class="motion" opacity=".35">{txt(450,160,"ADRSYA",65,MINT,700,"middle",'letter-spacing="10"')}<animateTransform attributeName="transform" type="translate" values="0 0;0 0;4 0;-3 0;0 0;0 0" keyTimes="0;.58;.61;.64;.67;1" dur="6s" repeatCount="indefinite"/></g>'
b+=txt(450,191,"THE INVISIBLE OPERATOR",20,MINT,700,"middle",'letter-spacing="3"')
b+=f'<rect x="46" y="91" width="808" height="2" fill="url(#scan)" class="motion"><animate attributeName="y" values="91;215;91" dur="7s" repeatCount="indefinite"/></rect>'
b+=path("M24 249H876")+txt(26,270,"KISHORE KUMAR K",16,WHITE,700)+txt(874,270,"CYBERSECURITY  /  CTF  /  CLOUD",13,MUTED,400,"end")
save("01-identity.svg",900,288,"ADRSYA OS — The Invisible Operator","Animated binary rain, scan line and subtle glitch reveal the ADRSYA identity.",b,'<linearGradient id="scan"><stop stop-color="#64f8c7" stop-opacity="0"/><stop offset=".5" stop-color="#64f8c7"/><stop offset="1" stop-color="#64f8c7" stop-opacity="0"/></linearGradient><clipPath id="reveal"><rect x="250" y="110" width="400" height="70"><animate attributeName="width" values="0;400;400;0" keyTimes="0;.25;.94;1" dur="8s" repeatCount="indefinite"/></rect></clipPath><clipPath id="rain-field"><rect x="24" y="54" width="852" height="186" rx="8"/></clipPath>')

# 02 / Operator + radar
b=txt(24,32,"OPERATOR DOSSIER",17,MINT,700)+txt(875,32,"SIMULATED RADAR",12,MUTED,400,"end")+path("M24 48H876")
b+=rect(24,65,470,238)+rect(510,65,366,238)
b+=txt(45,98,"KISHORE KUMAR K",25,WHITE,700)+txt(45,124,"ALIAS / R7X-adrsya",15,CYAN)
for y,a,v in [(163,"FOCUS","VAPT • Vulnerability research"),(194,"ARENA","CTF • Responsible disclosure"),(225,"SYSTEMS","Linux • AWS • Web security"),(256,"MODE","Learn / Break / Secure")]:
    b+=txt(45,y,a,13,MUTED,700)+txt(150,y,v,15,WHITE)
cx,cy=693,183
for r in [27,54,81,104]: b+=circle(cx,cy,r,"none",f'stroke="{LINE}"')
b+=path("M589 183H797 M693 79V287 M619 109L767 257 M619 257L767 109")
b+=f'<g class="motion"><path d="M693 183 L693 79 A104 104 0 0 1 793 155 Z" fill="{MINT}" opacity=".13"/>{path("M693 183L793 155",MINT,2)}<animateTransform attributeName="transform" type="rotate" from="0 693 183" to="360 693 183" dur="8s" repeatCount="indefinite"/></g>'
for x,y in [(651,127),(750,150),(716,242),(624,207)]:
    b+=circle(x,y,3,MINT)+f'<circle cx="{x}" cy="{y}" r="5" fill="none" stroke="{MINT}" class="motion"><animate attributeName="r" values="5;13;5" dur="3s" repeatCount="indefinite"/><animate attributeName="opacity" values=".75;0;.75" dur="3s" repeatCount="indefinite"/></circle>'
b+=circle(cx,cy,4,CYAN)+txt(693,295,"MONITOR / DEMO",12,MUTED,400,"middle")
save("02-radar.svg",900,322,"Operator dossier and radar","Personal identity and skill focus with a decorative rotating radar; no live scanning.",b)

# 03 / Project network: nodes and moving packets
b=txt(24,32,"PROJECT TOPOLOGY",17,MINT,700)+txt(875,32,"R7X / BUILD JOURNAL",12,MUTED,400,"end")+path("M24 48H876")
nodes=[(24,70,"CIVICCONNECT","Municipal grievance platform"),(590,70,"URL VERIFIER","Download integrity checks"),(24,233,"COLLEGE PORTAL","On-prem MERN deployment"),(590,233,"AWS SERVERLESS","Lambda workshop project")]
for x,y,t,sub in nodes:
    edge=x+286 if x==24 else x
    sy=y+40
    d=f"M450 190 H{365 if x==24 else 535} V{sy} H{edge}"
    b+=path(d,LINE,2,'stroke-dasharray="5 5"')
    b+=f'<circle r="4" fill="{MINT}" class="motion"><animateMotion path="{d}" dur="{3+(y%4)}s" repeatCount="indefinite"/></circle>'
    b+=rect(x,y,286,80)+txt(x+15,y+29,t,17,WHITE,700)+txt(x+15,y+53,sub,13,MUTED)+circle(x+270,y+16,3,MINT)
b+=f'<polygon points="450,125 512,156 512,224 450,255 388,224 388,156" fill="#102b2d" stroke="{MINT}" stroke-width="2"/>'
b+=txt(450,188,"R7X",29,MINT,700,"middle")+txt(450,211,"CORE",12,CYAN,700,"middle")
b+=txt(450,345,"Security research • practical engineering • cloud systems",14,MUTED,400,"middle")
save("03-network.svg",900,365,"Animated project topology","Data packets travel between four project nodes and the R7X core.",b)

# 04 / Achievement dossier
b=txt(24,32,"DECLASSIFIED MISSION RECORDS",17,MINT,700)+txt(875,32,"OPERATOR / R7X",12,MUTED,400,"end")+path("M24 48H876")
files=[("1ST PLACE","Shadow Apocalypse CTF 2025","SRM Tiruchirappalli",AMBER),("AIR 15","INCTF 2026 Finals","Team SPIRIT",MINT),("RANK 56","ApoorvCTF 2026","Team Koun no Hao",CYAN),("CERT-In","Vulnerability disclosure","Acknowledgement received",MINT)]
for i,(rank,heading,sub,color) in enumerate(files):
    x=24+(i%2)*432;y=67+(i//2)*115
    b+=rect(x,y,420,103)+rect(x+12,y+13,9,77,color,"none",2)
    b+=txt(x+33,y+32,rank,22,color,700)+txt(x+33,y+57,heading,17,WHITE,700)+txt(x+33,y+81,sub,14,MUTED)
    b+=f'<g class="motion">{circle(x+399,y+19,3,color)}<animate attributeName="opacity" values=".35;1;.35" dur="{2+i*.4}s" repeatCount="indefinite"/></g>'
b+=txt(24,310,"Records shared by operator • achievements, not skill ratings",13,MUTED)
save("04-dossier.svg",900,328,"Achievement files","CTF results and CERT-In acknowledgement, presented as declassified mission records.",b)

# 05 / Pixel-art workstation
b=txt(24,32,"THE NIGHT SHIFT",17,MINT,700)+txt(875,32,"ILLUSTRATED WORKSPACE",12,MUTED,400,"end")+path("M24 48H876")
b+=rect(24,60,852,269,"#0c1523",LINE)
# city window
b+=rect(47,79,201,153,"#111d35","#29445b",0)
rng=random.Random(9)
b+='<g clip-path="url(#window)">'
for x in range(52,245,19):
    h=rng.randint(25,87)
    b+=rect(x,227-h,16,h,"#182a43","none",0)
    for y in range(231-h,223,12):
        if rng.random()>.35:b+=rect(x+4,y,4,4,CYAN,"none",0,'opacity=".55"')
b+="</g>"
# Pixel rain moving down the window, clipped to the pane.
b+='<g clip-path="url(#window)">'
for i in range(18):
    x=52+(i*23)%190; y=83+(i*37)%120
    b+=f'<path d="M{x} {y}l-3 11" stroke="{CYAN}" opacity=".28" class="motion"><animateTransform attributeName="transform" type="translate" values="0 -130;0 146" dur="{1.6+(i%5)*.3}s" begin="-{i*.2}s" repeatCount="indefinite"/></path>'
b+="</g>"
b+=path("M147 79V232 M47 155H248","#29445b",3)
# neon sign
b+=txt(450,91,"R7X // RESEARCH LAB",17,MINT,700,"middle")
# monitors
for x,w in [(275,149),(443,175),(637,150)]:
    b+=rect(x,110,w,106,"#172733","#42636b",3)+rect(x+7,117,w-14,89,"#070f17","none",0)
    b+=rect(x+w//2-5,216,10,18,"#425361","none",0)+rect(x+w//2-25,231,50,4,"#425361","none",0)
    for i in range(5):
        b+=rect(x+15,130+i*13,random.Random(x+i).randint(25,w-28),3,MINT if i%2==0 else CYAN,"none",0,f'opacity="{.3+i*.1}"')
    b+=f'<rect x="{x+14}" y="126" width="{w-28}" height="2" fill="{MINT}" opacity=".8" class="motion"><animate attributeName="y" values="126;202;126" dur="{4+x%3}s" repeatCount="indefinite"/></rect>'
# desk
b+=rect(250,237,565,11,"#405361","none",0)+rect(260,248,13,73,"#253746","none",0)+rect(790,248,13,73,"#253746","none",0)
b+=rect(644,229,71,7,"#8c6570","none",0)+rect(736,215,18,22,"#a67a55","none",0)+rect(754,220,7,10,"none","#a67a55",0)
# seated operator silhouette
b+=f'<path d="M471 231V212H482V188H496V174H533V187H545V210H556V231H574V255H582V292H455V255H463V231Z" fill="#253b48" stroke="#506b78" stroke-width="2"/>'
b+=rect(496,183,37,24,"#0c1623","none",0)+rect(502,190,25,3,MINT,"none",0)
b+=rect(470,264,99,57,"#101d29","#455763",3)
b+=rect(482,274,75,6,"#365362","none",0)
# terminal cursor
b+=f'<rect x="696" y="192" width="7" height="7" fill="{MINT}" class="motion"><animate attributeName="opacity" values="1;1;0;0;1" keyTimes="0;.45;.5;.95;1" dur="1.6s" repeatCount="indefinite"/></rect>'
b+=txt(24,352,"Explore. Understand. Secure.",14,MUTED)+txt(876,352,"SESSION / OPEN",13,MINT,700,"end")
save("05-workspace.svg",900,370,"Pixel-art hacker workspace","An original illustrated nighttime research desk with animated monitor scanning and blinking terminal cursor.",b,'<clipPath id="window"><rect x="47" y="79" width="201" height="153"/></clipPath>')
