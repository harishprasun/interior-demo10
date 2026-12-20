/*! Visual effects: hero slider, scroll reveals, progress bars, counters, testimonial arrows,
 *  back-to-top, countdown, project filter, newsletter and site search. No libraries. */
(function(){
  "use strict";
  var d=document.documentElement, reduce=window.matchMedia("(prefers-reduced-motion:reduce)").matches;
  function $all(s,r){ return Array.prototype.slice.call((r||document).querySelectorAll(s)); }
  var editing=function(){ return d.classList.contains("editing"); };

  /* ---------- hero slider ---------- */
  var hero=document.querySelector("[data-slider]");
  if(hero){
    var slides=$all(".slide",hero), dots=$all(".h-dot"), bar=document.querySelector(".h-progress span"), i=0, timer=null, DUR=6500;
    var go=function(n,user){
      if(!slides.length) return; n=(n+slides.length)%slides.length; if(n===i&&!user) return;
      slides[i].classList.remove("is-active"); slides[i].setAttribute("aria-hidden","true");
      i=n; slides[i].classList.add("is-active"); slides[i].removeAttribute("aria-hidden");
      dots.forEach(function(b,k){ b.classList.toggle("on",k===i); b.setAttribute("aria-pressed",String(k===i)); });
      restart();
    };
    var restart=function(){
      clearTimeout(timer); if(bar){ bar.classList.remove("run"); void bar.offsetWidth; }
      if(reduce||editing()||slides.length<2) return;
      if(bar){ bar.style.setProperty("--dur",DUR+"ms"); bar.classList.add("run"); }
      timer=setTimeout(function(){ go(i+1); },DUR);
    };
    dots.forEach(function(b){ b.addEventListener("click",function(){ go(+b.getAttribute("data-go"),true); }); });
    var p=document.querySelector(".h-prev"), n=document.querySelector(".h-next");
    if(p) p.addEventListener("click",function(){ go(i-1,true); });
    if(n) n.addEventListener("click",function(){ go(i+1,true); });
    var sx=0; hero.addEventListener("touchstart",function(e){ sx=e.touches[0].clientX; },{passive:true});
    hero.addEventListener("touchend",function(e){ var dx=e.changedTouches[0].clientX-sx; if(Math.abs(dx)>50) go(i+(dx<0?1:-1),true); });
    var heroSec=hero.closest(".hero");
    heroSec.addEventListener("mouseenter",function(){ clearTimeout(timer); if(bar) bar.classList.remove("run"); });
    heroSec.addEventListener("mouseleave",restart);
    heroSec.addEventListener("focusin",function(){ clearTimeout(timer); });
    document.addEventListener("visibilitychange",function(){ if(document.hidden) clearTimeout(timer); else restart(); });
    restart();
  }

  /* ---------- scroll reveals (rAF + getBoundingClientRect) ---------- */
  var watch=$all(".reveal,.reveal-text,.bars,.count");
  function countUp(el){
    var to=parseInt(el.getAttribute("data-to")||el.textContent,10); if(isNaN(to)||reduce){ return; }
    var t0=null, dur=1600;
    function step(t){ if(!t0) t0=t; var k=Math.min(1,(t-t0)/dur); el.textContent=String(Math.round(to*(1-Math.pow(1-k,3)))); if(k<1) requestAnimationFrame(step); }
    el.textContent="0"; requestAnimationFrame(step);
  }
  function check(){
    var h=window.innerHeight;
    watch=watch.filter(function(el){
      var r=el.getBoundingClientRect();
      if(r.top<h*0.9 && r.bottom>0){ el.classList.add("in"); if(el.classList.contains("count")&&!el.hasAttribute("data-done")){ el.setAttribute("data-done",""); countUp(el); } return false; }
      return true;
    });
    // stagger children in grids
  }
  var ticking=false;
  function onScroll(){ if(!ticking){ ticking=true; requestAnimationFrame(function(){ ticking=false; check(); toTop(); }); } }
  // stagger delays for grid items
  $all(".svc-grid,.feat-grid,.steps,.proj-grid,.post-grid,.price-grid,.team-grid,.jobs,.svc-blocks").forEach(function(g){
    $all(":scope > .reveal",g).forEach(function(c,k){ c.style.transitionDelay=(k%4)*90+"ms"; });
  });
  if(reduce){ watch.forEach(function(el){ el.classList.add("in"); }); watch=[]; }
  window.addEventListener("scroll",onScroll,{passive:true}); window.addEventListener("resize",onScroll);
  document.addEventListener("tenant:applied",check);
  setTimeout(check,60); window.addEventListener("load",check);

  /* ---------- back to top ---------- */
  var tt=document.querySelector(".to-top");
  function toTop(){ if(tt) tt.classList.toggle("show",window.scrollY>window.innerHeight*0.9); document.body.classList.toggle("past-hero",window.scrollY>window.innerHeight*0.5); }
  if(tt) tt.addEventListener("click",function(e){ e.preventDefault(); window.scrollTo({top:0,behavior:reduce?"auto":"smooth"}); var s=document.querySelector(".skip"); });

  /* ---------- testimonial arrows ---------- */
  $all(".t-nav").forEach(function(nav){
    var track=nav.closest(".wrap").querySelector(".t-track"); if(!track) return;
    var step=function(dir){ var c=track.querySelector(".t-card"); var w=c? c.getBoundingClientRect().width+18 : 300; track.scrollBy({left:dir*w,behavior:reduce?"auto":"smooth"}); };
    nav.querySelector(".t-prev").addEventListener("click",function(){ step(-1); });
    nav.querySelector(".t-next").addEventListener("click",function(){ step(1); });
  });

  /* ---------- project filter (projects page) ---------- */
  $all("[data-filter-grid]").forEach(function(grid){
    var tabs=grid.parentElement.querySelector(".tabs"); if(!tabs) return;
    tabs.addEventListener("click",function(e){
      var b=e.target.closest("[data-filter]"); if(!b) return; var f=b.getAttribute("data-filter");
      $all("[data-filter]",tabs).forEach(function(x){ x.setAttribute("aria-pressed",String(x===b)); });
      grid.classList.toggle("filtered",f!=="all"); $all(".proj-card",grid).forEach(function(c){ c.hidden= f!=="all" && c.getAttribute("data-cat")!==f; c.classList.add("in"); });
    });
  });

  /* ---------- countdown (coming soon) ---------- */
  var cd=document.querySelector("[data-countdown]");
  if(cd){
    var end=new Date(cd.getAttribute("data-countdown")).getTime();
    var pad=function(v){ return (v<10?"0":"")+v; };
    var tick=function(){ var s=Math.max(0,Math.floor((end-Date.now())/1000));
      cd.querySelector('[data-cd="d"]').textContent=pad(Math.floor(s/86400)); cd.querySelector('[data-cd="h"]').textContent=pad(Math.floor(s%86400/3600));
      cd.querySelector('[data-cd="m"]').textContent=pad(Math.floor(s%3600/60)); cd.querySelector('[data-cd="s"]').textContent=pad(s%60); };
    tick(); setInterval(tick,1000);
  }

  /* ---------- newsletter ---------- */
  function biz(){ return (window.Tenant&&window.Tenant.data.business)||window.SITE_CONFIG.business; }
  $all("[data-news-form]").forEach(function(f){
    f.addEventListener("submit",function(e){
      e.preventDefault(); var msg=f.querySelector(".form-msg"), v=String(f.email.value||"").trim(); msg.classList.remove("err");
      if(!/^[^\s@<>"]{1,64}@[^\s@<>"]+\.[^\s@<>"]{2,}$/.test(v)){ msg.textContent="Please enter a valid email address."; msg.classList.add("show","err"); return; }
      var C=window.SITE_CONFIG;
      if(C.formEndpoint && /^https:\/\/formspree\.io\//.test(C.formEndpoint)){
        var fd=new FormData(); fd.append("email",v); fd.append("_subject","Newsletter sign-up");
        fetch(C.formEndpoint,{method:"POST",body:fd,headers:{Accept:"application/json"}}).then(function(){ msg.textContent="Thank you. You are on the list."; msg.classList.add("show"); f.reset(); }).catch(function(){ msg.textContent="Could not subscribe right now. Please try again."; msg.classList.add("show","err"); });
      } else {
        var b=biz(); if(!/^[^\s@<>"]+@[^\s@<>"]+\.[^\s@<>"]+$/.test(b.email||"")) return;
        location.href="mailto:"+b.email+"?subject="+encodeURIComponent("Please add me to your updates")+"&body="+encodeURIComponent("Email: "+v);
        msg.textContent="Your email app is opening. Press send to subscribe."; msg.classList.add("show");
      }
    });
  });

  /* ---------- site search ---------- */
  var sf=document.querySelector("[data-search]");
  if(sf){
    var root=(window.Tenant&&window.Tenant.root)||d.getAttribute("data-root")||"";
    var out=document.querySelector(".search-results"), cnt=document.querySelector(".search-count"), idx=null;
    var load=function(){
      if(idx) return Promise.resolve(idx);
      return Promise.all([fetch(root+"data/pages.json").then(function(r){return r.json();}),fetch(root+"data/services.json").then(function(r){return r.json();}).catch(function(){return [];})])
        .then(function(a){ var sv={}; a[1].forEach(function(s){ sv[s.url.replace(/\/$/,"")]=s.summary+" "+s.description+" "+(s.includes||[]).join(" "); });
          idx=a[0].filter(function(p){ return p.id!=="search"; }).map(function(p){ return {p:p,text:(p.title+" "+p.group+" "+(sv[p.path]||"")).toLowerCase()}; }); return idx; });
    };
    var hiddenMenu=function(id){ var li=document.querySelector('li[data-page="'+CSS.escape(id)+'"]'); return li && li.hidden; };
    var run=function(q){
      q=String(q||"").trim().toLowerCase().slice(0,60); out.textContent="";
      if(q.length<2){ cnt.textContent="Type at least 2 letters."; return; }
      load().then(function(list){
        var terms=q.split(/\s+/);
        var hits=list.filter(function(x){ return !hiddenMenu(x.p.id) && terms.every(function(t){ return x.text.indexOf(t)>-1; }); })
          .sort(function(a,b){ return (b.p.title.toLowerCase().indexOf(terms[0])>-1)-(a.p.title.toLowerCase().indexOf(terms[0])>-1); }).slice(0,40);
        cnt.textContent=hits.length? hits.length+" result"+(hits.length>1?"s":"")+" for “"+q+"”" : "No results for “"+q+"”. Try another word.";
        var slug=window.Tenant&&window.Tenant.slug, qs=(slug&&slug!==window.SITE_CONFIG.defaultTenant)?"?c="+encodeURIComponent(slug):"";
        hits.forEach(function(x){ var li=document.createElement("li"), a=document.createElement("a"), s=document.createElement("strong"), sm=document.createElement("small");
          a.href=root+(x.p.path? x.p.path+"/index.html" : "index.html")+qs; s.textContent=x.p.title; sm.textContent=x.p.group; a.appendChild(s); a.appendChild(sm); li.appendChild(a); out.appendChild(li); });
      }).catch(function(){ cnt.textContent="Search needs the website to be served online (it does not work when opened from a file)."; });
    };
    sf.addEventListener("submit",function(e){ e.preventDefault(); var q=sf.q.value; run(q); try{ history.replaceState(null,"","?"+new URLSearchParams(Object.assign(Object.fromEntries(new URLSearchParams(location.search)),{q:q})).toString()); }catch(err){} });
    var q0=new URLSearchParams(location.search).get("q"); if(q0){ sf.q.value=q0.slice(0,60); if(window.Tenant) run(q0); else document.addEventListener("tenant:applied",function(){ run(q0); },{once:true}); }
  }

  /* ---------- mark current top-level menu item ---------- */
  var cur=d.getAttribute("data-page")||"";
  $all(".primary-nav .drop a[aria-current], .primary-nav .mega li[data-page] a").forEach(function(a){
    var li=a.closest("li[data-page]"); if(a.hasAttribute("aria-current")||(li&&li.getAttribute("data-page")===cur)){ var top=a.closest(".has-drop,.has-mega"); if(top) top.classList.add("current"); }
  });
  var grp=cur.split("/")[0]; var gl=document.querySelector('.primary-nav > ul > li[data-page="'+CSS.escape(grp)+'"]'); if(gl) gl.classList.add("current");
})();
