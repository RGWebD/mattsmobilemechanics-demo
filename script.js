(()=>{"use strict";
const $=(s,c=document)=>c.querySelector(s),$$=(s,c=document)=>[...c.querySelectorAll(s)];
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const TEL='+13522686477';
document.documentElement.classList.add('js');
/* ---- Crystal River time ---- */
function et(){const p=new Intl.DateTimeFormat('en-US',{timeZone:'America/New_York',hour:'numeric',minute:'2-digit',hourCycle:'h23',weekday:'short'}).formatToParts(new Date());const g=t=>p.find(x=>x.type===t).value;const h=+g('hour')%24,m=+g('minute');return{h,m,mins:h*60+m,wd:g('weekday')}}
function fmt(h,m){const ap=h<12?'AM':'PM';const hh=h%12||12;return hh+':'+String(m).padStart(2,'0')+(arguments[2]?'':' '+ap)}
const OPEN=480;
function status(){const t=et();const open=t.mins>=OPEN;const left=1440-t.mins,until=OPEN-t.mins;
 $$('[data-status]').forEach(el=>{el.classList.toggle('open',open);el.classList.toggle('closed',!open);
  el.textContent=open?'Open now · until 12 AM':'Closed · opens 8 AM'});
 $$('[data-clock]').forEach(el=>el.textContent=fmt(t.h,t.m,1));
 $$('[data-clock-ap]').forEach(el=>el.textContent=fmt(t.h,t.m));
 $$('[data-left]').forEach(el=>{if(open){const h=Math.floor(left/60),m=left%60;el.textContent=`Open for ${h} h ${m} m more tonight`}else{const h=Math.floor(until/60),m=until%60;el.textContent=`Back on the road in ${h} h ${m} m`}});
 $$('[data-openword]').forEach(el=>el.textContent=open?'Open':'Closed');
 const n=$('.dial .needle');if(n)n.style.transform=`rotate(${t.mins/1440*360}deg)`;
 $$('.bars .now').forEach(el=>{el.style.bottom=(t.mins/1440*100)+'%';const e=$('em',el);if(e)e.textContent='Now · '+fmt(t.h,t.m)});
 sky(t);return t}
/* ---- live sky ---- */
function sky(t){const h=t.h+t.m/60;let s1,s2,stars=0,night=false,orb='#FFE9B0',oy='8%';
 if(h>=8&&h<16.5){s1='#9FD3EA';s2='#F7F5F1';oy='6%'}
 else if(h>=16.5&&h<18.5){s1='#F6B27A';s2='#F7E7D6';orb='#FFD27A';oy='30%'}
 else if(h>=18.5&&h<20){s1='#3B2A5C';s2='#F07A4A';orb='#FF9A5A';oy='58%';stars=.4;night=true}
 else if(h>=6&&h<8){s1='#F4B9A0';s2='#F7EDE4';orb='#FFD9A8';oy='50%'}
 else{s1='#0A1222';s2='#1C2B44';orb='#E9EEF7';oy='10%';stars=1;night=true}
 $$('.hero,.phero').forEach(el=>{el.style.setProperty('--sky1',s1);el.style.setProperty('--sky2',s2);el.style.setProperty('--stars',stars);el.style.setProperty('--orb',orb);el.style.setProperty('--orby',oy);el.classList.toggle('night',night)})}
status();setInterval(status,30000);
/* today bar */
const wdI={Mon:0,Tue:1,Wed:2,Thu:3,Fri:4,Sat:5,Sun:6}[et().wd];$$('.bars .bc').forEach((b,i)=>b.classList.toggle('today',i===wdI));
/* ---- header: battery meter + mobile bar ---- */
const mbar=$('.mbar');
function onScroll(){const d=document.documentElement;const sp=Math.min(1,scrollY/Math.max(1,d.scrollHeight-innerHeight));d.style.setProperty('--sp',sp.toFixed(3));$$('[data-batt]').forEach(e=>e.textContent=Math.round(sp*100)+'%');if(mbar)mbar.classList.add('show')}
addEventListener('scroll',onScroll,{passive:true});onScroll();
/* ---- nav ---- */
$$('.dd').forEach(dd=>{const b=$('.dd-btn',dd);b.addEventListener('click',e=>{e.stopPropagation();const o=!dd.classList.contains('open');dd.classList.toggle('open',o);b.setAttribute('aria-expanded',o)})});
document.addEventListener('click',e=>{$$('.dd.open').forEach(dd=>{if(!dd.contains(e.target)){dd.classList.remove('open');$('.dd-btn',dd).setAttribute('aria-expanded','false')}})});
document.addEventListener('keydown',e=>{if(e.key==='Escape'){$$('.dd.open').forEach(dd=>{dd.classList.remove('open');$('.dd-btn',dd).setAttribute('aria-expanded','false')});closeMenu()}});
const mt=$('.mtog'),mn=$('.mnav');
function closeMenu(){if(mn&&mn.classList.contains('open')){mn.classList.remove('open');mt.setAttribute('aria-expanded','false');document.body.style.overflow=''}}
if(mt)mt.addEventListener('click',()=>{const o=!mn.classList.contains('open');mn.classList.toggle('open',o);mt.setAttribute('aria-expanded',o);document.body.style.overflow=o?'hidden':''});
$$('.mnav .acc').forEach(b=>b.addEventListener('click',()=>{const s=b.nextElementSibling;const o=s.hidden;s.hidden=!o;b.setAttribute('aria-expanded',o)}));
/* ---- reveal ---- */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');if(e.target.matches('.pstep'))e.target.classList.add('on');io.unobserve(e.target);odoGo(e.target)}}),{threshold:.15,rootMargin:'0px 0px -6% 0px'});
$$('[data-r],.bars,.pstep,[data-odo-wrap]').forEach(el=>RM?(el.classList.add('in','on'),odoGo(el)):io.observe(el));
requestAnimationFrame(()=>$$('.hero,.phero').forEach(h=>h.classList.add('go')));
/* ---- odometer ---- */
function odoBuild(el){if(el._b)return;el._b=1;const v=el.dataset.odo;el.setAttribute('aria-hidden','true');el.innerHTML=[...v].map(ch=>/\d/.test(ch)?`<span class="d"><span>${'0123456789'.split('').map(n=>`<i>${n}</i>`).join('')}</span></span>`:`<span class="fx">${ch}</span>`).join('')}
$$('[data-odo]').forEach(odoBuild);
function odoGo(root){const els=root.matches&&root.matches('[data-odo]')?[root]:$$('[data-odo]',root);els.forEach(el=>{const v=el.dataset.odo;let k=0;$$('.d>span',el).forEach((col,i)=>{});const ds=[...v].filter(c=>/\d/.test(c));$$('.d>span',el).forEach((col,i)=>{const n=+ds[i];col.style.transitionDelay=(RM?0:i*120)+'ms';col.style.transform=`translateY(-${n}em)`})})}
/* ---- phone slideshow prop ---- */
$$('[data-phone]').forEach(ph=>{const imgs=$$('.slides img',ph),ty=$('.typing',ph);if(imgs.length<2)return;let i=0,timer=null,paused=false;
 const show=n=>{i=(n+imgs.length)%imgs.length;const im=imgs[i];im.loading='eager';imgs.forEach(x=>x.classList.toggle('on',x===im))};
 const go=d=>{if(RM||!ty){show(i+d);return}ty.classList.add('on');setTimeout(()=>{ty.classList.remove('on');show(i+d)},650)};
 const sched=()=>{clearInterval(timer);if(!RM)timer=setInterval(()=>{if(!paused&&!document.hidden)go(1)},5200)};
 $$('[data-pnav]',ph.closest('.phone-col')||ph).forEach(b=>b.addEventListener('click',()=>{go(+b.dataset.pnav);sched()}));
 ph.addEventListener('mouseenter',()=>paused=true);ph.addEventListener('mouseleave',()=>paused=false);ph.addEventListener('focusin',()=>paused=true);ph.addEventListener('focusout',()=>paused=false);
 setTimeout(()=>imgs.forEach(x=>x.loading='eager'),1200);sched()});
/* ---- app grid info ---- */
const ai=$('.appinfo');if(ai){$$('.apps .app').forEach(a=>{const f=()=>{$('h3',ai).textContent=a.dataset.name;$('p',ai).textContent=a.dataset.short;$('.btn',ai).href=a.getAttribute('href');$('.btn span',ai).textContent='Open '+a.dataset.name};a.addEventListener('mouseenter',f);a.addEventListener('focus',f)})}
/* ---- reviews carousel ---- */
$$('.rv-scroller').forEach(sc=>{const tr=$('.rv-track',sc);let paused=false,t;const step=d=>{const c=tr.querySelector('.rv');const w=c?c.getBoundingClientRect().width+18:300;const end=tr.scrollLeft+tr.clientWidth>=tr.scrollWidth-8;tr.scrollTo({left:d>0&&end?0:tr.scrollLeft+d*w,behavior:RM?'auto':'smooth'})};
 $$('[data-rv]',sc).forEach(b=>b.addEventListener('click',()=>step(+b.dataset.rv)));
 ['mouseenter','focusin','touchstart'].forEach(ev=>sc.addEventListener(ev,()=>paused=true,{passive:true}));['mouseleave','focusout'].forEach(ev=>sc.addEventListener(ev,()=>paused=false));
 if(!RM){const vis=new IntersectionObserver(es=>es.forEach(e=>{clearInterval(t);if(e.isIntersecting)t=setInterval(()=>{if(!paused&&!document.hidden)step(1)},6500)}));vis.observe(sc)}});
/* ---- compose a text ---- */
const cf=$('form.cmp');if(cf){const out=$('[data-out]'),sms=$('[data-sms]'),mail=$('[data-mail]');
 const q=new URLSearchParams(location.search).get('svc');const sel=cf.elements.svc;if(q&&sel&&sel.tagName==='SELECT'){sel.value=q}
 const build=()=>{const v=n=>(cf.elements[n]&&cf.elements[n].value||'').trim();let svc='';const se=cf.elements.svc;if(se&&se.value){svc=se.tagName==='SELECT'?se.options[se.selectedIndex].text:(document.querySelector('h1')||{}).textContent||''}
  const town=v('town'),when=v('when');
  let s='Hi Matt\u2019s! ';s+=v('veh')?`My ${v('veh')}`:'My vehicle';s+=svc&&svc!=='Not sure yet'?` needs help with: ${svc.toLowerCase()}.`:' needs a look.';
  if(v('note'))s+=` ${v('note')}`;if(town)s+=`\nWhere: ${town}`;if(when)s+=`\nWhen: ${when}`;if(v('phone'))s+=`\nCall or text me back at ${v('phone')}.`;if(v('name'))s+=`\n\u2014 ${v('name')}`;return s};
 const smsH=s=>`sms:${TEL}?&body=${encodeURIComponent(s)}`;
 const up=()=>{const s=build();out.textContent=s;if(sms)sms.href=smsH(s);if(mail)mail.href=`mailto:service@mattsmechanics.com?subject=${encodeURIComponent('Service request')}&body=${encodeURIComponent(s)}`};
 $$('.qb',cf).forEach(b=>b.addEventListener('click',()=>{const on=b.getAttribute('aria-pressed')!=='true';$$(`.qb[data-qk="${b.dataset.qk}"]`,cf).forEach(x=>x.setAttribute('aria-pressed','false'));b.setAttribute('aria-pressed',on?'true':'false');cf.elements[b.dataset.qk].value=on?b.dataset.val:'';up()}));
 cf.addEventListener('input',up);cf.addEventListener('change',up);cf.addEventListener('submit',e=>{e.preventDefault();location.href=smsH(build())});cf._build=build;up()}
/* ---- slide to call ---- */
$$('.slide2call').forEach(s=>{const k=$('.knob',s);let x0=null,max=0,cur=0;
 k.addEventListener('pointerdown',e=>{x0=e.clientX-cur;max=s.clientWidth-k.offsetWidth-12;k.setPointerCapture(e.pointerId);e.preventDefault()});
 k.addEventListener('pointermove',e=>{if(x0===null)return;cur=Math.max(0,Math.min(max,e.clientX-x0));s.style.setProperty('--kx',cur+'px')});
 const end=e=>{if(x0===null)return;x0=null;if(cur>=max*.92){s.classList.add('done');s.style.setProperty('--kx',max+'px');location.href=k.href}else{cur=0;s.style.setProperty('--kx','0px')}};
 k.addEventListener('pointerup',end);k.addEventListener('pointercancel',end);k.addEventListener('click',e=>{if(cur>0)e.preventDefault()})});
/* ---- lightbox (camera roll) ---- */
let lb=null;
$$('.roll').forEach(roll=>roll.addEventListener('click',e=>{const b=e.target.closest('button[data-full]');if(!b)return;const items=$$('button[data-full]',roll).filter(x=>x.offsetParent);open(items,items.indexOf(b),b)}));
function open(items,i,from){if(!lb){lb=document.createElement('div');lb.className='tlb';lb.setAttribute('role','dialog');lb.setAttribute('aria-modal','true');lb.setAttribute('aria-label','Photo viewer');
 lb.innerHTML='<div class="bar"><span data-c></span><button type="button" data-x aria-label="Close"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div><figure><img alt=""><figcaption class="sr"></figcaption></figure><div class="nv"><button type="button" data-p aria-label="Previous photo"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M15 5l-7 7 7 7"/></svg></button><button type="button" data-n aria-label="Next photo"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M9 5l7 7-7 7"/></svg></button></div>';document.body.appendChild(lb)}
 lb.hidden=false;let k=i;const im=$('img',lb),c=$('[data-c]',lb),fc=$('figcaption',lb);
 const set=n=>{k=(n+items.length)%items.length;const b=items[k];im.src=b.dataset.full;im.alt=$('img',b).alt;c.textContent=`${k+1} / ${items.length}`;fc.textContent=im.alt};set(k);
 const close=()=>{lb.hidden=true;im.removeAttribute('src');document.removeEventListener('keydown',kd);from&&from.focus()};
 const kd=e=>{if(e.key==='Escape')close();if(e.key==='ArrowRight')set(k+1);if(e.key==='ArrowLeft')set(k-1);if(e.key==='Tab'){const f=$$('button',lb);const a=f.indexOf(document.activeElement);if(e.shiftKey&&a<=0){e.preventDefault();f[f.length-1].focus()}else if(!e.shiftKey&&a===f.length-1){e.preventDefault();f[0].focus()}}};
 document.addEventListener('keydown',kd);$('[data-x]',lb).onclick=close;$('[data-p]',lb).onclick=()=>set(k-1);$('[data-n]',lb).onclick=()=>set(k+1);lb.onclick=e=>{if(e.target===lb)close()};
 let sx=null;lb.ontouchstart=e=>sx=e.touches[0].clientX;lb.ontouchend=e=>{if(sx===null)return;const dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>40)set(k+(dx<0?1:-1));sx=null};
 $('[data-x]',lb).focus()}
/* ---- filters on roll ---- */
$$('[data-filter]').forEach(b=>b.addEventListener('click',()=>{const f=b.dataset.filter;$$('[data-filter]').forEach(x=>x.setAttribute('aria-pressed',x===b));$$('.roll button[data-full]').forEach(x=>x.hidden=!(f==='all'||x.dataset.tag.includes(f)))}));
/* ---- intro: lock screen ---- */
const lock=$('.lock');if(lock){if(RM||sessionStorage.getItem('mm_intro')){lock.remove()}else{sessionStorage.setItem('mm_intro','1');lock.hidden=false;lock.removeAttribute('aria-hidden');const t=et();$('.lt',lock).textContent=fmt(t.h,t.m,1);$('.ld',lock).textContent=new Intl.DateTimeFormat('en-US',{timeZone:'America/New_York',weekday:'long',month:'long',day:'numeric'}).format(new Date());
 let done=false;const bye=()=>{if(done)return;done=true;lock.classList.add('bye');setTimeout(()=>lock.remove(),700)};setTimeout(bye,2200);lock.addEventListener('click',bye);addEventListener('keydown',bye,{once:true})}}
/* ---- demo pill ---- */
const dp=$('.demo');if(dp){if(sessionStorage.getItem('mm_demo'))dp.remove();else $('button',dp).addEventListener('click',()=>{sessionStorage.setItem('mm_demo','1');dp.remove()})}
/* ---- egg: type "wrench" ---- */
let buf='';addEventListener('keydown',e=>{if(e.target.closest&&e.target.closest('input,textarea'))return;buf=(buf+e.key.toLowerCase()).slice(-6);if(buf==='wrench'){const t=document.createElement('div');t.className='toast';t.textContent='\u{1F527} Wrench mode: on';document.body.appendChild(t);
 if(!RM)for(let i=0;i<26;i++){const w=document.createElement('div');w.className='wr';w.textContent='\u{1F527}';w.style.left=Math.random()*100+'vw';w.style.animationDelay=Math.random()*1.2+'s';document.body.appendChild(w);setTimeout(()=>w.remove(),4200)}
 setTimeout(()=>t.remove(),3200)}});
const y=$('[data-year]');if(y)y.textContent=new Date().getFullYear();
})();
