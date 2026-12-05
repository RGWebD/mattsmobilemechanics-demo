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
def compose(short=False,svc=None):
    opts='<option value="">Choose a service</option>'+''.join(f'<option value="{x["slug"]}"{" selected" if x["slug"]==svc else ""}>{E(x["name"])}</option>' for x in S)+'<option value="unsure">Not sure yet</option>'
    def grp(name,vals,legend):
        return f'<fieldset class="qk"><legend>{legend}</legend><div class="chips" role="group" aria-label="{E(legend)}">'+''.join(f'<button type="button" class="qb" data-qk="{name}" data-val="{E(v)}" aria-pressed="false">{E(v)}</button>' for v in vals)+f'</div><input type="hidden" name="{name}"></fieldset>'
    tw=grp('town',[t for t,_,_ in TOWNS]+['Somewhere else'],'Where is it parked?')
    wh=grp('when',['As soon as possible','Later today','This week','Just a quote'],'When do you need us?')
    if short:
        mid=f'<input type="hidden" name="svc" value="{svc}" data-label="{E(SBY[svc]["name"])}"><fieldset><label class="l" for="veh">Year, make &amp; model</label><input type="text" id="veh" name="veh" placeholder="e.g. 2015 Dodge Grand Caravan" autocomplete="off"></fieldset><fieldset><label class="l" for="note">What is it doing? Where is it parked?</label><textarea id="note" name="note" placeholder="Where it is and what it’s doing…"></textarea></fieldset>'
        ex=''
    else:
        mid=f'<fieldset><label class="l" for="veh">Year, make &amp; model</label><input type="text" id="veh" name="veh" placeholder="e.g. 2015 Dodge Grand Caravan" autocomplete="off"></fieldset><fieldset><label class="l" for="svc">What do you need?</label><select id="svc" name="svc">{opts}</select></fieldset><fieldset><label class="l" for="note">What is it doing? (noises, lights, symptoms)</label><textarea id="note" name="note" placeholder="Cranks but won’t start, battery light came on yesterday…"></textarea></fieldset>'
        ex=tw+wh
    return f'''<div class="cmp-grid"><form class="cmp" id="quote-form" action="mailto:{EMAIL}" method="post" enctype="text/plain" aria-label="Request a quote from Matt’s Mobile Mechanics">
<div class="r2"><fieldset><label class="l" for="nm">Your name</label><input type="text" id="nm" name="name" autocomplete="name"></fieldset><fieldset><label class="l" for="ph">Phone number</label><input type="tel" id="ph" name="phone" autocomplete="tel" inputmode="tel" placeholder="(352) 555-0123"></fieldset></div>
{mid}{ex}<button class="btn or bub xl" type="submit">{IC["text"]}<span>Request a quote by text</span></button>
<p class="fine">Opens your phone’s messages with everything filled in, ready to send to {PHONE}.</p></form>
<div class="preview"><div class="scr2"><div class="to">To: <b>Matt’s Mobile Mechanics</b> · {PHONE}</div><div class="msg out" data-out aria-live="polite">Hi Matt’s!</div><div class="dl">Ready to send</div></div>
<div class="ctas">{btn_call('lt xl','Or call now')}<a class="btn lt xl" data-mail href="mailto:{EMAIL}">{IC["mail"]}<span>Email it instead</span></a></div>
<p style="margin-top:14px;color:var(--st2);font-size:15px">Open 8 AM to 12 AM, seven days a week. Prefer to talk? Call {PHONE}. <a data-sms href="{SMS}">Text without the form</a>.</p></div></div>'''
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
