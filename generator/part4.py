def seo():
    pages=['index.html','services.html']+[f"services/{s['slug']}.html" for s in S]+['reviews.html','photos.html','service-area.html','about.html','contact.html']
    sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{BASE}{"" if p=="index.html" else p}</loc><lastmod>2026-12-05</lastmod></url>\n' for p in pages)+'</urlset>\n'
    open(OUT+'/sitemap.xml','w').write(sm)
    open(OUT+'/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
    L=[f"# {NAME}",'',f"> Mobile mechanic based in Crystal River, Florida. Diagnostics and auto repair at the customer's home, driveway, workplace or roadside across Crystal River and Citrus County.",'',
       '## Key facts',f'- Business: {LEGAL}',f'- Phone (call or text): {PHONE}',f'- Email: {EMAIL}','- Hours: 8:00 AM – 12:00 AM (midnight), seven days a week',f'- Based in: Crystal River, FL {ZIP}',
       f'- Google rating: {RATING} from {COUNT} reviews','- Payment: Zelle, Cash App, cash, credit/debit cards','- Digital estimates and invoices are sent to the customer\'s phone',
       '- Works on all makes and models: gas, diesel and hybrid vehicles, plus marine and small engines',
       '- Towns served: '+', '.join(t for t,_,_ in TOWNS),'- Counties served: '+', '.join(COUNTIES),'','## Services']
    for s in S: L.append(f"- [{s['name']}]({BASE}services/{s['slug']}.html): {s['short']}")
    L+=['','## Pages',f'- [Home]({BASE})',f'- [All services]({BASE}services.html)',f'- [Reviews]({BASE}reviews.html)',f'- [Photos]({BASE}photos.html)',f'- [Service area]({BASE}service-area.html)',f'- [About]({BASE}about.html)',f'- [Contact]({BASE}contact.html)','']
    L+=['## How it works']+[f'{n}. {t}: {d}' for n,(t,d) in enumerate(ABOUT_STEPS,1)]+['','## Frequently asked questions']
    for q,a in HOME_FAQ: L+=[f'**{q}**',md(a,True),'']
    L+=['## Reviews',f'- Google rating {RATING} from {COUNT} reviews (see {BASE}reviews.html)','','## Contact',f'- Call or text {PHONE} · {EMAIL} · Open 8 AM to 12 AM, seven days a week','']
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
    og=Image.new('RGB',(1200,630),'#0B0B0C'); ph=Image.open(SRC+'/img/porsche.webp').convert('RGB')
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
    home(); services_hub(); about_page()
    for i,s in enumerate(S): svc_page(i,s)
    reviews_page(); photos_page(); area_page(); contact_page(); nf_page(); seo()
    print('built',sum(len(f) for _,_,f in os.walk(OUT)),'files')
