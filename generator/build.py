# -*- coding: utf-8 -*-
import os, json, shutil, re, html
from data import *
OUT='site'; SRC='src'
E=html.escape
def J(o): return json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
IC={
 'scan':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="12" rx="2"/><path d="M7 20h10M12 16v4M6 11l3-3 3 3 3-4 3 3"/></svg>',
 'oil':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 14h9l5-4 4 1-3 6H6a3 3 0 0 1-3-3z"/><path d="M7 10V8h4v2M21 15c0 1.5-1 2-1 3"/></svg>',
 'brake':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="1.5"/><path d="M5 6.5A9 9 0 0 0 5 17.5M19 6.5a9 9 0 0 1 0 11"/></svg>',
 'steer':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="2.5"/><path d="M3.5 10.5l6.2 1M20.5 10.5l-6.2 1M12 14.5V21"/></svg>',
 'battery':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="7" width="18" height="12" rx="2"/><path d="M7 7V5h3v2M14 7V5h3v2M7 13h3M15.5 11.5v3M14 13h3"/></svg>',
 'engine':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 10v6h2l2 2h7l2-3h2v3h2V9h-2v3h-2l-2-3h-2V7H9v2H7l-1 1z"/><path d="M10 7V5h4"/></svg>',
 'ac':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 2v20M4.9 7l14.2 10M4.9 17L19.1 7M9 4l3 2 3-2M9 20l3-2 3 2"/></svg>',
 'sos':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l9 16H3z"/><path d="M12 10v4M12 17h.01"/></svg>',
 'phone':'<svg viewBox="0 0 24 24" fill="currentColor"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg>',
 'text':'<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 3C6.5 3 2 6.6 2 11c0 2.4 1.3 4.6 3.4 6.1L4.5 21l4.3-2.4c1 .3 2.1.4 3.2.4 5.5 0 10-3.6 10-8s-4.5-8-10-8z"/></svg>',
 'mail':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>',
 'check':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>',
 'dbl':'<svg viewBox="0 0 28 16" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M2 9l4 4 9-10M12 12l1 1 9-10"/></svg>',
 'pin':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s7-7.5 7-13A7 7 0 0 0 5 9c0 5.5 7 13 7 13z"/><circle cx="12" cy="9" r="2.5"/></svg>',
 'clock':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 'card':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2.5" y="5" width="19" height="14" rx="2"/><path d="M2.5 10h19M6 15h4"/></svg>',
 'van':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M2 16V7h12l4 4h3v5z"/><circle cx="7" cy="17" r="2" fill="currentColor"/><circle cx="17" cy="17" r="2" fill="currentColor"/></svg>',
 'grid':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="4" y="4" width="7" height="7" rx="2"/><rect x="13" y="4" width="7" height="7" rx="2"/><rect x="4" y="13" width="7" height="7" rx="2"/><rect x="13" y="13" width="7" height="7" rx="2"/></svg>',
 'cam':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/></svg>',
 'down':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M6 9l6 6 6-6"/></svg>',
 'up':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M6 15l6-6 6 6"/></svg>',
 'left':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M15 5l-7 7 7 7"/></svg>',
 'right':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M9 5l7 7-7 7"/></svg>',
 'menu':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h10"/></svg>',
 'send':'<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 4l7 7h-5v9h-4v-9H5z"/></svg>',
 'wrench':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14.7 6.3a4 4 0 0 0 5 5l-9.4 9.4a2.1 2.1 0 0 1-3-3z"/><path d="M14.7 6.3L17 4l3 3-2.3 2.3"/></svg>',
}
SMS=f"sms:{TEL}"; TELH=f"tel:{TEL}"
def btn_call(cls='or bub',label=None): return f'<a class="btn {cls}" href="{TELH}">{IC["phone"]}<span>{label or "Call "+PHONE}</span></a>'
def btn_text(cls='lt',label=None): return f'<a class="btn {cls}" href="{SMS}">{IC["text"]}<span>{label or "Text us"}</span></a>'
def img(key,cls='',eager=False,sizes='(max-width:700px) 90vw, 40vw',extra=''):
    f,alt,cap,w,h=P[key]
    ld='loading="eager" fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<img class="{cls}" src="img/{f}-800.webp" srcset="img/{f}-800.webp 800w, img/{f}.webp {w}w" sizes="{sizes}" width="{w}" height="{h}" alt="{E(alt)}" {ld} decoding="async"{extra}>'
NAV=[('services.html','Services'),('reviews.html','Reviews'),('photos.html','Photos'),('service-area.html','Service Area'),('contact.html','Contact')]
def header(cur):
    dd=''.join(f'<a href="services/{s["slug"]}.html"><span class="ico" style="{icostyle(i)}">{IC[s["icon"]]}</span><span><b>{E(s["name"])}</b><small>{E(s["short"])}</small></span></a>' for i,s in enumerate(S))
    links=''
    for h,l in NAV:
        ac=' aria-current="page"' if cur==h else ''
        if h=='services.html':
            links+=f'<div class="dd"><a href="{h}"{ac}>{l}</a><button class="dd-btn" type="button" aria-expanded="false" aria-label="Show all services">{IC["down"]}</button><div class="dd-panel">{dd}</div></div>'
        else: links+=f'<a href="{h}"{ac}>{l}</a>'
    msub=''.join(f'<a href="services/{s["slug"]}.html">{E(s["name"])}</a>' for s in S)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="hd"><div class="wrap"><a class="brand" href="index.html" aria-label="{E(NAME)} home"><img src="img/emblem-light.svg" alt="" width="44" height="44"><span><b>MATT’S</b><small>MOBILE MECHANICS</small></span></a>
<nav class="nav" aria-label="Main">{links}</nav>
<div class="hd-r"><span class="status" data-status>Open 8 AM–12 AM</span><span class="batt" aria-hidden="true"><i><b></b></i><span data-batt>0%</span></span>{btn_text('lt t','Text')}{btn_call('or','Call')}<button class="mtog" type="button" aria-expanded="false" aria-controls="mnav" aria-label="Menu">{IC["menu"]}</button></div></div></header>
<nav class="mnav" id="mnav" aria-label="Mobile"><a href="index.html">Home</a><button class="acc" type="button" aria-expanded="false">Services ▾</button><div class="sub" hidden><a href="services.html">All services</a>{msub}</div><a href="reviews.html">Reviews</a><a href="photos.html">Photos</a><a href="service-area.html">Service Area</a><a href="contact.html">Contact</a><div class="ctas">{btn_call()}{btn_text()}</div><p class="status" data-status style="margin-top:14px">Open 8 AM–12 AM</p></nav>'''
def icostyle(i):
    pal=[('#FF7A45','#E03C0A'),('#F7F5F1','#C9C3B8'),('#2A303A','#101318'),('#2EC4B6','#14877D'),('#3BDB86','#1E9E5A'),('#8A9099','#4A5059'),('#5AB8F0','#1C6FB0'),('#FF5A5F','#C81E2B')]
    a,b=pal[i%8]; col='color:#101318;' if i==1 else ''
    return f'--a1:{a};--a2:{b};{col}'
def footer():
    sv=''.join(f'<li><a href="services/{s["slug"]}.html">{E(s["name"])}</a></li>' for s in S)
    return f'''<section class="cta-band" aria-labelledby="cta-h"><div class="gw" aria-hidden="true">CALL · TEXT</div><div class="wrap">
<p class="kick" style="justify-content:center">Open till midnight · 7 days</p>
<h2 id="cta-h">{{CTA}}</h2><p class="lead">{{CTASUB}}</p>
<div class="ctas">{btn_call('or bub xl')}{btn_text('lt xl','Text (352) 268-6477')}</div>
<div class="slide2call"><span class="txt" aria-hidden="true">slide to call</span><a class="knob" href="{TELH}" aria-label="Call {PHONE}">{IC["phone"]}</a></div>
</div></section>
<footer class="ft"><div class="wrap"><div class="cols">
<div class="fb"><a class="brand" href="index.html"><img src="img/emblem.svg" alt="" width="44" height="44"><span><b>MATT’S</b><small>MOBILE MECHANICS</small></span></a><p style="margin-top:16px">Mobile diagnostics and auto repair that come to your home, driveway, workplace or roadside across Crystal River and Citrus County, Florida.</p><p>Based in Crystal River, FL {ZIP}</p></div>
<div><h4>Services</h4><ul>{sv}</ul></div>
<div><h4>Pages</h4><ul><li><a href="index.html">Home</a></li><li><a href="services.html">All services</a></li><li><a href="reviews.html">Reviews</a></li><li><a href="photos.html">Photos</a></li><li><a href="service-area.html">Service area</a></li><li><a href="contact.html">Contact</a></li></ul></div>
<div><h4>Call or text</h4><a class="big" href="{TELH}">{PHONE}</a><p><a href="mailto:{EMAIL}">{EMAIL}</a></p><p>Open every day<br>8:00 AM – 12:00 AM</p><p>Zelle · Cash App · Cash · Credit &amp; debit</p><p><a href="{GMAPS}" rel="noopener">Find us on Google Maps</a></p></div>
</div><div class="legal"><span>© <span data-year>2026</span> {E(LEGAL)}. Crystal River, Florida.</span><span>psst… type “wrench”</span></div></div></footer>
<div class="mbar">{btn_call('or','Call')}{btn_text('lt','Text')}</div>
<div class="demo">Design preview by RGWebD <button type="button" aria-label="Dismiss design preview label">×</button></div>'''
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wdth,wght@12..96,75..100,300..800&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600;700&display=swap" rel="stylesheet">'
def biz():
    return {"@type":"AutoRepair","@id":BASE+"#business","name":NAME,"legalName":LEGAL,"url":BASE,"telephone":"+1-352-268-6477","email":EMAIL,
     "image":BASE+"img/porsche.webp","logo":BASE+"img/logo-h-light.png",
     "address":{"@type":"PostalAddress","addressLocality":CITY,"addressRegion":REGION,"postalCode":ZIP,"addressCountry":"US"},
     "areaServed":[{"@type":"City","name":t+", FL"} for t,_,_ in TOWNS]+[{"@type":"AdministrativeArea","name":c+", FL"} for c in COUNTIES],
     "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],"opens":"08:00","closes":"23:59"}],
     "paymentAccepted":"Zelle, Cash App, Cash, Credit Card, Debit Card","sameAs":[GMAPS],
     "aggregateRating":{"@type":"AggregateRating","ratingValue":RATING,"reviewCount":COUNT,"bestRating":"5","worstRating":"1"}}
def page(path,title,desc,body,cur='',ld=None,cta=("Broke down? Text us.","Tell us the year, make and model, what it’s doing and where it’s parked. We’ll take it from there."),crumbs=None,home=False):
    depth=path.count('/'); pre='../'*depth
    canon=BASE+('' if path=='index.html' else path)
    graph=[biz()]
    if crumbs: graph.append({"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":BASE+(u if u!='index.html' else '')} for i,(n,u) in enumerate(crumbs)]})
    if ld: graph+=ld
    f=footer().replace('{CTA}',E(cta[0])).replace('{CTASUB}',E(cta[1]))
    intro=''
    if home:
        intro=f'<div class="lock" hidden aria-hidden="true"><button class="sk" type="button">Skip</button><div class="lt">8:00</div><div class="ld"></div><div class="ln"><img src="img/emblem.svg" alt=""><b>MATT’S MOBILE MECHANICS <small>now</small></b><span>We come to you. Call or text {PHONE}.</span></div><div class="sw"></div></div>'
    h=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{BASE}img/og.jpg"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#101318">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml"><link rel="icon" href="img/favicon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="img/favicon-180.png">
{FONTS}<link rel="stylesheet" href="styles.css">
<script type="application/ld+json">{J({"@context":"https://schema.org","@graph":graph})}</script></head>
<body>{intro}{header(cur)}<main id="main">{body}</main>{f}<script src="script.js" defer></script></body></html>'''
    if depth:
        h=re.sub(r'(href|src)="(?!https?:|#|mailto:|tel:|sms:|data:|\.\./|/)([^"]+)"',lambda m:f'{m.group(1)}="{pre}{m.group(2)}"',h)
        h=re.sub(r'srcset="([^"]+)"',lambda m:'srcset="'+', '.join(pre+x.strip() for x in m.group(1).split(','))+'"',h)
    os.makedirs(os.path.dirname(os.path.join(OUT,path)) or OUT,exist_ok=True)
    open(os.path.join(OUT,path),'w').write(h)
def crumbs_html(cr):
    return '<nav class="crumbs" aria-label="Breadcrumb">'+' <span aria-hidden="true">/</span> '.join(f'<a href="{u}">{E(n)}</a>' if i<len(cr)-1 else f'<span aria-current="page">{E(n)}</span>' for i,(n,u) in enumerate(cr))+'</nav>'
def rv_card(k):
    n,a,t=R[k]
    return f'<figure class="rv"><div class="who"><span class="av" aria-hidden="true">{E(n[0].upper())}</span><span>{E(n)}<small>Google review · {E(a)}</small></span></div><blockquote class="rq">{E(rtext(k))}</blockquote></figure>'
def rv_scroller(keys,dark=False):
    return f'<div class="rv-scroller" role="region" aria-roledescription="carousel" aria-label="Customer reviews"><div class="rv-track">{"".join(rv_card(k) for k in keys)}</div><div class="rv-ctl wrap"><button type="button" data-rv="-1" aria-label="Previous reviews">{IC["left"]}</button><button type="button" data-rv="1" aria-label="Next reviews">{IC["right"]}</button></div></div>'
def sky_layers():
    return '<div class="sky-stars" aria-hidden="true"></div><div class="sky-orb" aria-hidden="true"></div><div class="coast" aria-hidden="true"><svg viewBox="0 0 1440 300" preserveAspectRatio="none"><path fill="#101318" opacity=".18" d="M0 190 C160 150 260 205 420 175 S700 130 860 170 1180 140 1440 160 V300 H0Z"/><path fill="#101318" d="M0 250 C120 236 220 256 380 244 S640 222 820 240 1120 226 1440 238 V300 H0Z"/></svg></div>'
def phone(keys,small=False,label='Job photos'):
    sl=''
    for i,k in enumerate(keys):
        f,alt,cap,w,h=P[k]
        sl+=f'<img class="{"on" if i==0 else ""}" src="img/{f}-800.webp" width="{w}" height="{h}" alt="{E(alt)}" data-cap="{E(cap)}" data-sub="Photo · {E(cap)}" {"loading=\"eager\" fetchpriority=\"high\"" if i==0 else "loading=\"lazy\""} decoding="async">'
    c0=P[keys[0]][2]
    ctl='' if len(keys)<2 else f'<div class="pctl"><button type="button" data-pnav="-1" aria-label="Previous photo">{IC["up"]}</button><button type="button" data-pnav="1" aria-label="Next photo">{IC["down"]}</button></div>'
    return f'''<div class="phone{' sm' if small else ''}" data-phone role="region" aria-roledescription="carousel" aria-label="{E(label)}"><div class="scr">
<div class="sbar"><span data-clock>8:00</span><span class="isl"></span><span class="ic"><svg viewBox="0 0 18 12"><rect x="0" y="8" width="3" height="4" rx="1"/><rect x="5" y="5" width="3" height="7" rx="1"/><rect x="10" y="2" width="3" height="10" rx="1"/><rect x="15" y="0" width="3" height="12" rx="1"/></svg><svg viewBox="0 0 26 12"><rect x=".5" y=".5" width="22" height="11" rx="3" fill="none" stroke="currentColor"/><rect x="2" y="2" width="17" height="8" rx="1.5"/><rect x="23.5" y="4" width="2" height="4" rx="1"/></svg></span></div>
<div class="chd"><img src="img/emblem.svg" alt=""><b>Matt’s Mobile Mechanics</b><small>{E(label)}</small></div>
<div class="thread"><div class="msg in">We come to you. Here’s a few from the road:</div><div class="msg ph"><div class="slides">{sl}</div><span class="cap"><span data-cap aria-live="polite">{E(c0)}</span><small data-capsub>Photo · {E(c0)}</small></span></div><div class="typing" aria-hidden="true"><i></i><i></i><i></i></div></div>
<div class="cbar"><span>Text Matt’s…</span><a href="{SMS}" aria-label="Text {PHONE}">{IC["send"]}</a></div>
</div></div>{ctl}'''
import math
def dial():
    def pt(a,r): a=math.radians(a); return 200+r*math.sin(a),200-r*math.cos(a)
    x1,y1=pt(120,170); x2,y2=pt(359.9,170)
    ticks=''
    for h in range(24):
        a=h*15; r1=182 if h%6 else 176; xa,ya=pt(a,r1); xb,yb=pt(a,192)
        ticks+=f'<line x1="{xa:.1f}" y1="{ya:.1f}" x2="{xb:.1f}" y2="{yb:.1f}" stroke="#5E6570" stroke-width="{3 if h%6==0 else 1.5}" stroke-linecap="round"/>'
    lab=''
    for h,t in [(0,'12 AM'),(6,'6 AM'),(12,'12 PM'),(18,'6 PM'),(8,'8 AM')]:
        xa,ya=pt(h*15,146 if h!=8 else 140)
        lab+=f'<text x="{xa:.1f}" y="{ya+4:.1f}" text-anchor="middle" fill="{"#F94F19" if h==8 else "#9AA1AB"}" font-family="JetBrains Mono, monospace" font-size="{13 if h!=8 else 14}" font-weight="700">{t}</text>'
    return f'''<div class="dial"><svg viewBox="0 0 400 400" role="img" aria-label="24-hour dial: open from 8 AM to 12 AM midnight, every day">
<circle cx="200" cy="200" r="170" fill="none" stroke="#232A33" stroke-width="22"/>
<path d="M{x1:.1f} {y1:.1f} A170 170 0 1 1 {x2:.1f} {y2:.1f}" fill="none" stroke="url(#dg)" stroke-width="22" stroke-linecap="round"/>
<defs><linearGradient id="dg" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#FFB08A"/><stop offset="1" stop-color="#F94F19"/></linearGradient></defs>
{ticks}{lab}<g class="needle"><line x1="200" y1="200" x2="200" y2="52" stroke="#19B3A6" stroke-width="5" stroke-linecap="round"/><circle cx="200" cy="52" r="8" fill="#19B3A6"/></g><circle cx="200" cy="200" r="12" fill="#F7F5F1"/></svg>
<div class="ctr"><b data-openword>Open</b><small data-clock-ap>8:00 AM</small><small data-left>Crystal River time</small></div></div>'''
def screentime():
    days=['M','T','W','T','F','S','S']
    bars=''.join(f'<div class="bc"><div class="b" style="--h:66.667%"></div><span>{d}</span></div>' for d in days)
    ax=''.join(f'<span class="ax" style="bottom:{p}%">{t}</span>' for p,t in [(33.333,'8 AM'),(66.667,'4 PM'),(100,'12 AM')])
    return f'''<div class="st-card"><div class="t"><div><small>OPEN HOURS · THIS WEEK</small><br><b>16 h a day</b></div><small>8 AM → 12 AM<br>Mon–Sun</small></div>
<div class="bars" role="img" aria-label="Open 8 AM to 12 AM, Monday through Sunday">{ax}{bars}<div class="now"><em>Now</em></div></div><div style="height:30px"></div></div>'''
def odo(v,label):
    return f'<div class="odo-c" data-odo-wrap><div class="odo" data-odo="{v}">{v}</div><span class="sr">{v} {E(label)}</span><small>{E(label)}</small></div>'
def compose(pre=None):
    sv=''.join(f'<label class="chip"><input type="checkbox" name="svc" value="{s["slug"]}" data-label="{E(s["name"])}"><span>{E(s["name"])}</span></label>' for s in S)
    sv+='<label class="chip"><input type="checkbox" name="svc" value="unsure" data-label="Not sure yet"><span>Not sure yet</span></label>'
    tw=''.join(f'<label class="chip"><input type="radio" name="town" value="{t}"><span>{t}</span></label>' for t,_,_ in TOWNS)+'<label class="chip"><input type="radio" name="town" value="Other"><span>Somewhere else</span></label>'
    wh=''.join(f'<label class="chip"><input type="radio" name="when" value="{w}"><span>{w}</span></label>' for w in ['As soon as possible','Later today','This week','Just a quote'])
    return f'''<div class="cmp-grid"><form class="cmp" novalidate aria-label="Write a text to Matt’s Mobile Mechanics">
<fieldset><label class="l" for="veh">Year, make &amp; model</label><input type="text" id="veh" name="veh" placeholder="e.g. 2015 Dodge Grand Caravan" autocomplete="off"></fieldset>
<fieldset><legend>What’s going on?</legend><div class="chips">{sv}</div></fieldset>
<fieldset><label class="l" for="note">Anything else? (noises, lights, what it’s doing)</label><textarea id="note" name="note" placeholder="Cranks but won’t start, battery light came on yesterday…"></textarea></fieldset>
<fieldset><legend>Where is it parked?</legend><div class="chips">{tw}</div><input type="text" name="where" aria-label="Street, business or landmark" placeholder="Street, business or landmark (optional)" style="margin-top:10px"></fieldset>
<fieldset><legend>When?</legend><div class="chips">{wh}</div></fieldset>
<fieldset style="margin:0"><label class="l" for="nm">Your name</label><input type="text" id="nm" name="name" autocomplete="name"></fieldset>
</form>
<div class="preview"><div class="scr2"><div class="to">To: <b>Matt’s Mobile Mechanics</b> · {PHONE}</div><div class="msg out" data-out aria-live="polite">Hi Matt’s!</div><div class="dl">Ready to send</div></div>
<div class="ctas"><a class="btn or bub xl" data-sms href="{SMS}">{IC["text"]}<span>Send as a text</span></a>{btn_call('lt xl','Or call')}</div>
<p style="margin-top:14px;color:var(--st2);font-size:15px">Opens your phone’s messages with this filled in. Prefer email? <a data-mail href="mailto:{EMAIL}">Send it to {EMAIL}</a>.</p></div></div>'''
PROC=[('l','01 · You','Call or text us',"Tell us the year, make and model, what it’s doing and where it’s parked. Fast response, transparent pricing upfront."),
      ('r','02 · Matt’s','Your estimate, by text',"We use professional automotive software to send digital estimates straight to your phone."),
      ('l','03 · You','Stay where you are',"Home, driveway, workplace or roadside. No need to bring your vehicle to a shop: we bring the repair to you."),
      ('r','04 · Matt’s','Fixed right there',"Diagnostics and repairs done on the spot. No need for a tow."),
      ('l','05 · You','Invoice & pay',"Your invoice comes to your phone. Pay with Zelle, Cash App, cash, or credit/debit card.")]
def process():
    out=''
    for side,num,t,p in PROC:
        rc=f'<span class="rc">{IC["dbl"]} {"Delivered" if side=="l" else "Read"}</span>'
        out+=f'<div class="pstep {side}"><span class="num">{E(num)}</span><div class="bb"><b>{E(t)}</b><p>{E(p)}</p></div>{rc}</div>'
    return f'<div class="proc">{out}</div>'
def apps(link_pre=''):
    a=''.join(f'<a class="app" href="services/{s["slug"]}.html" data-name="{E(s["name"])}" data-short="{E(s["short"])}"><span class="ico">{IC[s["icon"]]}</span>{E(s["app"])}</a>' for s in S)
    return f'''<div class="homescr"><div class="apps">{a}</div><div class="dock"><a class="t" href="{SMS}" aria-label="Text {PHONE}">{IC["text"]}</a><a class="c" href="{TELH}" aria-label="Call {PHONE}">{IC["phone"]}</a><a class="m" href="mailto:{EMAIL}" aria-label="Email {EMAIL}">{IC["mail"]}</a><a class="p" href="photos.html" aria-label="Job photos">{IC["cam"]}</a></div></div>'''
NOTES=[('van','Mobile service','We come to you',"Your home, driveway, workplace or roadside. We fix your vehicle right then and there."),
       ('text','Digital','Estimates & invoices by text',"Professional automotive software sends digital estimates and invoicing straight to your phone."),
       ('clock','Hours','Open till midnight',"8 AM to 12 AM, seven days a week, weekends included."),
       ('card','Payment','Pay your way',"Zelle, Cash App, cash, or credit and debit cards."),
       ('wrench','All makes','Jaguar to Ford to Hyundai',"Gas, diesel and hybrid vehicles, plus marine and small engines."),
       ('phone','Call or text','(352) 268-6477',"Call or text, whichever is easier for you.")]
def notes():
    return '<div class="notes">'+''.join(f'<div class="note" data-r style="transition-delay:{i*70}ms"><span class="ni">{IC[ic]}</span><span class="top"><span>{E(k)}</span><span>now</span></span><b>{E(t)}</b><p>{E(p)}</p></div>' for i,(ic,k,t,p) in enumerate(NOTES))+'</div>'
def sec_h(kick,title,lead='',center=False,hid=None):
    st=' style="text-align:center;margin-inline:auto"' if center else ''
    return f'<div{st}><p class="kick">{E(kick)}</p><h2{" id=%s"%hid if hid else ""}>{title}</h2>{f"<p class=lead{st}>{E(lead)}</p>" if lead else ""}</div>'
MQ=''.join(f'<span>{m}</span>' for m in MAKES+['Gas','Diesel','Hybrid','Small engines','Marine engines'])
def home():
    b=f'''<section class="hero" aria-labelledby="h1">{sky_layers()}<div class="wrap">
<div><p class="kick">Crystal River · Citrus County · Call or text</p>
<h1 id="h1"><span class="sr">Matt’s Mobile Mechanics: mobile auto repair and diagnostics that come to you in Crystal River and Citrus County, Florida.</span><span class="l" aria-hidden="true"><span>Broke down?</span></span><span class="l" aria-hidden="true"><span>Text Matt’s.</span></span></h1>
<p class="lead">Expert mobile diagnostics and repairs delivered to your driveway, workplace or roadside. No tow, no waiting room. Open 8 AM to midnight, seven days a week.</p>
<div class="ctas">{btn_call('or bub xl')}{btn_text('lt xl','Text us')}</div>
<div class="widget"><span class="big">{RATING}</span><span class="stars" style="--pct:{float(RATING)/5*100:.0f}%" role="img" aria-label="Rated {RATING} out of 5"><i></i></span><small>{COUNT} Google reviews</small><span class="status" data-status>Open 8 AM–12 AM</span></div></div>
<div class="phone-col"><span class="ghost-hrs" aria-hidden="true">8AM–12AM</span>{phone(['porsche','tech','blazer','corvette','escalade','gmc','jaguar'])}
<div class="recv" aria-hidden="true"><img src="img/emblem.svg" alt=""><span><b>Estimate sent</b>Digital estimates go straight to your phone.</span></div></div>
</div></section>
<div class="mq" aria-label="Makes and engines we work on"><div class="mq-t">{MQ}{MQ.replace('<span>','<span aria-hidden="true">')}</div></div>
<section class="sec" aria-labelledby="svc-h"><div class="wrap apps-wrap"><div>{sec_h('Your home screen for car trouble','Everything a shop does, in your driveway.','Tap a service to see what’s included. Every one of them comes to you.',hid='svc-h')}
<div class="appinfo" aria-live="polite"><p class="lbl">Tap or hover an app</p><h3>Mobile Diagnostics</h3><p class="lead">{E(S[0]['short'])}</p><a class="btn or bub" href="services/diagnostics.html">{IC["grid"]}<span>Open Mobile Diagnostics</span></a></div>
<p style="margin-top:18px"><a href="services.html" style="font-weight:700">See all eight services →</a></p></div><div data-r>{apps()}</div></div></section>
<section class="sec" style="padding-top:0" aria-labelledby="why-h"><div class="wrap">{sec_h('Notifications','Why Crystal River texts Matt’s.',hid='why-h')}{notes()}</div></section>
<section class="sec dark" aria-labelledby="hrs-h"><div class="wrap"><div class="hrs-grid"><div data-r>{dial()}</div><div>{sec_h('Screen time','Open when life happens: 8 AM to midnight.','Flat tire after dinner. Dead battery before work. A check-engine light on Sunday. We work all day and into the night, every day of the week.',hid='hrs-h')}{screentime()}</div></div>
<div class="odos">{odo(RATING,'Google rating')}{odo(str(COUNT),'Google reviews')}{odo('16','hours open a day')}{odo('7','days a week')}{odo('8','mobile services')}{odo('6','Citrus County towns')}</div></div></section>
<section class="sec" aria-labelledby="proc-h"><div class="wrap">{sec_h('How a repair goes','From text to fixed, without leaving home.',center=True,hid='proc-h')}{process()}</div></section>
<section class="sec" style="background:var(--pa)" aria-labelledby="cmp-h" id="text"><div class="wrap">{sec_h('Compose','Write us a text in 30 seconds.','Pick what’s wrong and where the vehicle is. We’ll turn it into a message you can send from your phone.',hid='cmp-h')}<div style="height:30px"></div>{compose()}</div></section>
<section class="sec dark" aria-labelledby="rv-h"><div class="wrap" style="display:flex;justify-content:space-between;align-items:end;gap:30px;flex-wrap:wrap">{sec_h('Messages from customers',f'{RATING} stars from {COUNT} Google reviews.',hid='rv-h')}<a class="btn lt" href="reviews.html"><span>Read more reviews</span></a></div>{rv_scroller(HOME_REVIEWS,True)}</section>'''
    faq=[("Do you come to me?","Yes. We come to your home, driveway, workplace or roadside across Crystal River and Citrus County."),("What are your hours?","8 AM to 12 AM, seven days a week."),("Can I text instead of calling?","Yes. Call or text (352) 268-6477."),("How can I pay?","Zelle, Cash App, cash, or credit/debit card.")]
    ld=[{"@type":"WebSite","name":NAME,"url":BASE},{"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]},
        *[{"@type":"Review","itemReviewed":{"@id":BASE+"#business"},"author":{"@type":"Person","name":R[k][0]},"reviewBody":rtext(k),"publisher":{"@type":"Organization","name":"Google"}} for k in HOME_REVIEWS]]
    page('index.html',"Matt's Mobile Mechanics | Mobile Mechanic in Crystal River, FL","Mobile diagnostics and auto repair at your home, work or roadside in Crystal River and Citrus County, FL. Open 8 AM–12 AM, 7 days. Call or text (352) 268-6477.",b,'index.html',ld,home=True)
def phero(kick,h1,lead,keys,cr,sr=None,label='Job photos'):
    return f'''<section class="phero" aria-labelledby="h1">{sky_layers()}<div class="wrap"><div>{crumbs_html(cr)}<p class="kick">{E(kick)}</p><h1 id="h1">{h1}</h1><p class="lead">{E(lead)}</p><div class="ctas">{btn_call('or bub')}{btn_text('lt','Text us')}</div><p style="margin-top:16px"><span class="status" data-status>Open 8 AM–12 AM</span></p></div>
<div class="phone-col">{phone(keys,True,label)}</div></div></section>'''
def services_hub():
    cards=''.join(f'<a class="svc-card" href="services/{s["slug"]}.html" data-r><span class="im">{img(s["photo"],sizes="(max-width:700px) 90vw, 30vw")}<span class="ico" style="{icostyle(i)}">{IC[s["icon"]]}</span></span><span class="bd"><h3>{E(s["name"])}</h3><p>{E(s["short"])}</p><span class="go">See what’s included →</span></span></a>' for i,s in enumerate(S))
    cr=[('Home','index.html'),('Services','services.html')]
    b=phero('Services','Eight services. Zero tow trucks.','Matt’s Mobile Mechanics brings auto repair and routine maintenance directly to your driveway, saving you time and stress. Reliable, honest service you can count on for every mile.',['corvette','gmc','jaguar'],cr)
    b+=f'<section class="sec" aria-labelledby="sv-h"><div class="wrap">{sec_h("All services","Pick what your vehicle needs.",hid="sv-h")}<div class="svc-cards">{cards}</div></div></section>'
    b+=f'<section class="sec dark" style="padding-top:60px;padding-bottom:60px"><div class="wrap two"><div>{sec_h("All makes and models","Jaguar to Audi to Fords and Hyundai.","We work on all automotive gas, diesel and hybrid vehicles, plus marine engines and small engines.")}</div><div class="towns" style="align-self:center">{"".join(f"<span>{m}</span>" for m in MAKES)}</div></div></section>'
    ld=[{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"url":BASE+f"services/{s['slug']}.html","name":s['name']} for i,s in enumerate(S)]}]
    page('services.html',"Mobile Auto Repair Services | Matt's Mobile Mechanics, Crystal River FL","Diagnostics, maintenance, brakes, suspension, electrical, engine, cooling & A/C and roadside help, done at your location in Crystal River and Citrus County, FL.",b,'services.html',ld,crumbs=cr,cta=("Need one of these today?","Call or text with the year, make and model. We’ll send an estimate to your phone."))
def svc_page(i,s):
    cr=[('Home','index.html'),('Services','services.html'),(s['name'],f"services/{s['slug']}.html")]
    keys=[s['photo']]+([s['alt_photo']] if s.get('alt_photo') else [])
    b=phero(f"Service {i+1:02d} of 08 · {s['app']}",E(s['name']),s['short'],keys,cr,label=s['name'])
    inc=''.join(f'<li>{IC["check"]}<span>{E(x)}</span></li>' for x in s['includes'])
    sit=''.join(f'<span>{E(x)}</span>' for x in s['situations'])
    faq=''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q,a in s['faqs'])
    rel=''.join(f'<a class="app" href="services/{r}.html" data-name="{E(SBY[r]["name"])}" data-short="{E(SBY[r]["short"])}" style="color:var(--ink)"><span class="ico" style="{icostyle([x["slug"] for x in S].index(r))}">{IC[SBY[r]["icon"]]}</span>{E(SBY[r]["name"])}</a>' for r in s['related'])
    b+=f'''<section class="sec" aria-labelledby="ov-h"><div class="wrap two"><div><p class="kick">What we do</p><h2 id="ov-h">{E(s['name'])}, at your location.</h2><p class="lead" style="color:var(--ink)">{E(s['intro'])}</p>
<h3 style="margin-top:40px">Sound familiar?</h3><div class="sit">{sit}</div>
<h3 style="margin-top:40px">Questions</h3><div class="faq">{faq}</div></div>
<aside class="sticky"><div class="card"><p class="kick">What’s included</p><ul class="checks">{inc}</ul><div class="ctas" style="margin-top:20px"><a class="btn or bub" href="contact.html?svc={s['slug']}#text">{IC["text"]}<span>Text us about this</span></a></div></div></aside></div></section>'''
    if s['reviews']:
        b+=f'<section class="sec dark" aria-labelledby="sr-h"><div class="wrap">{sec_h("Messages from customers",f"What customers say about our {s['name'].lower()} work.",hid="sr-h")}</div>{rv_scroller(s["reviews"],True)}</section>'
    b+=f'<section class="sec" aria-labelledby="rel-h"><div class="wrap">{sec_h("Related apps","Often paired with this service.",hid="rel-h")}<div class="apps" style="grid-template-columns:repeat(3,minmax(0,110px));justify-content:start;margin-top:30px">{rel}</div><p style="margin-top:30px"><a href="services.html" style="font-weight:700">All services →</a></p></div></section>'
    ld=[{"@type":"Service","name":s['name'],"serviceType":s['name'],"description":s['intro'],"provider":{"@id":BASE+"#business"},"areaServed":[{"@type":"City","name":t+", FL"} for t,_,_ in TOWNS]},
        {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in s['faqs']]}]
    page(f"services/{s['slug']}.html",f"{s['name']} in Crystal River, FL | Matt's Mobile Mechanics",f"{s['short']} Mobile service at your home, work or roadside in Crystal River and Citrus County. Call or text (352) 268-6477.",b,'services.html',ld,crumbs=cr,cta=(f"Need {s['name'].lower()}?",f"Text us the year, make and model and where it’s parked. Open 8 AM to midnight, every day."))
def reviews_page():
    cr=[('Home','index.html'),('Reviews','reviews.html')]
    keys=list(R.keys())
    tot=sum(c for _,c in BREAKDOWN)
    rb=''.join(f'<div><span>{s}★</span><i><b style="--w:{c/tot*100:.1f}%"></b></i><span>{c}</span></div>' for s,c in BREAKDOWN)
    b=phero('Message history',f'{RATING} stars. {COUNT} reviews.','Neighbors across Citrus County on response time, honest pricing and repairs done right where the car sat.',['blazer','tech'],cr)
    b+=f'''<section class="sec" aria-labelledby="rb-h"><div class="wrap two"><div>{sec_h('Google rating','The numbers.',hid='rb-h')}<div class="widget" style="margin:0 0 24px;background:#fff"><span class="big">{RATING}</span><span class="stars" style="--pct:{float(RATING)/5*100:.0f}%" role="img" aria-label="Rated {RATING} out of 5"><i></i></span><small>{COUNT} Google reviews</small></div><div class="rb">{rb}</div>
<p style="margin-top:24px"><a class="btn lt" href="{GMAPS}" rel="noopener"><span>See us on Google Maps</span></a></p></div>
<div class="card"><p class="kick">What reviews mention most</p><div class="towns">{''.join(f'<span>{t} · {n}</span>' for t,n in [('Diagnostics',28),('Mobile mechanic',16),('Punctuality',12),('Affordability',9),('Brake replacement',3),('Alternator replacement',3),('Battery replacement',3),('Jeep repair',3)])}</div></div></div></section>
<section class="sec" style="padding-top:0" aria-labelledby="all-h"><div class="wrap">{sec_h('Messages from customers','In their words.',hid='all-h')}<div class="rv-grid">{''.join(rv_card(k) for k in keys)}</div></div></section>'''
    ld=[{"@type":"Review","itemReviewed":{"@id":BASE+"#business"},"author":{"@type":"Person","name":R[k][0]},"reviewBody":rtext(k),"publisher":{"@type":"Organization","name":"Google"}} for k in keys]
    page('reviews.html',"Reviews | Matt's Mobile Mechanics, Crystal River FL",f"Rated {RATING} from {COUNT} Google reviews. Read what customers in Crystal River and Citrus County say about Matt's Mobile Mechanics.",b,'reviews.html',ld,crumbs=cr,cta=("Your car could be next.","Call or text and see why neighbors keep coming back."))
ROLL=[('porsche','electrical'),('tech','suspension'),('blazer','brakes'),('caliper','brakes'),('rotor','brakes'),('struts','suspension'),('enginepull','engine'),('multimeter','electrical'),('oilfilter','maintenance'),('corvette','makes'),('jaguar','makes'),('audi','makes'),('bmw','makes'),('escalade','roadside'),('blackhood','roadside'),('equinox','maintenance'),('gmc','makes'),('f250','makes'),('silvercar','engine'),('emblem','makes'),('oldchevy','makes')]
def photos_page():
    cr=[('Home','index.html'),('Photos','photos.html')]
    items=''
    for k,tag in [r for r in ROLL if r[0] not in ('corvette','porsche')]:
        f,alt,cap,w,h=P[k]
        items+=f'<button type="button" data-full="img/{f}.webp" data-cap="{E(cap)}" data-tag="{tag}">{img(k,sizes="(max-width:700px) 50vw, 25vw")}<span>{E(cap)}</span></button>'
    fl=''.join(f'<button class="btn lt" type="button" data-filter="{t}" aria-pressed="{str(t=="all").lower()}" style="min-height:42px">{n}</button>' for t,n in [('all','All'),('brakes','Brakes'),('suspension','Suspension'),('electrical','Electrical'),('engine','Engine'),('maintenance','Maintenance'),('roadside','Workplace & roadside'),('makes','Makes we’ve worked on')])
    jobs=''.join(f'<div class="job" data-r><span class="ni">{IC["wrench"]}</span><div><b>{E(v)}</b><small>{E(t)}</small><p>{E(d)}</p></div></div>' for v,t,d in JOBS)
    b=phero('Camera roll','Real jobs. Real driveways.','From a 2014 Porsche Cayenne to a classic Chevy, here’s the work, right where it happened.',['corvette','porsche'],cr)
    b+=f'''<section class="sec" aria-labelledby="cr-h"><div class="wrap">{sec_h('Camera roll','Photos from the road.',hid='cr-h')}<div class="ctas" style="margin:20px 0 24px">{fl}</div><div class="roll">{items}</div></div></section>
<section class="sec" style="background:var(--pa)" aria-labelledby="jl-h"><div class="wrap two"><div>{sec_h('Job log','Recently back on the road.','A few recent jobs: diagnosed on site, fixed on site.',hid='jl-h')}</div><div class="joblog">{jobs}</div></div></section>'''
    page('photos.html',"Job Photos | Matt's Mobile Mechanics, Crystal River FL","Photos of real mobile repairs by Matt's Mobile Mechanics: brakes, suspension, engines, diagnostics and more across Citrus County, FL.",b,'photos.html',crumbs=cr,cta=("Want your car back on the road?","Call or text with what’s going on."))
def radar():
    lat0,lng0=28.9025,-82.5926; s=1450
    pins=''
    for i,(t,la,ln) in enumerate(TOWNS):
        x=170+(ln-lng0)*s; y=300-(la-lat0)*s
        if i==0: pins+=f'<circle class="pulse" cx="{x:.0f}" cy="{y:.0f}" r="14"/><circle class="me" cx="{x:.0f}" cy="{y:.0f}" r="10" stroke="#fff" stroke-width="3"/><text x="{x-14:.0f}" y="{y+32:.0f}" fill="#fff" font-family="Inter,sans-serif" font-size="15" font-weight="700" text-anchor="middle">{t}</text>'
        else:
            anchor='start' if x<420 else 'end'; dx=14 if anchor=='start' else -14
            pins+=f'<g class="pin"><circle class="p" cx="{x:.0f}" cy="{y:.0f}" r="8"/><text x="{x+dx:.0f}" y="{y+5:.0f}" text-anchor="{anchor}">{t}</text></g>'
    rings=''.join(f'<circle cx="170" cy="300" r="{r}" fill="none" stroke="#2A3646" stroke-dasharray="3 6"/>' for r in (110,220,330,440))
    return f'<div><div class="radar"><div class="sweep" aria-hidden="true"></div><svg viewBox="0 0 600 600" role="img" aria-label="Stylized map of the Citrus County towns we serve">{rings}<path d="M40 150 C70 260 60 380 110 560" stroke="#1E5E73" stroke-width="10" fill="none" opacity=".5"/>{pins}</svg></div><p class="radar-note">Stylized map · approximate positions · not to scale</p></div>'
def area_page():
    cr=[('Home','index.html'),('Service area','service-area.html')]
    tw=''.join(f'<span>{t}, FL</span>' for t,_,_ in TOWNS)
    co=''.join(f'<span>{c}</span>' for c in COUNTIES)
    b=phero('Find my mechanic','Serving Crystal River and Citrus County.','Reliable mobile auto repair throughout Citrus County: Crystal River, Homosassa, Lecanto, Beverly Hills, Inverness and Citrus Springs.',['equinox','silvercar'],cr)
    b+=f'''<section class="sec dark" aria-labelledby="ar-h"><div class="wrap area-grid">{radar()}<div>{sec_h('Cities & towns we serve','We come to your home, work or roadside.','You don’t have to wait at a shop. With fast response times and honest, experienced mechanics, you get convenient, professional service right where you are.',hid='ar-h')}<div class="towns">{tw}</div><p class="kick" style="margin-top:26px">Counties</p><div class="towns">{co}</div></div></div></section>
<section class="sec" aria-labelledby="ac-h"><div class="wrap">{sec_h('Compose','Tell us where you’re parked.',hid='ac-h')}<div style="height:30px"></div>{compose()}</div></section>'''
    page('service-area.html',"Service Area | Mobile Mechanic for Crystal River & Citrus County, FL","Matt's Mobile Mechanics serves Crystal River, Homosassa, Lecanto, Beverly Hills, Inverness, Citrus Springs and Citrus, Hernando, Marion and Pasco counties.",b,'service-area.html',crumbs=cr,cta=("In the area? We’re on the way.","Call or text with your location and what’s going on."))
def contact_page():
    cr=[('Home','index.html'),('Contact','contact.html')]
    b=phero('Contact','Call. Text. Or let us write it for you.','Call or text (352) 268-6477, or email service@mattsmechanics.com. Open 8 AM to 12 AM, seven days a week.',['multimeter','blackhood'],cr)
    b+=f'''<section class="sec" style="background:var(--pa)" aria-labelledby="ct-h" id="text"><div class="wrap">{sec_h('Compose','Write us a text.','Fill in what you know. It opens your messages app with everything ready to send.',hid='ct-h')}<div style="height:30px"></div>{compose()}</div></section>
<section class="sec" aria-labelledby="ci-h"><div class="wrap"><div class="notes" style="margin-top:0">
<div class="note"><span class="ni">{IC["phone"]}</span><span class="top"><span>Call or text</span><span></span></span><b><a href="{TELH}">{PHONE}</a></b><p>Fastest way to reach us.</p></div>
<div class="note"><span class="ni">{IC["mail"]}</span><span class="top"><span>Email</span><span></span></span><b style="font-size:17px;word-break:break-all"><a href="mailto:{EMAIL}">{EMAIL}</a></b><p>For non-urgent questions.</p></div>
<div class="note"><span class="ni">{IC["clock"]}</span><span class="top"><span>Hours</span><span></span></span><b>8 AM – 12 AM</b><p>Every day of the week. <span class="status" data-status style="margin-top:8px">Open</span></p></div>
<div class="note"><span class="ni">{IC["pin"]}</span><span class="top"><span>Service area</span><span></span></span><b>Crystal River &amp; Citrus County</b><p><a href="service-area.html">See all towns</a></p></div>
<div class="note"><span class="ni">{IC["card"]}</span><span class="top"><span>Payment</span><span></span></span><b>Pay your way</b><p>Zelle, Cash App, cash, credit/debit cards.</p></div>
<div class="note"><span class="ni">{IC["van"]}</span><span class="top"><span>Mobile</span><span></span></span><b>We come to you</b><p>Home, driveway, workplace or roadside.</p></div>
</div></div></section>'''
    page('contact.html',"Contact | Call or Text Matt's Mobile Mechanics (352) 268-6477","Call or text (352) 268-6477 or email service@mattsmechanics.com. Mobile mechanic in Crystal River, FL, open 8 AM–12 AM, 7 days.",b,'contact.html',crumbs=cr,cta=("Still deciding? Just call.","A quick call gets you a time and an estimate on your phone."))
def nf_page():
    b=f'''<section class="nf"><div><p class="kick" style="justify-content:center">Error 404</p><div class="msg out" style="display:inline-block">Hey, is this page still around?</div><p class="fail"><i>!</i> Not Delivered</p><h1 style="font-size:clamp(48px,8vw,96px)">This page didn’t go through.</h1><p class="lead" style="margin:0 auto 26px">The link may be old or mistyped. Let’s get you back on the road.</p><div class="ctas" style="justify-content:center"><a class="btn or bub" href="index.html"><span>Back to home</span></a><a class="btn lt" href="services.html"><span>See services</span></a>{btn_text('lt','Text us')}</div></div></section>'''
    page('404.html',"Page not found | Matt's Mobile Mechanics","This page could not be found.",b,'',cta=("Need a mechanic instead?","Call or text (352) 268-6477."))
    h=open(OUT+'/404.html').read()
    h=re.sub(r'(href|src)="(?!https?:|#|mailto:|tel:|sms:|data:|/)([^"]+)"',lambda m:f'{m.group(1)}="/mattsmobilemechanics-demo/{m.group(2)}"',h)
    h=h.replace('<link rel="canonical" href="'+BASE+'404.html">','<meta name="robots" content="noindex">')
    open(OUT+'/404.html','w').write(h)
def seo():
    pages=['index.html','services.html']+[f"services/{s['slug']}.html" for s in S]+['reviews.html','photos.html','service-area.html','contact.html']
    sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{BASE}{"" if p=="index.html" else p}</loc><lastmod>2026-12-05</lastmod></url>\n' for p in pages)+'</urlset>\n'
    open(OUT+'/sitemap.xml','w').write(sm)
    open(OUT+'/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
    L=[f"# {NAME}",'',f"> Mobile mechanic based in Crystal River, Florida. Diagnostics and auto repair at the customer's home, driveway, workplace or roadside across Crystal River and Citrus County.",'',
       '## Key facts',f'- Business: {LEGAL}',f'- Phone (call or text): {PHONE}',f'- Email: {EMAIL}','- Hours: 8:00 AM – 12:00 AM (midnight), seven days a week',f'- Based in: Crystal River, FL {ZIP}',
       f'- Google rating: {RATING} from {COUNT} reviews','- Payment: Zelle, Cash App, cash, credit/debit cards','- Digital estimates and invoices are sent to the customer\'s phone',
       '- Works on all makes and models: gas, diesel and hybrid vehicles, plus marine and small engines',
       '- Towns served: '+', '.join(t for t,_,_ in TOWNS),'- Counties served: '+', '.join(COUNTIES),'','## Services']
    for s in S: L.append(f"- [{s['name']}]({BASE}services/{s['slug']}.html): {s['short']}")
    L+=['','## Pages',f'- [Home]({BASE})',f'- [All services]({BASE}services.html)',f'- [Reviews]({BASE}reviews.html)',f'- [Photos]({BASE}photos.html)',f'- [Service area]({BASE}service-area.html)',f'- [Contact]({BASE}contact.html)','']
    open(OUT+'/llms.txt','w').write('\n'.join(L))
def assets():
    os.makedirs(OUT+'/img',exist_ok=True)
    for f in os.listdir(SRC+'/img'): shutil.copy(SRC+'/img/'+f,OUT+'/img/'+f)
    for f in ['emblem.svg','emblem-light.svg','favicon.svg','favicon-16.png','favicon-32.png','favicon-180.png','favicon-192.png','favicon-512.png','favicon.ico','logo-h-light.png','logo-h-light.svg','logo-h-dark.svg']:
        shutil.copy('logo/'+f,OUT+'/img/'+f)
    shutil.copy('logo/favicon.ico',OUT+'/favicon.ico')
    shutil.copy(SRC+'/styles.css',OUT+'/styles.css'); shutil.copy(SRC+'/script.js',OUT+'/script.js')
    # OG image
    from PIL import Image
    og=Image.new('RGB',(1200,630),'#101318'); ph=Image.open(SRC+'/img/porsche.webp').convert('RGB')
    ph=ph.resize((630,840)); og.paste(ph.crop((0,105,630,735)),(570,0))
    import cairosvg, io
    lg=Image.open(io.BytesIO(cairosvg.svg2png(url='logo/logo-stacked-dark.svg',output_width=420))).convert('RGBA'); og.paste(lg,(70,(630-lg.height)//2),lg)
    og.save(OUT+'/img/og.jpg',quality=86)
    open(OUT+'/.nojekyll','w').write('')
if __name__=='__main__':
    if os.path.isdir(OUT):
        for f in os.listdir(OUT):
            p=os.path.join(OUT,f)
            if f=='.git': continue
            shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    os.makedirs(OUT,exist_ok=True); assets()
    home(); services_hub()
    for i,s in enumerate(S): svc_page(i,s)
    reviews_page(); photos_page(); area_page(); contact_page(); nf_page(); seo()
    print('built',sum(len(f) for _,_,f in os.walk(OUT)),'files')
