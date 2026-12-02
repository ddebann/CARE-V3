/* CARE site behaviour: header, nav, forms, and the cinematic layer (GSAP + ScrollTrigger).
   Without GSAP or with reduced motion, every element stays visible and static. */
(function(){
  var d=document, root=d.documentElement;
  var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var coarse=window.matchMedia('(pointer: coarse)').matches;

  /* Header: solid after the hero */
  var hdr=d.querySelector('.hdr');
  function onScroll(){ if(hdr) hdr.classList.toggle('solid', window.scrollY>40 && !hdr.classList.contains('open')); }
  window.addEventListener('scroll',onScroll,{passive:true}); onScroll();

  /* Mobile menu */
  var mb=d.querySelector('.menu-btn');
  if(mb){ mb.addEventListener('click',function(){
    var open=hdr.classList.toggle('open'); mb.setAttribute('aria-expanded',open); mb.textContent=open?'Close':'Menu';
    d.body.style.overflow=open?'hidden':''; if(open) hdr.classList.remove('solid'); else onScroll();
  });}

  /* Dropdowns */
  d.querySelectorAll('.dd>button').forEach(function(b){
    var dd=b.parentNode;
    b.addEventListener('click',function(e){ e.stopPropagation(); var o=!dd.classList.contains('open');
      d.querySelectorAll('.dd.open').forEach(function(x){x.classList.remove('open');x.firstElementChild.setAttribute('aria-expanded','false');});
      dd.classList.toggle('open',o); b.setAttribute('aria-expanded',o); });
    if(!coarse){ dd.addEventListener('mouseenter',function(){ if(window.innerWidth>920){dd.classList.add('open');b.setAttribute('aria-expanded','true');}});
      dd.addEventListener('mouseleave',function(){ if(window.innerWidth>920){dd.classList.remove('open');b.setAttribute('aria-expanded','false');}}); }
  });
  d.addEventListener('click',function(){ d.querySelectorAll('.dd.open').forEach(function(x){ if(window.innerWidth>920){x.classList.remove('open');x.firstElementChild.setAttribute('aria-expanded','false');}}); });
  d.addEventListener('keydown',function(e){ if(e.key==='Escape'){ d.querySelectorAll('.dd.open').forEach(function(x){x.classList.remove('open');x.firstElementChild.setAttribute('aria-expanded','false');}); }});

  /* Forms: open the visitor's email app with the details filled in, until a form endpoint is set */
  d.querySelectorAll('form[data-mail]').forEach(function(f){
    f.addEventListener('submit',function(e){
      var ep=f.getAttribute('data-endpoint'); if(ep) return;
      e.preventDefault(); if(!f.reportValidity()) return;
      var lines=[]; new FormData(f).forEach(function(v,k){ if(v) lines.push(k+': '+v); });
      var subj=f.getAttribute('data-subject')||'Website enquiry';
      window.location.href='mailto:info@waste-equipment.com?subject='+encodeURIComponent(subj)+'&body='+encodeURIComponent(lines.join('\n'));
      var s=f.querySelector('.status'); if(s) s.textContent='Your email app has opened with your request. Press send there to reach CARE.';
    });
  });

  /* Services journey: swap the sticky photo as each row reaches the middle of the screen */
  var rows=d.querySelectorAll('.jrow'), figs=d.querySelectorAll('.journey-media figure');
  if(rows.length && 'IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){ es.forEach(function(en){ if(en.isIntersecting){
      var i=+en.target.getAttribute('data-i');
      rows.forEach(function(r){r.classList.toggle('on',r===en.target);});
      figs.forEach(function(f,j){f.classList.toggle('on',j===i);});
    }});},{rootMargin:'-45% 0px -45% 0px'});
    rows.forEach(function(r){io.observe(r);});
  }

  /* Hero film: pause when off screen; keep poster for reduced motion */
  var vid=d.querySelector('.hero video');
  if(vid){
    if(reduce){ vid.removeAttribute('autoplay'); vid.pause(); }
    else if('IntersectionObserver' in window){ new IntersectionObserver(function(es){ es.forEach(function(en){ if(en.isIntersecting){var p=vid.play(); if(p&&p.catch)p.catch(function(){});} else vid.pause(); }); }).observe(vid); }
  }

  /* ---------- Cinematic layer ---------- */
  if(reduce || !window.gsap || !window.ScrollTrigger){ var reel0=d.querySelector('.reel'); if(reel0) reel0.classList.add('native'); return; }
  gsap.registerPlugin(ScrollTrigger);
  root.classList.add('js-anim');

  /* Split headings into masked words */
  function split(el){
    if(el.dataset.split) return; el.dataset.split=1;
    var walk=function(node){
      Array.prototype.slice.call(node.childNodes).forEach(function(n){
        if(n.nodeType===3){
          var frag=d.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach(function(t){
            if(!t) return;
            if(/^\s+$/.test(t)){ frag.appendChild(d.createTextNode(' ')); return; }
            var w=d.createElement('span'); w.className='w'; var wi=d.createElement('span'); wi.className='wi'; wi.textContent=t; w.appendChild(wi); frag.appendChild(w);
          });
          node.replaceChild(frag,n);
        } else if(n.nodeType===1 && n.tagName!=='BR'){ walk(n); }
      });
    };
    walk(el);
    el.setAttribute('aria-label',el.textContent.replace(/\s+/g,' ').trim());
    el.querySelectorAll('.w').forEach(function(w){w.setAttribute('aria-hidden','true');});
  }

  /* 1. Masked word reveal on headings */
  d.querySelectorAll('.rl').forEach(function(el){
    split(el);
    var inHero=!!el.closest('.hero,.phero');
    gsap.from(el.querySelectorAll('.wi'),{yPercent:110,rotate:3,duration:1.05,ease:'expo.out',stagger:.055,delay:inHero?.25:0,
      scrollTrigger:inHero?null:{trigger:el,start:'top 86%',once:true}});
  });

  /* 2. Word-by-word lighting on statements (scrubbed) */
  d.querySelectorAll('.lw').forEach(function(el){
    split(el);
    gsap.fromTo(el.querySelectorAll('.wi'),{opacity:.16},{opacity:1,stagger:.08,ease:'none',
      scrollTrigger:{trigger:el,start:'top 80%',end:'bottom 45%',scrub:true}});
  });

  /* 3. Body copy and small items: offset rise */
  d.querySelectorAll('[data-rise]').forEach(function(el){
    var kids=el.hasAttribute('data-stagger')?el.children:[el];
    gsap.from(kids,{y:34,opacity:0,duration:.9,ease:'power3.out',stagger:.09,
      scrollTrigger:{trigger:el,start:'top 88%',once:true}});
  });
  /* hero items enter after the headline */
  gsap.from('.hero .lede,.hero .acts,.phero .lede,.phero .acts,.crumb',{y:24,opacity:0,duration:1,ease:'power3.out',stagger:.12,delay:.7});
  gsap.from('.hero .plate-wrap,.phero .plate',{y:80,opacity:0,rotate:4,duration:1.4,ease:'expo.out',delay:.55});

  /* 4. Clip-path birth reveal on photos */
  d.querySelectorAll('.clip-in').forEach(function(el){
    gsap.to(el,{clipPath:'inset(0 0 0% 0)',duration:1.3,ease:'expo.inOut',scrollTrigger:{trigger:el,start:'top 85%',once:true}});
    var img=el.querySelector('img'); if(img) gsap.from(img,{scale:1.18,duration:1.8,ease:'expo.out',scrollTrigger:{trigger:el,start:'top 85%',once:true}});
  });

  /* 5. Depth parallax inside every scene */
  var factor={0:-.10,1:-.22,2:-.36,3:-.12,5:.18};
  if(!coarse){
    d.querySelectorAll('.scene').forEach(function(sc){
      sc.querySelectorAll(':scope > .layer[data-depth]').forEach(function(l){
        var dep=+l.getAttribute('data-depth'); if(dep===4) return;
        gsap.fromTo(l,{yPercent:-(factor[dep]||0)*40},{yPercent:(factor[dep]||0)*40,ease:'none',
          scrollTrigger:{trigger:sc,start:'top bottom',end:'bottom top',scrub:true}});
      });
    });
  }

  /* 6. Hero: film settles, content lifts away on scroll, plate drifts the other way */
  var hero=d.querySelector('.hero,.phero');
  if(hero){
    var media=hero.querySelector('.film video,.film img,.photo img');
    if(media) gsap.fromTo(media,{scale:1.14},{scale:1.02,duration:2.4,ease:'power2.out'});
    var tl=gsap.timeline({scrollTrigger:{trigger:hero,start:'top top',end:'bottom top',scrub:true}});
    tl.to(hero.querySelector('.hero-copy,.phero-copy'),{yPercent:-18,opacity:.2,ease:'none'},0)
      .to(hero.querySelector('.plate-wrap,.phero .plate'),{yPercent:-40,xPercent:6,rotate:3,ease:'none'},0)
      .to(hero.querySelector('.film,.photo'),{yPercent:14,ease:'none'},0);
  }

  /* 7. Pinned horizontal job reel (desktop); native swipe on touch */
  var reel=d.querySelector('.reel');
  if(reel){
    var track=reel.querySelector('.reel-track');
    if(coarse || window.innerWidth<900){ reel.classList.add('native'); }
    else {
      var dist=function(){ return Math.max(0,track.scrollWidth-window.innerWidth); };
      gsap.to(track,{x:function(){return -dist();},ease:'none',
        scrollTrigger:{trigger:reel,start:'top top',end:function(){return '+='+dist();},pin:true,scrub:.6,anticipatePin:1,invalidateOnRefresh:true,
          onUpdate:function(s){ var bar=reel.querySelector('.reel-progress i'); if(bar) bar.style.transform='scaleX('+s.progress+')'; }}});
      track.querySelectorAll('.card-job').forEach(function(c,i){ gsap.from(c,{y:i%2?60:-30,ease:'none',scrollTrigger:{trigger:reel,start:'top top',end:function(){return '+='+dist();},scrub:true}}); });
    }
  }

  /* 8. Equipment tiles: staggered converge */
  var eq=d.querySelectorAll('.eq');
  if(eq.length) gsap.from(eq,{y:90,opacity:0,duration:1.1,ease:'expo.out',stagger:.12,scrollTrigger:{trigger:eq[0],start:'top 85%',once:true}});

  /* 9. Footer wordmark slides in from the side */
  var big=d.querySelector('.ftr-big');
  if(big) gsap.fromTo(big,{xPercent:12},{xPercent:-6,ease:'none',scrollTrigger:{trigger:big,start:'top bottom',end:'bottom top',scrub:true}});

  /* will-change cleanup after load sequence */
  setTimeout(function(){ d.querySelectorAll('.wi').forEach(function(w){w.style.willChange='auto';}); },4000);
  window.addEventListener('load',function(){ ScrollTrigger.refresh(); });
})();
