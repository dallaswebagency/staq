  // mobile menu
  var b=d.querySelector('.burger'),dr=d.getElementById('drawer');
  function setMenu(o){b.setAttribute('aria-expanded',o);b.setAttribute('aria-label',o?'Close menu':'Open menu');dr.classList.toggle('open',o);dr.setAttribute('aria-hidden',!o);d.body.style.overflow=o?'hidden':''}
  if(b){b.addEventListener('click',function(){setMenu(b.getAttribute('aria-expanded')!=='true')});
    dr.addEventListener('click',function(e){if(e.target.closest('a'))setMenu(false)});
    d.addEventListener('keydown',function(e){if(e.key==='Escape')setMenu(false)});
    window.addEventListener('resize',function(){if(innerWidth>1000)setMenu(false)})}
  // reveal on scroll
  var rv=[].slice.call(d.querySelectorAll('.rv'));
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('on');io.unobserve(e.target)}})},{threshold:.1,rootMargin:'0px 0px -5% 0px'});
    rv.forEach(function(el){io.observe(el)});
  }else rv.forEach(function(el){el.classList.add('on')});
  // waitlist forms (demo only: wire to the email platform on build)
  [].forEach.call(d.querySelectorAll('[data-waitlist]'),function(f){
    f.addEventListener('submit',function(e){
      e.preventDefault();
      var em=f.querySelector('input[type=email]'),cs=f.querySelector('input[name=consent]'),m=f.querySelector('.msg');
      if(!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(em.value.trim())){m.textContent='Please enter a valid email address.';em.focus();return}
      if(!cs.checked){m.textContent='Please tick the consent box to join the waitlist.';cs.focus();return}
      m.textContent='';
      var sz=d.querySelector('.szrow .sz:not(.sw)[aria-pressed=true]'),om=f.querySelector('[data-okmsg]');
      if(om&&sz)om.textContent='We’ll be in touch about the Signature Fit in size '+sz.textContent+'.';
      f.classList.add('done');
    });
  });
  // back to top
  var tt=d.querySelector('.totop');if(tt)tt.addEventListener('click',function(){window.scrollTo({top:0,behavior:'smooth'})});
