"""Build an isometric contribution city from GitHub GraphQL data.
No dependencies beyond Python 3. The offline placeholder never invents activity.
"""
import argparse
import datetime as dt
import html
import json
import math
import os
from pathlib import Path
import urllib.request
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"assets"/"06-city.svg"
QUERY="""query($login:String!) {
  user(login:$login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date weekday contributionCount } }
      }
    }
  }
}"""

def fetch(login, token):
    request=urllib.request.Request("https://api.github.com/graphql",
        data=json.dumps({"query":QUERY,"variables":{"login":login}}).encode(),
        headers={"Authorization":"Bearer "+token,"Content-Type":"application/json",
                 "User-Agent":"ADRSYA-OS-contribution-city"})
    with urllib.request.urlopen(request, timeout=30) as response:
        result=json.load(response)
    if result.get("errors"):
        raise RuntimeError("GitHub GraphQL returned errors; check token permissions and username.")
    user=result["data"]["user"]
    if user is None: raise RuntimeError("GitHub user not found.")
    return user["contributionsCollection"]["contributionCalendar"]

def text(x,y,label,size=14,color="#a4bbbf",weight=400,anchor="start"):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{html.escape(str(label))}</text>'

def poly(vertices,fill,stroke="#101d28"):
    coords=" ".join(f"{x:.2f},{y:.2f}" for x,y in vertices)
    return f'<polygon points="{coords}" fill="{fill}" stroke="{stroke}" stroke-width=".55"/>'

def render(calendar, login):
    pending=calendar is None
    weeks=calendar["weeks"] if calendar else []
    if len(weeks)>54: raise ValueError("Unexpected number of weeks.")
    total=calendar["totalContributions"] if calendar else None
    cells=[]
    for w,week in enumerate(weeks):
        for day in week["contributionDays"]:
            count=int(day["contributionCount"])
            weekday=int(day["weekday"])
            date=dt.date.fromisoformat(day["date"])
            if count<0 or not 0<=weekday<=6: raise ValueError("Unexpected contribution day.")
            cells.append((w,weekday,count,date))
    if calendar is not None and not cells: raise ValueError("Empty contribution calendar.")
    peak=max((c[2] for c in cells),default=0)
    if pending: cells=[(w,d,0,None) for w in range(53) for d in range(7)]
    b=['<svg xmlns="http://www.w3.org/2000/svg" width="900" height="320" viewBox="0 0 900 320" role="img" aria-labelledby="title desc">',
       '<title id="title">ADRSYA contribution city</title>',
       '<desc id="desc">'+("Awaiting first GitHub data sync." if pending else f"Isometric city representing {total} GitHub contributions. Each tile represents one day.")+'</desc>',
       '<style>text{font-family:ui-monospace,SFMono-Regular,Consolas,monospace}@media(prefers-reduced-motion:reduce){.motion{display:none}}</style>',
       '<rect x=".5" y=".5" width="899" height="319" rx="13" fill="#071018" stroke="#24434a"/>',
       text(24,32,"CONTRIBUTION CITY",17,"#64f8c7",700),
       text(876,32,"AWAITING SYNC" if pending else str(total)+" CONTRIBUTIONS",15,"#65d9ff",700,"end"),
       '<path d="M24 48H876" stroke="#24434a"/>']
    # Parallel isometric axes. Weeks progress east; weekdays progress southwest.
    # Paint back-to-front by screen-space depth.
    def xy(w,d): return 110+w*13.8-d*8.2, 142+w*.85+d*7.0
    for w,d,count,date in sorted(cells,key=lambda c:xy(c[0],c[1])[1]):
        x,y=xy(w,d)
        height=0 if count==0 else 7+50*math.log1p(count)/math.log1p(max(1,peak))
        diamond=[(x,y),(x+12,y+.75),(x+4.8,y+7),(x-7.2,y+6.25)]
        label="No data" if pending else f"{date.isoformat()}: {count} contributions"
        b.append("<g><title>"+html.escape(label)+"</title>")
        b.append(poly(diamond,"#172934"))
        if height:
            top=[(a,b-height) for a,b in diamond]
            b.append(poly([top[1],diamond[1],diamond[2],top[2]],"#17655e"))
            b.append(poly([top[2],diamond[2],diamond[3],top[3]],"#103e45"))
            b.append(poly(top,"#64f8c7" if count==peak else "#2ea999"))
        b.append("</g>")
    b.append('<g class="motion" opacity=".5"><path d="M80 228H820" stroke="#65d9ff" stroke-dasharray="3 12"><animate attributeName="stroke-dashoffset" from="30" to="0" dur="5s" repeatCount="indefinite"/></path></g>')
    b.append(text(24,265,"No activity data displayed until the first successful sync." if pending else f"{min(c[3] for c in cells)} — {max(c[3] for c in cells)}",13))
    b.append(text(24,291,"Run Actions → Refresh contribution city" if pending else "Each tower = one day • height = logarithmic contribution count",13))
    b.append(text(876,291,"@"+login,13,"#64f8c7",700,"end"))
    b.append("</svg>")
    return "\n".join(b)+"\n"

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--login",default="R7X-adrsya")
    p.add_argument("--placeholder",action="store_true")
    p.add_argument("--output",type=Path,default=OUT)
    args=p.parse_args()
    token=os.getenv("GH_TOKEN")
    if not args.placeholder and not token: p.error("GH_TOKEN is required for a live sync.")
    content=render(None if args.placeholder else fetch(args.login,token),args.login)
    ET.fromstring(content)  # Validate before replacing existing asset.
    args.output.parent.mkdir(parents=True,exist_ok=True)
    tmp=args.output.with_suffix(".tmp")
    tmp.write_text(content,encoding="utf-8")
    tmp.replace(args.output)
    print("Contribution city saved:",args.output)

if __name__=="__main__":
    main()
