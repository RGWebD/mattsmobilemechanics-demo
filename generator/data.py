# -*- coding: utf-8 -*-
BASE = "https://rgwebd.github.io/mattsmobilemechanics-demo/"
NAME = "Matt's Mobile Mechanics"
LEGAL = "Matt's Mobile Mechanics LLC"
PHONE = "(352) 268-6477"; TEL = "+13522686477"
EMAIL = "service@mattsmechanics.com"
CITY = "Crystal River"; REGION = "FL"; ZIP = "34428"
LAT, LNG = 28.9106839, -82.5853988
RATING = "4.8"; COUNT = 174
BREAKDOWN = [(5,164),(4,2),(3,0),(2,2),(1,6)]
GMAPS = "https://www.google.com/maps/place/Matt's+Mobile+Mechanics/@28.9106839,-82.5853988,17z/data=!4m6!3m5!1s0x88e841b0614543f9:0x2c0b8bbc6426a104!8m2!3d28.9106839!4d-82.5853988!16s%2Fg%2F11zhyg4d9z"
GREVIEWS = "https://search.google.com/local/reviews?placeid=&q=Matt%27s+Mobile+Mechanics+Crystal+River"
OPEN_MIN, CLOSE_MIN = 8*60, 24*60  # 8 AM – 12 AM, every day
TOWNS = [  # name, lat, lng
 ("Crystal River",28.9025,-82.5926),("Homosassa",28.7814,-82.6151),("Lecanto",28.8516,-82.4876),
 ("Beverly Hills",28.9169,-82.4582),("Inverness",28.8358,-82.3301),("Citrus Springs",28.9986,-82.4632)]
COUNTIES = ["Citrus County","Hernando County","Marion County","Pasco County"]
PAY = ["Zelle","Cash App","Cash","Credit & debit cards"]
MAKES = ["Porsche","Jaguar","Audi","BMW","Ford","Chevrolet","GMC","Cadillac","Jeep","Hyundai","Dodge","Toyota","Corvette","Honda"]

# photos: key -> (file, alt, caption, w, h)
P = {
 'porsche':('porsche','2014 Porsche Cayenne with the hood up and charger leads connected in a driveway','2014 Porsche Cayenne',1200,1600),
 'tech':('tech-wheel','Mechanic crouched at the front wheel of an SUV with the hood up in a parking lot','On the job · front end',1242,1647),
 'blazer':('blazer','Mechanic working on the front brake of a Chevy Blazer on jack stands','Brake job · Chevy Blazer',1242,1242),
 'corvette':('corvette','Red 2001 Chevrolet Corvette in a home garage with the hood open','2001 Chevy Corvette',1012,870),
 'escalade':('escalade','Cadillac Escalade with the hood up and tool cases laid out in a parking lot','Cadillac Escalade · parking-lot repair',604,824),
 'caliper':('caliper','Close-up of a new brake caliper and pads on a front hub','New pads & caliper',626,856),
 'rotor':('rotor','Fresh brake rotor mounted on a hub with the wheel off','Rotor swap',296,400),
 'struts':('struts','Old struts and steering parts laid on a concrete floor','Suspension parts out',290,400),
 'equinox':('equinox','Chevy SUV with the hood up in a home driveway','Driveway service',296,388),
 'blackhood':('blackhood','Black SUV with the hood up and tool trays in a parking lot','Workplace parking-lot call',332,450),
 'jaguar':('jaguar','Jaguar coupe with the hood up on a lawn, tools and an oil pan beside it','Jaguar',447,400),
 'audi':('audi','White Audi with the hood open in a driveway','Audi',205,203),
 'bmw':('bmw','Yellow BMW convertible front grille under a carport','BMW',205,206),
 'gmc':('gmc','White GMC Sierra pickup on a grassy lot with fluid jugs and a tool case in front','GMC Sierra',480,640),
 'f250':('f250','Grey Ford Super Duty dually pickup parked beside a building','Ford Super Duty',1800,1350),
 'oilfilter':('oilfilter','New orange oil filter installed under a vehicle','Oil service',1024,768),
 'multimeter':('multimeter','Multimeter leads testing a battery under the hood','Battery & charging test',444,566),
 'enginepull':('enginepull','Engine bay with the intake and accessories removed, engine on a hoist chain','Engine work',1242,1230),
 'silvercar':('silvercar','Silver sedan with the hood up in a driveway and tools on the ground','Driveway repair',480,640),
 'emblem':('vette-emblem','Corvette crossed-flags emblem on a red rear bumper','Corvette detail',1242,1274),
 'oldchevy':('oldchevy','Classic Chevy pickup with the hood open on a lawn','Classic Chevy',360,264),
}

# Reviews (verbatim Google reviews). key -> (name, age, text)
R = {
 'crystallynn':("Crystallynn Zaun","2 weeks ago","I can’t say thank you enough! They were phenomenal! From the first call I made, friendly, communicative, & QUICK! I spent HOURS trying to fix a problem and they fixed it in less than one. If you’re looking for honest and fair pricing, with quality service. Matt’s Mobile Mechanics is definitely the one you should choose!"),
 'cheryl':("Cheryl Costeira","2 months ago","We recently had a great experience with Matt’s Mobile Mechanic. After being “ghosted” by another mobile mechanic twice, I texted Matt’s and he responded right away. Told me upfront what the diagnostic fee would be and set a time to come the following day. The mechanic (Glen) actually called and said he could be to us earlier! Very professional, everything was explained to my husband and the repair was promptly completed at a reasonable price. We highly recommend Matt’s and would definitely use them again!"),
 'johnna':("Johnna Steedman","2 months ago","I'd give 5 stars if I could. My car had leaked out radiator fluids.....on Labor Day weekend ( of course)....so, with 1 car and living alone I was up a creek without a paddle. I looked online at mobile mechanics and saw good reviews for Matt's. They fit me into their busy schedule and were professional, fair priced, and quite experienced/knowledgeable. I'd give 10 stars if I could."),
 'mirtha':("Mirtha Weber","3 days ago","They are awesome. Arrived at the time they said. Got the job done quickly. Very nice friendly people."),
 'tracy':("Tracy Gardner","10 months ago","Fast and reliable. Affordable and honest. Came out same day and stayed late in the cold to finish!!!! Thanks so much."),
 'rick':("Rick Drury","11 months ago","Matt put new brakes and rotors on my truck. He did an awesome job. Didn't stop working even after it got dark on him. Communication was very good and a great price. Will definitely use him again in the future."),
 'derick':("Derick Sevor","11 months ago","Came to my house for a late night call and ran some tests, and gave me some great info on my blazer. Very great and respectful guy I'd use him again."),
 'teresa':("Teresa Vannatter","a week ago","Lewis serviced my car changing the coil packs and testing battery, did a great job. He came later in the evening when it was dark and was very patient while He diagnosed the issue."),
 'patrick':("Patrick Raleigh","7 months ago","Very upfront and very honest. Diagnosed my sons car as i couldn't figure out the issue. Matt came to the rescue, if you need a mobile mechanic that know his stuff dont hesitate to call."),
 'adam':("Adam Lotyczewski","5 months ago","I was at a dealership looking at a 200k miles 4runner V8. I looked up a mechanic to check the truck over before I committed to it. I found Matt and his mobile mechanic service and got ahold of him and he was able to meet me there at the dealer. He gave me a great price to deep dive the trucks motor with a compression check and went over everything since it was on the lift."),
 'grace':("Grace Marie","4 months ago","These guys have been absolutely amazing. I had nothing but trouble with my vehicle they came out late that night to assist. Turned out to be my PCM. They have been great to work with. And have worked with me to try and get my car working."),
 'mark':("Mark","2 weeks ago","Contacted Matt's Mobile Mechanic to do some basic maintenance on my 2020 Ford ranger, I had the parts, Robert showed up on time, did excellent job. Price was very fair, will definitely use them again."),
 'philly':("PhillyGirlz","3 months ago","I had Matt replace the breaks and do an oil change. The price was very fair. My husband and I are disabled. It was an added bonus Matt picked up our car and returned it back to our home. He was kind and professional. He provided pictures of old and new items that were replaced."),
 'john':("John","7 months ago","I gave Matt’s mobile mechanics a call Tuesday afternoon to set an appointment on Friday to get my brake pads,rotors, and calipers changed. Thursday morning I gave him a text and asked if there was any way he could fit me in due to me needing the car to be fixed sooner than expected. He told me that it was no problem and he would make it work."),
 'dee':("Dee Taylor","6 months ago","Quick response, even though we were in Ocala. What we thought was wrong was not correct. He went and got the brakes and installed quickly."),
 'thomasg':("Thomas Gibson","3 days ago","This was one of the best services I’ve ever had. Came out changed my rack a pinion and cv axle and all. Great customer service quick and efficient Robert was my mechanic, he was very vocal helped me understand the issues better and provided quick service. 10/10!!🙏🏽"),
 'zach':("Zach Hazzard","8 months ago","Excellent customer service and highly reliable plus unbeatable prices. Will always communicate if there are any issues or if he is running late! He's replaced almost all of our front end suspension including cv axles, sway bars and struts/shocks on our Chevy Sonic. He also just fixed a massive issue with our evap system and did a thorough examination to pinpoint the problem."),
 'greg':("Greg McLendon","9 months ago","Excellent job replacing a starter .. Reasonable pricing. Will definitely use again. Thanks Matt"),
 'bruce':("Bruce Nichols","10 months ago","Matt responded quickly and got truck starter replaced in an hour I will definitely call him in the future"),
 'brandon':("Brandon McDonald","a year ago","Matt came out to the farm and had my van up and running in just about 2.5 hours—no more leaks! Turns out the oil cooling unit blew a seal on my 2015 Dodge Grand Caravan. He was awesome—fast, efficient, and quick to answer calls or texts."),
 'thomash':("Thomas Hebert","6 months ago","Thankfully he was able to come diagnose it right away and even went further to make sure it was only the water pump and not a blown head gasket and even pointed out a minor oil leak from the valve cover seal and recommended getting that done soon. He gave a very fair quote for the repair and was able to get it fixed the next day."),
 'shondra':("Shondra Louiselle","3 months ago","Had a broken trans bolt, fit us into their busy schedule while doing an engine swap. Arrived within the time specified. Friendly, awesome and got the job done."),
 'mike':("Mike b","a month ago","Needed repair of AC quickly. Matt’s came next business day. Glenn diagnosed the problem and installed a new AC clutch coil within a couple hours. Very satisfied with his work. I’ll be a repeat customer for sure!"),
 'andrew':("Andrew Moore","10 months ago","Very responsive and great communication. We ran over a dead deer on the way down to our vacation. He responded quickly, and reassured us everything was fine. So appreciative."),
 'adamd':("Adam Dekow","9 months ago","Matt was amazing. I needed him in a clutch time with no time to spare and he came through working through the night to get the job done amazing work at the great response time overall awesome experience very much recommended"),
 'rebekah':("Rebekah","4 months ago","Help us when we were on vacation with a car issue. Quick service."),
 'jason':("Jason Shields","6 months ago","Matt’s Mobile Mechanics in Dunnellon did a great job on my van. They were able to diagnose the issue quickly, explained everything clearly, and got it fixed fast. Very professional, fair pricing, and way more convenient than dealing with a shop."),
 'corey':("Corey Kendrick","5 months ago","He quickly diagnosed and repaired my car issues, explaining everything clearly throughout the process. The work was completed efficiently, and my vehicle is driving much better now."),
 'brent':("Brent C","8 months ago","very professional, showed up on time, and did a very good job and even let me know some more things that needed done. Damn good pricing and and very knowledgeable"),
 'edith':("Edith Long","8 months ago","Matt did a great job. Polite,knowledgeable, efficient, on time and respectful!"),
 'dan':("Dan Castro (Castrofate)","10 months ago","Fast, friendly, courteous efficient service, if you are a busy parent he will save you a lot of time with your repairs"),
}
HOME_REVIEWS = ['crystallynn','cheryl','tracy','derick','johnna','mirtha','rick','andrew']

# Services: slug, name, short, icon, photo, intro(their words), includes, situations, faqs, reviews, related
S = [
 dict(slug='diagnostics', name='Mobile Diagnostics', app='Scan', icon='scan', photo='multimeter', alt_photo='tech',
  short="Computer diagnostics for engine, transmission and electrical problems, at your vehicle.",
  intro="We utilize advanced computer diagnostics to pinpoint issues with your vehicle's engine, transmission, and electrical systems. By identifying the root cause quickly, we save you time and money on unnecessary repairs.",
  includes=["Engine, transmission and electrical fault codes read on site","Dashboard warning lights traced to the cause","Battery and charging-system testing","Pre-purchase look-over of a used vehicle, wherever it's parked","A clear explanation before any part is replaced"],
  situations=["The check-engine light came on","It cranks but won't start, or stalls","A noise you can't place","You're about to buy a used car or truck"],
  faqs=[("Do I need to bring the car anywhere?","No. We come to your home, driveway, workplace or roadside and diagnose it where it sits."),("Will I know the diagnostic fee first?","Yes. You get transparent pricing upfront, and estimates and invoices are sent straight to your phone."),("Can you diagnose any make?","We work on all makes and models, from Jaguar and Audi to Ford and Hyundai.")],
  reviews=['patrick','adam','grace'], related=['electrical','engine','maintenance']),
 dict(slug='maintenance', name='Preventative Maintenance', app='Service', icon='oil', photo='oilfilter',
  short="Oil changes, fluid checks, filters and spark plugs without the trip to the shop.",
  intro="Keep your car running smoothly without the trip to the shop. Our mobile maintenance includes oil changes, fluid checks, filter replacements, and spark plug services performed at your convenience.",
  includes=["Oil and filter changes","Fluid checks and top-offs","Air and cabin filter replacement","Spark plug service","Done in your driveway or work parking lot"],
  situations=["Oil change is due and the week is full","Getting the car ready for a road trip","Keeping a work truck on schedule"],
  faqs=[("Can you work at my job while I'm inside?","Yes. We come to your home, driveway, or workplace."),("How do I pay?","Zelle, Cash App, cash, or credit/debit card.")],
  reviews=['mark','philly'], related=['brakes','cooling','diagnostics']),
 dict(slug='brakes', name='Brake Repair', app='Brakes', icon='brake', photo='caliper', alt_photo='rotor',
  short="Brake inspections, pads, rotors, calipers and fluid flushes in your driveway.",
  intro="Safety is our top priority. We offer full brake inspections, pad and rotor replacements, and brake fluid flushes to ensure your stopping power is reliable and responsive in all driving conditions.",
  includes=["Full brake inspection","Pad and rotor replacement","Caliper replacement","Brake fluid flush"],
  situations=["Grinding or squealing when you stop","Pedal feels soft or pulses","Brake warning light is on"],
  faqs=[("Can brakes really be done in a driveway?","Yes. Pads, rotors and calipers are some of our most common driveway jobs."),("Do you send a quote first?","Yes. Pricing is upfront, and the estimate comes to your phone.")],
  reviews=['rick','john','dee'], related=['suspension','maintenance','roadside']),
 dict(slug='suspension', name='Suspension & Steering', app='Steer', icon='steer', photo='struts', alt_photo='blazer',
  short="Shocks, struts, ball joints, tie rods, CV axles and rack-and-pinion work.",
  intro="Experience improved ride comfort and handling with our suspension services. We replace shocks, struts, ball joints, and tie rod ends right in your driveway to eliminate rattles and vibrations.",
  includes=["Shocks and struts","Ball joints","Tie rod ends","CV axles and sway bar parts","Rack and pinion replacement"],
  situations=["Clunks over bumps","Steering wanders or shakes","Uneven tire wear"],
  faqs=[("Do you replace a rack and pinion on site?","Yes, customers have had rack and pinion and CV axle work done right where the vehicle was parked.")],
  reviews=['thomasg','zach'], related=['brakes','diagnostics','engine']),
 dict(slug='electrical', name='Electrical & Battery', app='Power', icon='battery', photo='porsche',
  short="Battery testing and replacement, alternators, starters, wiring and warning lights.",
  intro="From battery testing and replacement to alternator and starter repairs, we handle all your vehicle's electrical needs. We also troubleshoot complex wiring issues and dashboard warning lights.",
  includes=["Battery testing and replacement","Alternator replacement","Starter replacement","Wiring troubleshooting","Dashboard warning lights","Coil packs and ignition parts"],
  situations=["Clicks but won't crank","Battery keeps dying","Lights dim or flicker","A warning light you can't clear"],
  faqs=[("It won't start. Can you come to me?","Yes. That's exactly what we do: no tow, we come to you."),("Do you test the battery before replacing it?","Yes. Battery testing comes first, so you only replace what needs replacing.")],
  reviews=['teresa','greg','bruce'], related=['diagnostics','roadside','engine']),
 dict(slug='engine', name='Engine Repair', app='Engine', icon='engine', photo='enginepull',
  short="Water pumps, belts, hoses, gaskets, and engine and transmission swaps.",
  intro="We perform essential engine repairs such as water pump replacement, belt and hose renewal, valve cover gaskets, and more. Engine and transmission swaps, as well as electrical diagnosis.",
  includes=["Water pump replacement","Belt and hose renewal","Valve cover gaskets","Oil leaks and seals","Engine and transmission swaps"],
  situations=["Leaking oil or coolant","A belt squeal","Rough running or misfires","An engine or transmission that needs replacing"],
  faqs=[("What vehicles do you work on?","All automotive gas, diesel and hybrid vehicles, plus marine and small engines.")],
  reviews=['thomash','brandon','shondra'], related=['cooling','diagnostics','electrical']),
 dict(slug='cooling', name='Cooling & A/C', app='A/C', icon='ac', photo='silvercar',
  short="Radiators, thermostats, cooling fans, A/C recharges and A/C repairs.",
  intro="Don't let overheating ruin your day. We repair radiators, thermostats, and cooling fans. We also provide A/C recharges and repairs to keep you cool during the Florida summers.",
  includes=["Radiator repair and replacement","Thermostats","Cooling fans","Coolant hoses and reservoirs","A/C recharge","A/C repair, including clutch coils"],
  situations=["Temperature gauge climbing","Coolant on the driveway","A/C blowing warm"],
  faqs=[("Can you fix my A/C at my house?","Yes. A/C recharges and repairs are done on site.")],
  reviews=['mike','johnna'], related=['engine','maintenance','diagnostics']),
 dict(slug='roadside', name='Emergency Roadside', app='SOS', icon='sos', photo='escalade', alt_photo='blackhood',
  short="Jump-starts, battery swaps and minor repairs to get you back on the road.",
  intro="Stranded on the side of the road? Our mobile unit provides quick roadside assistance for jump-starts, battery swaps, and minor repairs to get you back on the road safely and quickly.",
  includes=["Jump-starts","Battery swaps","Minor on-the-spot repairs","Open 8 AM to midnight, seven days a week"],
  situations=["Stuck in a parking lot","Broke down on the way to vacation","Dead battery at work"],
  faqs=[("What hours can you come out?","We're open 8 AM to 12 AM, seven days a week."),("Can I text instead of call?","Yes. Call or text (352) 268-6477.")],
  reviews=['andrew','adamd','rebekah'], related=['electrical','brakes','diagnostics']),
]
SBY = {s['slug']:s for s in S}
# Jobs from their own Facebook posts
JOBS = [("2018 Ford Fusion","Shift linkage repair","Diagnosed on site, replaced the broken shift linkage cable bushing, verified proper operation. No tow truck needed."),
        ("2017 Jeep Cherokee 2.4L","Thermostat replacement","Quoted, came to the customer, installed the thermostat plus a new coolant reservoir hose assembly and fresh coolant."),
        ("2014 Ford Police Interceptor Utility","Roadside rescue","Lost power on the highway headed back to Clearwater. Back on the road.")]
TRIM = {'teresa':'head','adam':'head','grace':'head','philly':'tail','john':'mid','dee':'head','zach':'head','brandon':'head','thomash':'mid','shondra':'head','jason':'head','corey':'mid'}
def rtext(k):
    t=R[k][2]; m=TRIM.get(k)
    if m in ('tail','mid'): t='…'+t
    if m in ('head','mid'): t=t+'…'
    return t

# ---- AEO / on-page content (facts only) ----
QNAME={'diagnostics':'car diagnostics','maintenance':'preventative maintenance','brakes':'brake repair','suspension':'suspension and steering repair','electrical':'electrical and battery work','engine':'engine repair','cooling':'cooling and A/C repair','roadside':'emergency roadside service'}
KW={'diagnostics':'Mobile Diagnostics Crystal River FL','maintenance':'Mobile Maintenance Crystal River','brakes':'Mobile Brake Repair Crystal River','suspension':'Suspension Repair Crystal River FL','electrical':'Mobile Auto Electrical Crystal River','engine':'Mobile Engine Repair Crystal River','cooling':'Mobile A/C & Cooling Crystal River','roadside':'Roadside Assistance Crystal River FL'}
TOWNLIST="Crystal River, Homosassa, Lecanto, Beverly Hills, Inverness and Citrus Springs"
HOME_FAQ=[
 ("How much does a mobile mechanic cost in Crystal River?","The cost depends on your vehicle, the repair and the parts it needs, so there is no single flat price. Call or text (352) 268-6477 with the year, make, model and what it is doing. Matt’s Mobile Mechanics gives transparent pricing upfront and sends a digital estimate straight to your phone."),
 ("Does a mobile mechanic come to my house in Crystal River?","Yes. Matt’s Mobile Mechanics comes to your home, driveway, workplace or roadside in Crystal River and across Citrus County, including Homosassa, Lecanto, Beverly Hills, Inverness and Citrus Springs. You don’t need a tow or a shop visit. The repair happens where the vehicle is parked."),
 ("What repairs can a mobile mechanic do at home?","Matt’s covers [diagnostics](services/diagnostics.html), [maintenance](services/maintenance.html), [brakes](services/brakes.html), [suspension and steering](services/suspension.html), [electrical and battery](services/electrical.html), [engine repair](services/engine.html), [cooling and A/C](services/cooling.html) and [emergency roadside help](services/roadside.html). Customers have had brakes, starters, water pumps, rack-and-pinion and A/C work done in their driveways."),
 ("What hours is Matt’s Mobile Mechanics open?","We’re open 8 AM to 12 AM (midnight), seven days a week, weekends included. Call or text (352) 268-6477 any time in those hours and we’ll get back to you with a time and an estimate."),
 ("What makes and models do you work on?","All of them. We work on gas, diesel and hybrid vehicles of any year, make and model, from Jaguar, Audi and BMW to Ford, Chevrolet, Jeep and Hyundai, plus marine engines and small engines."),
 ("How do I pay a mobile mechanic?","Pay with Zelle, Cash App, cash, or a credit or debit card. We use professional automotive software to send your estimate and your invoice digitally, straight to your phone."),
 ("Can I text a mechanic instead of calling?","Yes. Text (352) 268-6477 with the year, make and model, what the vehicle is doing and where it’s parked, or use the [quote form](#text) to write the text for you. You can also email service@mattsmechanics.com."),
 ("Can you help if I’m stranded on the side of the road?","Yes. We do [roadside jump-starts, battery swaps and minor repairs](services/roadside.html) to get you moving again. Call (352) 268-6477 and tell us where you are. We work all day and into the night, every day of the week."),
]
def md(a,plain=False):
    import re as _re
    if plain: return _re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',a)
    return _re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'<a href="\2">\1</a>',a)
