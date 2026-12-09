  // product page: gallery, sizes, quantity, waitlist, sticky bar
  var gi=d.getElementById('gimg'),gts=[].slice.call(d.querySelectorAll('.gt'));
  gts.forEach(function(t,k){t.addEventListener('click',function(){
    var im=t.querySelector('img');gi.classList.add('swap');
    setTimeout(function(){gi.src=im.src;gi.alt=t.getAttribute('aria-label').replace(/^Show image \d+: /,'');gi.classList.toggle('cover',k===3);gi.classList.remove('swap')},180);
    gts.forEach(function(x){x.classList.toggle('on',x===t)})})});
  [].forEach.call(d.querySelectorAll('.szrow .sz:not(.sw)'),function(s){s.addEventListener('click',function(){
    [].forEach.call(d.querySelectorAll('.szrow .sz:not(.sw)'),function(x){x.setAttribute('aria-pressed',x===s&&x.getAttribute('aria-pressed')!=='true')})})});
  var qv=d.querySelector('[data-qv]');
  [].forEach.call(d.querySelectorAll('[data-q]'),function(q){q.addEventListener('click',function(){var n=Math.max(1,Math.min(9,(+qv.textContent)+(+q.getAttribute('data-q'))));qv.textContent=n})});
  var wlb=d.querySelector('[data-wl]'),wlf=d.querySelector('.wl-form');
  function openWl(){if(!wlf)return;wlf.hidden=false;wlb.setAttribute('aria-expanded','true');var i=wlf.querySelector('input[type=email]');if(i)setTimeout(function(){i.focus({preventScroll:true})},50)}
  if(wlb&&wlf){wlb.addEventListener('click',function(){if(wlf.hidden)openWl();else wlf.hidden=true})}
  var st=d.getElementById('sticky'),bx=d.querySelector('.buy');
  if(st&&bx&&'IntersectionObserver' in window){new IntersectionObserver(function(es){var e=es[0];st.classList.toggle('show',!e.isIntersecting&&e.boundingClientRect.top<0)},{threshold:0}).observe(bx)}
  [].forEach.call(d.querySelectorAll('[data-jump]'),function(a){a.addEventListener('click',function(e){e.preventDefault();bx.scrollIntoView({behavior:'smooth',block:'center'});openWl()})});
  // collection: filter + sort
  var grid=d.querySelector('[data-grid]');
  if(grid){
    var cards=[].slice.call(grid.querySelectorAll('.pcard')),cnt=d.querySelector('[data-count]'),flt='all',srt='feat';
    function layout(){
      var list=cards.slice();
      list.sort(function(a,b){
        if(srt==='rate')return rstat(b.dataset.id).avg-rstat(a.dataset.id).avg;
        if(srt==='rev')return rstat(b.dataset.id).n-rstat(a.dataset.id).n;
        if(srt==='lo')return (+a.dataset.price)-(+b.dataset.price);
        return (+a.dataset.i)-(+b.dataset.i)});
      var n=0;list.forEach(function(c){var show=flt==='all'||c.dataset.cat===flt;c.hidden=!show;if(show)n++;grid.appendChild(c)});
      if(cnt)cnt.textContent=n+(n===1?' product':' products')}
    [].forEach.call(d.querySelectorAll('.fchip'),function(c){c.addEventListener('click',function(){flt=c.dataset.f;[].forEach.call(d.querySelectorAll('.fchip'),function(x){x.setAttribute('aria-pressed',x===c)});layout()})});
    var ss=d.querySelector('[data-sort-products]');if(ss)ss.addEventListener('change',function(){srt=ss.value;layout()});
  }
