/* SLAQS Originals: motion layer (sample). Skipped entirely when the visitor prefers reduced motion. */
(function(w,d){
  var rm=w.matchMedia&&w.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(rm)return;
  var root=d.documentElement;root.classList.add('fx-on');
  var $=function(s,c){return [].slice.call((c||d).querySelectorAll(s))};
  var fine=w.matchMedia('(hover:hover) and (pointer:fine)').matches;
  var V3=!!d.querySelector('.split');
  var ioOK='IntersectionObserver' in w;
  function view(els,cb,th){
    if(!ioOK){els.forEach(cb);return}
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){io.unobserve(e.target);cb(e.target)}})},{threshold:th||.15,rootMargin:'0px 0px -6% 0px'});
    els.forEach(function(el){io.observe(el)});
  }

  /* 1. scroll progress bar + header state + parallax, one rAF loop */
  var bar=d.createElement('div');bar.className='fx-prog';bar.setAttribute('aria-hidden','true');d.body.appendChild(bar);
  var hdr=d.querySelector('.hdr');
  var px=fine&&w.innerWidth>=900?$('.hero-card,.hero-img,.photo,.portrait,.chead-img'):[];
  var tick=false;
  function frame(){
    tick=false;
    var y=w.pageYOffset,h=d.documentElement.scrollHeight-w.innerHeight;
    bar.style.transform='scaleX('+(h>0?Math.min(1,y/h):0)+')';
    if(hdr)hdr.classList.toggle('scrolled',y>24);
    var vh=w.innerHeight;
    px.forEach(function(el){
      var r=el.getBoundingClientRect();if(r.bottom<-60||r.top>vh+60)return;
      var p=(r.top+r.height/2-vh/2)/vh;p=Math.max(-1,Math.min(1,p));
      el.style.translate='0 '+(-p*26).toFixed(1)+'px';
    });
  }
  function req(){if(!tick){tick=true;w.requestAnimationFrame(frame)}}
  w.addEventListener('scroll',req,{passive:true});w.addEventListener('resize',req);frame();

  /* 2. headline words rise (the dark editorial version already does this itself) */
  if(!V3){
    $('.hero h1,.chead h1').forEach(function(h){
      var n=0;
      [].slice.call(h.childNodes).forEach(function(nd){
        if(nd.nodeType!==3)return;
        var f=d.createDocumentFragment();
        nd.textContent.split(/(\s+)/).forEach(function(t){
          if(!t)return;
          if(/^\s+$/.test(t)){f.appendChild(d.createTextNode(' '));return}
          var o=d.createElement('span');o.className='hw';var i=d.createElement('i');i.style.setProperty('--i',n++);i.textContent=t;o.appendChild(i);f.appendChild(o);
        });
        h.replaceChild(f,nd);
      });
    });
  }

  /* 3. underline bars draw in when headings arrive */
  var hs=$('.sec-head h2,.hero h1,.chead h1,.eyebrow+h2').filter(function(h){return !V3});
  hs.forEach(function(h){h.classList.add('fxh')});
  view(hs,function(h){h.classList.add('hv')},.4);

  /* 4. staggered grids: children rise one after another, then the helper classes are removed so hover stays instant */
  var sel='.circles,.pgrid4,.pgrid3,.rcards,.jgrid,.fcards,.hcards,.chips,.ess-thumbs,.dcards,.hl,.topics,.ticks,.rev-list,.hero-stats,.fchips,.shared,.faq';
  var skip=V3?'.bento,.pgrid3':'';
  $(sel).forEach(function(g){
    if(skip&&g.matches(skip))return;
    var kids=[].slice.call(g.children);if(kids.length<2)return;
    kids.forEach(function(k,i){k.style.setProperty('--i',i)});
    g.classList.add('stg');
    view([g],function(el){
      el.classList.add('go');
      setTimeout(function(){el.classList.remove('stg','go');kids.forEach(function(k){k.style.removeProperty('--i')})},1500+kids.length*90);
    },.12);
  });

  /* 5. star ratings fill when seen */
  var st=$('.stars').filter(function(s){return s.querySelector('i')});
  st.forEach(function(s){s.classList.add('fxs')});
  view(st,function(s){setTimeout(function(){s.classList.remove('fxs')},120)},.5);

  /* 6. count up numbers */
  function count(el){
    var m=/^(\D*)(\d+(?:\.\d+)?)(\D*)$/.exec(el.textContent.trim());if(!m)return;
    var to=parseFloat(m[2]),dec=(m[2].split('.')[1]||'').length,t0=null,dur=1400;
    el.style.minWidth=el.getBoundingClientRect().width+'px';
    function step(t){
      if(!t0)t0=t;var p=Math.min(1,(t-t0)/dur),e=1-Math.pow(1-p,3);
      el.textContent=m[1]+(to*e).toFixed(dec)+m[3];
      if(p<1)w.requestAnimationFrame(step);else el.style.minWidth='';
    }
    el.textContent=m[1]+(0).toFixed(dec)+m[3];
    w.requestAnimationFrame(step);
  }
  view($('.hero-stats b,.hero-rate b,.rsum .big,.stat b'),count,.6);

  /* 7. soft 3D tilt on the hero picture (mouse only) */
  if(fine){
    $('.hero-card,.hero-img').forEach(function(c){
      var rf=null;
      c.addEventListener('mousemove',function(e){
        var r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;
        if(rf)w.cancelAnimationFrame(rf);
        rf=w.requestAnimationFrame(function(){c.style.transition='transform .15s ease-out';c.style.transform='perspective(1100px) rotateY('+(x*5).toFixed(2)+'deg) rotateX('+(-y*4).toFixed(2)+'deg)'});
      });
      c.addEventListener('mouseleave',function(){c.style.transition='transform .8s cubic-bezier(.2,.7,.2,1)';c.style.transform=''});
    });
  }

  /* 8. button ripple */
  d.addEventListener('pointerdown',function(e){
    var b=e.target.closest&&e.target.closest('.btn,.pill,[data-add],.btn-red,.btn-ink,.btn-line');
    if(!b||b.disabled)return;
    var cs=w.getComputedStyle(b);
    if(cs.position==='static')b.style.position='relative';
    b.style.overflow='hidden';
    var r=b.getBoundingClientRect(),s=Math.max(r.width,r.height)*2,o=d.createElement('span');
    o.className='fxr';o.style.cssText='width:'+s+'px;height:'+s+'px;left:'+(e.clientX-r.left-s/2)+'px;top:'+(e.clientY-r.top-s/2)+'px';
    b.appendChild(o);setTimeout(function(){if(o.parentNode)o.parentNode.removeChild(o)},750);
  },{passive:true});

  /* 9. add to cart: a red dot flies to the basket, which then pops */
  function n(){var e=d.querySelector('[data-cart-n]');return e?parseInt(e.textContent,10)||0:0}
  var pre=0;
  d.addEventListener('click',function(){pre=n()},true);
  d.addEventListener('click',function(e){
    var b=e.target.closest&&e.target.closest('[data-add]');if(!b)return;
    var before=pre,r=b.getBoundingClientRect();
    setTimeout(function(){
      if(n()<=before)return;
      var t=d.querySelector('[data-cart-open]');if(!t||!t.animate)return;
      var tr=t.getBoundingClientRect(),x0=r.left+r.width/2-8,y0=r.top+r.height/2-8,x1=tr.left+tr.width/2-8,y1=tr.top+tr.height/2-8;
      var dot=d.createElement('span');dot.className='fxfly';d.body.appendChild(dot);
      var a=dot.animate([
        {transform:'translate('+x0+'px,'+y0+'px) scale(1)',opacity:1},
        {transform:'translate('+((x0+x1)/2)+'px,'+(Math.min(y0,y1)-70)+'px) scale(.9)',opacity:1,offset:.5},
        {transform:'translate('+x1+'px,'+y1+'px) scale(.35)',opacity:.6}
      ],{duration:760,easing:'cubic-bezier(.45,.05,.55,.95)'});
      a.onfinish=function(){dot.remove();t.classList.remove('fxpop');void t.offsetWidth;t.classList.add('fxpop')};
    },60);
  });
})(window,document);
