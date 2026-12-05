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
NAV=[('services.html','Services'),('reviews.html','Reviews'),('photos.html','Photos'),('service-area.html','Service Area'),('about.html','About'),('contact.html','Contact')]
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
<header class="hd"><div class="wrap"><a class="brand" href="index.html" aria-label="{E(NAME)} home"><img src="img/emblem.svg" alt="" width="44" height="44"><span><b>MATT’S</b><small>MOBILE MECHANICS</small></span></a>
<nav class="nav" aria-label="Main">{links}</nav>
<div class="hd-r"><span class="status" data-status>Open 8 AM–12 AM</span><span class="batt" aria-hidden="true"><i><b></b></i><span data-batt>0%</span></span>{btn_text('lt t','Text')}{btn_call('or','Call')}<button class="mtog" type="button" aria-expanded="false" aria-controls="mnav" aria-label="Menu">{IC["menu"]}</button></div></div></header>
<nav class="mnav" id="mnav" aria-label="Mobile"><a href="index.html">Home</a><button class="acc" type="button" aria-expanded="false">Services ▾</button><div class="sub" hidden><a href="services.html">All services</a>{msub}</div><a href="reviews.html">Reviews</a><a href="photos.html">Photos</a><a href="service-area.html">Service Area</a><a href="about.html">About</a><a href="contact.html">Contact</a><div class="ctas">{btn_call()}{btn_text()}</div><p class="status" data-status style="margin-top:14px">Open 8 AM–12 AM</p></nav>'''
def icostyle(i):
    pal=[('#FF4D4D','#B81818'),('#F2F2F2','#B4B4B9'),('#3A3A3F','#141416'),('#C81E2B','#6E0F15'),('#8A8A90','#45454B'),('#E12929','#7A1010'),('#5A5A61','#1F1F22'),('#FF6B5A','#B7231A')]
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
<div><h4>Pages</h4><ul><li><a href="index.html">Home</a></li><li><a href="services.html">All services</a></li><li><a href="reviews.html">Reviews</a></li><li><a href="photos.html">Photos</a></li><li><a href="service-area.html">Service area</a></li><li><a href="about.html">About Matt’s</a></li><li><a href="contact.html">Contact</a></li><li><a href="{{QH}}">Request a quote</a></li></ul></div>
<div><h4>Call or text</h4><a class="big" href="{TELH}">{PHONE}</a><p><a href="mailto:{EMAIL}">{EMAIL}</a></p><p>Open every day<br>8:00 AM – 12:00 AM</p><p>Zelle · Cash App · Cash · Credit &amp; debit</p><p><a href="{GMAPS}" rel="noopener">Find us on Google Maps</a></p></div>
</div><div class="legal"><span>© <span data-year>2026</span> {E(LEGAL)}. Crystal River, Florida.</span><span>psst… type “wrench”</span></div></div></footer>
<div class="mbar" role="region" aria-label="Call, text or request a quote">{btn_call('or','Call')}{btn_text('lt','Text')}<a class="btn lt" href="{{QH}}"><span>Quote</span></a></div>
<div class="demo">Design preview by RGWebD <button type="button" aria-label="Dismiss design preview label">×</button></div>'''
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wdth,wght@12..96,75..100,300..800&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600;700&display=swap" rel="stylesheet">'
def biz():
    return {"@type":"AutoRepair","@id":BASE+"#business","name":NAME,"legalName":LEGAL,"url":BASE,"telephone":"+1-352-268-6477","email":EMAIL,
     "image":BASE+"img/porsche.webp","logo":BASE+"img/logo-h-light.png",
     "address":{"@type":"PostalAddress","addressLocality":CITY,"addressRegion":REGION,"postalCode":ZIP,"addressCountry":"US"},
     "areaServed":[{"@type":"City","name":t+", FL"} for t,_,_ in TOWNS]+[{"@type":"AdministrativeArea","name":c+", FL"} for c in COUNTIES],
     "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],"opens":"08:00","closes":"23:59"}],
     "paymentAccepted":"Zelle, Cash App, Cash, Credit Card, Debit Card","currenciesAccepted":"USD","sameAs":[GMAPS],"hasMap":GMAPS,
     "description":"Mobile mechanic based in Crystal River, Florida. Diagnostics, maintenance and repair at the customer's home, driveway, workplace or roadside across Citrus County. Open 8 AM to 12 AM, seven days a week.",
     "slogan":"We come to you.","knowsAbout":[s['name'] for s in S]+["All makes and models","Gas, diesel and hybrid vehicles","Marine engines","Small engines"],
     "contactPoint":[{"@type":"ContactPoint","telephone":"+1-352-268-6477","contactType":"customer service","email":EMAIL,"areaServed":"US-FL","hoursAvailable":{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],"opens":"08:00","closes":"23:59"}}],
     "hasOfferCatalog":{"@type":"OfferCatalog","name":"Mobile auto repair services","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":s['name'],"url":BASE+f"services/{s['slug']}.html"}} for s in S]},
     "aggregateRating":{"@type":"AggregateRating","ratingValue":RATING,"reviewCount":COUNT,"bestRating":"5","worstRating":"1"}}
def page(path,title,desc,body,cur='',ld=None,cta=("Broke down? Text us.","Tell us the year, make and model, what it’s doing and where it’s parked. We’ll take it from there."),crumbs=None,home=False,ptype='WebPage'):
    assert 30<=len(title)<=64,(path,len(title),title)
    assert 70<=len(desc)<=160,(path,len(desc),desc)
    depth=path.count('/'); pre='../'*depth
    canon=BASE+('' if path=='index.html' else path)
    graph=[biz(),{"@type":"WebSite","@id":BASE+"#website","name":NAME,"url":BASE,"publisher":{"@id":BASE+"#business"},"inLanguage":"en-US"}]
    wp={"@type":ptype,"@id":canon+"#webpage","url":canon,"name":title,"description":desc,"inLanguage":"en-US","isPartOf":{"@id":BASE+"#website"},"about":{"@id":BASE+"#business"},"primaryImageOfPage":{"@type":"ImageObject","url":BASE+"img/og.jpg"},"dateModified":"2026-12-05"}
    if 'class=\"answer\"' in body or 'class="answer"' in body: wp["speakable"]={"@type":"SpeakableSpecification","cssSelector":[".answer","h1"]}
    graph.append(wp)
    if crumbs: graph.append({"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":BASE+(u if u!='index.html' else '')} for i,(n,u) in enumerate(crumbs)]})
    if ld: graph+=ld
    qh='#text' if (path in ('index.html','contact.html','service-area.html') or (path.startswith('services/'))) else 'contact.html#text'
    f=footer().replace('{CTA}',E(cta[0])).replace('{CTASUB}',E(cta[1])).replace('{QH}',qh)
    intro=''
    if home:
        intro=f'<div class="lock" hidden aria-hidden="true"><button class="sk" type="button">Skip</button><div class="lt">8:00</div><div class="ld"></div><div class="ln"><img src="img/emblem.svg" alt=""><b>MATT’S MOBILE MECHANICS <small>now</small></b><span>We come to you. Call or text {PHONE}.</span></div><div class="sw"></div></div>'
    h=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{BASE}img/og.jpg"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#0B0B0C">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml"><link rel="icon" href="img/favicon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="img/favicon-180.png">
{FONTS}<link rel="stylesheet" href="styles.css">
<script type="application/ld+json">{J({"@context":"https://schema.org","@graph":graph})}</script></head>
<body>{intro}{header(cur)}<main id="main">{body}</main>{f}<script src="script.js" defer></script></body></html>'''
    h=h.replace('href="index.html"','href="__HOME__"')
    if depth:
        h=re.sub(r'(href|src)="(?!https?:|#|mailto:|tel:|sms:|data:|\.\./|/)([^"]+)"',lambda m:f'{m.group(1)}="{pre}{m.group(2)}"',h)
        h=re.sub(r'srcset="([^"]+)"',lambda m:'srcset="'+', '.join(pre+x.strip() for x in m.group(1).split(','))+'"',h)
    h=re.sub(r'href="(?:\.\./)*__HOME__"','href="'+(pre or './')+'"',h)
    os.makedirs(os.path.dirname(os.path.join(OUT,path)) or OUT,exist_ok=True)
    open(os.path.join(OUT,path),'w').write(h)
def crumbs_html(cr):
    return '<nav class="crumbs" aria-label="Breadcrumb">'+' <span aria-hidden="true">/</span> '.join(f'<a href="{u}">{E(n)}</a>' if i<len(cr)-1 else f'<span aria-current="page">{E(n)}</span>' for i,(n,u) in enumerate(cr))+'</nav>'
def rv_card(k):
    n,a,t=R[k]
    return f'<figure class="rv"><div class="who"><span class="av" aria-hidden="true">{E(n[0].upper())}</span><span>{E(n)}<small>Google review · {E(a)}</small></span></div><blockquote class="rq">{E(rtext(k))}</blockquote></figure>'
def rv_scroller(keys,dark=False):
    return f'<div class="rv-scroller" role="region" aria-roledescription="carousel" aria-label="Customer reviews"><div class="rv-track">{"".join(rv_card(k) for k in keys)}</div><div class="rv-ctl wrap"><button type="button" data-rv="-1" aria-label="Previous reviews">{IC["left"]}</button><button type="button" data-rv="1" aria-label="Next reviews">{IC["right"]}</button></div></div>'
def sky_layers(v='car',eager=False):
    f,w,h={'car':('bg-car',2400,1372),'hood':('bg-hood',1920,1080)}[v]
    ld='loading="eager" fetchpriority="high"' if eager else 'loading="eager"'
    return f'<div class="hbg hbg-{v}" aria-hidden="true"><img src="img/{f}-1200.webp" srcset="img/{f}-800.webp 800w, img/{f}-1200.webp 1200w, img/{f}.webp {w}w" sizes="100vw" width="{w}" height="{h}" alt="" {ld} decoding="async"></div><div class="hshade" aria-hidden="true"></div>'
def phone(keys,small=False,label='Job photos'):
    sl=''
    for i,k in enumerate(keys):
        f,alt,cap,w,h=P[k]
        sl+=f'<img class="{"on" if i==0 else ""}" src="img/{f}-800.webp" width="{w}" height="{h}" alt="{E(alt)}" {"loading=\"eager\" fetchpriority=\"high\"" if i==0 else "loading=\"lazy\""} decoding="async">'
    ctl='' if len(keys)<2 else f'<div class="pctl"><button type="button" data-pnav="-1" aria-label="Previous photo">{IC["up"]}</button><button type="button" data-pnav="1" aria-label="Next photo">{IC["down"]}</button></div>'
    return f'''<div class="phone{' sm' if small else ''}" data-phone role="region" aria-roledescription="carousel" aria-label="{E(label)}"><div class="scr">
<div class="sbar"><span data-clock>8:00</span><span class="isl"></span><span class="ic"><svg viewBox="0 0 18 12"><rect x="0" y="8" width="3" height="4" rx="1"/><rect x="5" y="5" width="3" height="7" rx="1"/><rect x="10" y="2" width="3" height="10" rx="1"/><rect x="15" y="0" width="3" height="12" rx="1"/></svg><svg viewBox="0 0 26 12"><rect x=".5" y=".5" width="22" height="11" rx="3" fill="none" stroke="currentColor"/><rect x="2" y="2" width="17" height="8" rx="1.5"/><rect x="23.5" y="4" width="2" height="4" rx="1"/></svg></span></div>
<div class="chd"><img src="img/emblem.svg" alt=""><b>Matt’s Mobile Mechanics</b><small>{E(label)}</small></div>
<div class="thread"><div class="msg in">We come to you. Here’s a few from the road:</div><div class="msg ph"><div class="slides">{sl}</div></div><div class="typing" aria-hidden="true"><i></i><i></i><i></i></div></div>
<div class="cbar"><span>Text Matt’s…</span><a href="{SMS}" aria-label="Text {PHONE}">{IC["send"]}</a></div>
</div></div>{ctl}'''
