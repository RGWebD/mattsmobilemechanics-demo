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
