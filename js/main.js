(function(){
  var d=document;
  // mobile menu
  var b=d.querySelector('.burger'),dr=d.getElementById('drawer');
  function setMenu(o){b.setAttribute('aria-expanded',o);b.setAttribute('aria-label',o?'Close menu':'Open menu');dr.classList.toggle('open',o);dr.setAttribute('aria-hidden',!o);d.body.style.overflow=o?'hidden':''}
  if(b){b.addEventListener('click',function(){setMenu(b.getAttribute('aria-expanded')!=='true')});
    dr.addEventListener('click',function(e){if(e.target.closest('a'))setMenu(false)});
    d.addEventListener('keydown',function(e){if(e.key==='Escape')setMenu(false)});
    window.addEventListener('resize',function(){if(innerWidth>1100)setMenu(false)})}
  // reveal on scroll
  var rv=[].slice.call(d.querySelectorAll('.rv'));
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('on');io.unobserve(e.target)}})},{threshold:.12,rootMargin:'0px 0px -6% 0px'});
    rv.forEach(function(el){io.observe(el)});
  }else rv.forEach(function(el){el.classList.add('on')});
  // waitlist forms (demo: wire to WooCommerce / email platform on build)
  [].forEach.call(d.querySelectorAll('[data-waitlist]'),function(f){
    f.addEventListener('submit',function(e){
      e.preventDefault();
      var em=f.querySelector('input[type=email]'),cs=f.querySelector('input[name=consent]'),m=f.querySelector('.msg');
      var ok=/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(em.value.trim());
      if(!ok){m.textContent='Please enter a valid email address.';em.focus();return}
      if(!cs.checked){m.textContent='Please tick the consent box to join the waitlist.';cs.focus();return}
      m.textContent='';f.classList.add('done');
    });
  });
  // collection filter
  var chips=d.querySelectorAll('.chip');
  [].forEach.call(chips,function(c){c.addEventListener('click',function(){
    [].forEach.call(chips,function(x){x.setAttribute('aria-pressed',x===c)});
    var f=c.dataset.f;
    [].forEach.call(d.querySelectorAll('.pc[data-fit]'),function(p){p.style.display=(f==='all'||p.dataset.fit===f)?'':'none'});
    var g=d.querySelector('.pgrid'); if(g) g.style.gridTemplateColumns=(f==='all'||innerWidth<=640)?'':'minmax(0,1fr)';
  })});
  // sticky mobile cta on product page
  var st=d.getElementById('sticky'),jn=d.getElementById('join');
  if(st&&jn&&'IntersectionObserver' in window){
    var so=new IntersectionObserver(function(es){var e=es[0];st.classList.toggle('show',!e.isIntersecting&&e.boundingClientRect.top<0)},{threshold:0});
    so.observe(jn);
  }
})();
