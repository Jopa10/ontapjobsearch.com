"""Render the owner-approved A4 coverage report from one verified publication."""
import argparse
from datetime import date, datetime
import json
import math
from pathlib import Path
import re
from zoneinfo import ZoneInfo

from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import landscape, A4
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.pdfmetrics import stringWidth

FAMILIES = {"admin and office jobs": 0, "finance and accounts jobs": 1,
            "legal assistant and paralegal jobs": 2, "paralegal jobs": 2,
            "marketing jobs": 3, "all roles": 4}

def table_rows(section):
    return [[cell.strip() for cell in line.split("|")[1:-1]]
            for line in section.splitlines() if line.startswith("| ")]

def section(text, name):
    return text.split("## " + name + "\n", 1)[1].split("\n## ", 1)[0]

def count(value):
    value = str(value).replace(",", "").strip()
    return int(value) if value.isdigit() else "CHECK" if value == "CHECK" else None

def jobg8_feed_size(text, day, published):
    """Use only the received total explicitly dated to this publication."""
    match = re.search(r"^\*\*JobG8 jobs received: ([\d,]+)\*\* \(feed date: (\d{4}-\d{2}-\d{2})\)$", text, re.M)
    if match and match.group(2) == str(day):
        received = count(match.group(1))
        if type(received) is int and received >= published:
            return received
    return None

def whatjobs_feed_size(summary, day, published):
    """The optional report-only supplier ledger must be current and consistent."""
    if not isinstance(summary, dict) or summary.get("date") != str(day):
        return None
    raw, distinct, qualified, capped = (summary.get(k) for k in
        ("raw_count", "distinct_count", "qualified_count", "within_cap_count"))
    if all(type(v) is int for v in (raw, distinct, qualified, capped)) and 0 <= published <= capped <= qualified <= distinct <= raw:
        return raw
    return None

def parse_report(text, data, day, sha, whatjobs_summary=None):
    if f"Production source commit: `{sha}`" not in text:
        raise ValueError("Report does not match exact verified source")
    match = re.search(r"^Generated: (.+)$", text, re.M)
    if not match or datetime.fromisoformat(match.group(1)).astimezone(ZoneInfo("Europe/London")).date() != day:
        raise ValueError("Report is not today's publication")
    sitewide = section(text, "SITEWIDE RECONCILIATION")
    summary = dict(row for row in table_rows(sitewide) if len(row)==2)
    total, jobg8, non = [count(summary[k]) for k in ("Unique live jobs", "Unique JobG8 jobs", "Unique non-JobG8 jobs")]
    if total != data["total"] or jobg8 + non != total:
        raise ValueError("Canonical unique inventory does not reconcile")
    # Provider rows count unique published jobs, not overlapping slice placements.
    provider_heading = "### Provider breakdown\n"
    if provider_heading not in sitewide:
        raise ValueError("Missing canonical provider breakdown")
    rows = table_rows(sitewide.split(provider_heading, 1)[1])
    if not rows or rows[0][:2] != ["Provider", "Unique live jobs"]:
        raise ValueError("Missing canonical provider table header")
    providers = {}
    for row in rows[1:]:
        if len(row) != 4 or not row[0] or row[0] in providers or not isinstance(count(row[1]), int):
            raise ValueError("Invalid or duplicate provider count")
        providers[row[0]] = count(row[1])
    if sum(providers.values()) != total or providers.get("JobG8", 0) != jobg8:
        raise ValueError("Canonical provider counts do not reconcile")
    whatjobs = providers.get("WhatJobs", 0)
    other = non - whatjobs
    regions = []
    for row in table_rows(section(text, "LIVE")):
        if len(row)!=9 or row[0]=="Region": continue
        values = [count(row[i]) for i in (1,6,4,5)]
        if any(v is not None for v in values):
            regions.append((row[0],values))
    cities = {}
    city_routes = set()
    for row in table_rows(section(text, "PAGES")):
        if len(row)!=8 or row[:2]!=["Detail","City"]: continue
        _,_,name,category,route,*_ = row
        city_routes.add(route)
        values = cities.setdefault(name,[None]*5)
        key = FAMILIES.get(category.lower())
        if key is None:
            key = {"service-administrator-jobs": 0, "finance-accounts-jobs": 1, "paralegal-jobs": 2, "marketing-jobs": 3}.get(route.rsplit("/",1)[-1])
        if key is None:
            # legacy city routes remain in the city route tally, not core columns.
            continue
        mapping = data["broad"] if key==4 else data["dedicated"]
        if route not in mapping:
            raise ValueError(f"Page missing from exact website snapshot: {route}")
        if values[key] is not None:
            raise ValueError(f"Multiple routes in the same dashboard cell: {name} {category}")
        values[key] = mapping[route]
    if set(data["broad"]) - city_routes or set(data["dedicated"]) - city_routes:
        raise ValueError("Registered city routes missing from publication overview")
    if not regions or not cities:
        raise ValueError("Empty publication matrix")
    legacy = []
    for row in table_rows(section(text,"HEADLINE")):
        if len(row)==9 and row[0]=="Live slice placements":
            legacy = [(label,row[i]) for label,i in (("Support",2),("Sales",3),("HR",7),("Customer Service",8))]
    return {"day":day, "sha":sha, "total":total, "jobg8":jobg8, "non":non, "whatjobs":whatjobs, "other":other,
            "jobg8_feed":jobg8_feed_size(text,day,jobg8), "whatjobs_feed":whatjobs_feed_size(whatjobs_summary,day,whatjobs),
            "regions":regions, "cities":sorted(cities.items(),key=lambda x:x[0].casefold()),
            "city_routes":len(city_routes), "uk":[(r["name"],r["count"]) for r in data["occupations"] if not r["london"]],
            "london":[(r["name"],r["count"]) for r in data["london"]]+[(r["name"],r["count"]) for r in data["occupations"] if r["london"]],
            "legacy":legacy}

def render(d, output):
    W,H=landscape(A4)
    c=canvas.Canvas(str(output),pagesize=(W,H))
    c.setTitle(f"Ontap daily publication overview - {d['day']}")
    ink="#172A39"; muted="#425767"; green="#DCEFE3"; amber="#FFF0C7"; red="#FADDDD"; grey="#EFF2F4"; blue="#E0EDF8"; navy="#15394C"
    def rect(x,y,w,h,col):
        c.setFillColor(HexColor(col)); c.rect(x,y,w,h,fill=1,stroke=0)
    def txt(x,y,s,size=8,bold=False,col=ink,align="left"):
        c.setFont("Helvetica-Bold" if bold else "Helvetica",size); c.setFillColor(HexColor(col))
        {"left":c.drawString,"right":c.drawRightString,"center":c.drawCentredString}[align](x,y,str(s))
    def fit(s,width,size):
        if stringWidth(s,"Helvetica",size)<=width: return s
        while s and stringWidth(s+"…","Helvetica",size)>width: s=s[:-1]
        return s+"…"
    def region_name(s):
        for a,b in (("Greater Manchester - ","Gt Manc: "),("West Midlands - ","W Mids: "),
                    ("Northern Ireland - ","N Ireland: "),("Scotland Central - ","Scot C: "),
                    ("Scotland West - ","Scot W: "),("Merseyside - ","Mersey: "),
                    ("Lancashire - ","Lancs: "),("Cheshire - ","Ches: "),("Yorkshire - ","Yorks: "),
                    ("Wales South - ","S Wales: "),("North Wales - ","N Wales: "),("Cumbria - ","Cumbria: "),
                    ("Manchester & Salford","Manc & Salford"),("Warrington & Halton","Warrington/Halton"),
                    ("Birmingham & Solihull","Bham/Solihull"),("Coventry & Warwickshire","Coventry/Warks"),
                    ("Edinburgh & Lothians","Edin/Lothians"),("Falkirk & Stirling","Falkirk/Stirling"),
                    ("Mersey: St Helens & Knowsley","St Helens/Knowsley"),("Blackpool & Fylde","Blackpool/Fylde")):
            s=s.replace(a,b)
        return s
    m=13; gap=6; cw=(W-2*m-4*gap)/5; xs=[m+i*(cw+gap) for i in range(5)]
    txt(m,H-23,"ONTAP  |  Daily publication overview",19,True,navy)
    txt(W-m,H-21,d["day"].strftime("%A %d %B %Y"),10,True,navy,"right")
    txt(W-m,H-33,"Verified morning production • "+d["sha"][:12],7.5,False,muted,"right")
    top=H-39; sh=35
    vals=[(d["total"],"unique live vacancies"),(d["jobg8"],"JobG8"),(d["whatjobs"],"WhatJobs"),
          (d["other"],"Other sources"),(len(d["regions"]),"core-family regions"),(len(d["cities"]),"cities / towns")]
    # Only the headline cards use six columns. Retain the existing five-column coverage matrix.
    cardw = (W - 2*m - (len(vals)-1)*gap) / len(vals)
    for i,(v,label) in enumerate(vals):
        x = m + i*(cardw+gap)
        rect(x,top-sh,cardw,sh,"#E9F0F3"); txt(x+8,top-17,f"{v:,}",16,True,navy); txt(x+8,top-28,label,7.9,False,muted)
        if label in ("JobG8", "WhatJobs"):
            feed=d["jobg8_feed" if label=="JobG8" else "whatjobs_feed"]
            suffix="n/a" if feed is None else f"{feed:,}"
            txt(x+cardw-7,top-13,"Feed size:",7.2,False,muted,"right")
            txt(x+cardw-7,top-23,suffix,8.1,True,muted,"right")
    title_y=top-sh-17; y0=title_y-5
    txt(xs[0],title_y,f"REGIONS  /  {len(d['regions'])} active core-family markets",9.4,True,navy)
    txt(xs[2],title_y,f"CITIES & TOWNS  /  {len(d['cities'])} locations · {d['city_routes']} city routes (all families)",9.4,True,navy)
    nr=math.ceil(len(d["regions"])/2); nc=math.ceil(len(d["cities"])/3)
    mini_max=max(len(d["uk"]),len(d["london"]))
    rh=min(10.05,(y0-40)/(max(nc+1,nr+1+mini_max+2)))
    if rh<8: raise ValueError("Dashboard has outgrown readable one-page layout")
    font=min(7.35,rh-2)
    def table(x,rows,is_city):
        cols=["A","F","L","M"]+(["Off"] if is_city else [])
        cellw=13.7 if is_city else 16.1; labelw=cw-len(cols)*cellw
        rect(x,y0-rh,cw,rh,navy); txt(x+2,y0-rh+2,"Location",font,True,"#FFFFFF")
        for j,label in enumerate(cols):txt(x+labelw+(j+.5)*cellw,y0-rh+2,label,font,True,"#FFFFFF","center")
        for i,(name,values) in enumerate(rows):
            y=y0-rh*(i+1)
            rect(x,y-rh,cw,rh,"#F7F9FA"); txt(x+2,y-rh+2,fit(name if is_city else region_name(name),labelw-4,font),font)
            for j,n in enumerate(values):
                bg,label,fg=(grey,"–","#80919C") if n is None else (blue,"?","#1E5980") if n=="CHECK" else (red if n==0 else amber if n<6 else green,str(n),ink)
                xx=x+labelw+j*cellw
                rect(xx+.28,y-rh+.35,cellw-.55,rh-.7,bg);txt(xx+cellw/2,y-rh+2,label,font,False,fg,"center")
    for i in range(2):table(xs[i],d["regions"][i*nr:(i+1)*nr],False)
    for i in range(3):table(xs[i+2],d["cities"][i*nc:(i+1)*nc],True)
    yy=y0-(nr+1)*rh-5
    def mini(x,title,items):
        rect(x,yy-rh,cw,rh,navy); txt(x+3,yy-rh+2,title,font,True,"#FFFFFF")
        for i,(name,v) in enumerate(items):
            y=yy-(i+2)*rh; rect(x,y,cw,rh,"#F1F5F7" if i%2==0 else "#FFFFFF")
            txt(x+3,y+2,fit(name,cw-25,font),font); txt(x+cw-3,y+2,v,font,True,navy,"right")
    mini(xs[0],"OCCUPATIONS / UK",d["uk"]); mini(xs[1],"LONDON / extra live pages",d["london"])
    for x,(bg,label) in zip([m,m+41,m+81,m+177,m+275],[(green,"6+"),(amber,"1-5"),(red,"0 on live page"),(grey,"No dedicated page"),(blue,"? count requires check")]):
        rect(x,25,10,8,bg); txt(x+13,25.6,label,7,False,muted)
    txt(W-m,25.6,"A Admin · F Finance · L Legal · M Marketing · Off General office",7.5,True,navy,"right")
    txt(m,15,"Regional counts from verified overview; dedicated city, Off (including nearby), occupation and London views use the exact website counting functions.",6.8,False,muted)
    txt(m,6,"Legacy regional placements: "+" · ".join(f"{k} {v}" for k,v in d["legacy"])+". Views overlap; do not sum.",6.6,False,muted)
    c.showPage();c.save()

def main():
    p=argparse.ArgumentParser(); p.add_argument("--report",type=Path,required=True); p.add_argument("--counts",type=Path,required=True)
    p.add_argument("--date",type=date.fromisoformat,required=True); p.add_argument("--sha",required=True); p.add_argument("--output",type=Path,required=True)
    p.add_argument("--whatjobs-summary",type=Path)
    a=p.parse_args()
    summary=None
    if a.whatjobs_summary is not None:
        try:
            summary=json.loads(a.whatjobs_summary.read_text(encoding="utf-8"))
        except (OSError,ValueError):
            print("Optional WhatJobs feed size unavailable; report will show n/a.")
    d=parse_report(a.report.read_text(),json.loads(a.counts.read_text()),a.date,a.sha,summary)
    render(d,a.output)
    print(f"One-page A4: {d['total']} unique jobs; {len(d['regions'])} regions; {len(d['cities'])} cities")
if __name__=="__main__": main()
