  // product page: gallery, sticky bar
  var gi=d.getElementById('gimg'),gts=[].slice.call(d.querySelectorAll('.gt'));
  gts.forEach(function(t,k){t.addEventListener('click',function(){
    var im=t.querySelector('img');gi.classList.add('swap');
    setTimeout(function(){gi.src=im.src;gi.alt=t.getAttribute('aria-label').replace(/^Show image \d+: /,'');gi.classList.toggle('cover',k===3);gi.classList.remove('swap')},180);
    gts.forEach(function(x){x.classList.toggle('on',x===t)})})});
  var st=d.getElementById('sticky'),bx=d.querySelector('.buy');
  if(st&&bx&&'IntersectionObserver' in window){new IntersectionObserver(function(es){var e=es[0];st.classList.toggle('show',!e.isIntersecting&&e.boundingClientRect.top<0)},{threshold:0}).observe(bx)}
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
