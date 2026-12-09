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
  // newsletter forms (demo: wire to the email platform on build)
  [].forEach.call(d.querySelectorAll('[data-signup]'),function(f){
    f.addEventListener('submit',function(e){
      e.preventDefault();
      var em=f.querySelector('input[type=email]'),cs=f.querySelector('input[name=consent]'),m=f.querySelector('.msg');
      var ok=/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(em.value.trim());
      if(!ok){m.textContent='Please enter a valid email address.';em.focus();return}
      if(!cs.checked){m.textContent='Please tick the consent box to subscribe.';cs.focus();return}
      m.textContent='';f.classList.add('done');
    });
  });
  // ratings
  var RK='slaqs-ratings',mem={};
  function rl(){try{return JSON.parse(localStorage.getItem(RK))||{}}catch(e){return mem}}
  function rsv(o){mem=o;try{localStorage.setItem(RK,JSON.stringify(o))}catch(e){}}
  // placeholder sample ratings for the design preview (replace with real data at launch)
  var SEED={signature:[0,0,1,2,9,36],flare:[0,0,1,2,6,22],brush:[0,0,1,2,13,71],bag:[0,0,1,3,9,41],roll:[0,0,1,2,6,20]};
  var SAMPLES={signature:[{r:5,t:'Holds everything I need',b:'Brushes, a spare palette and my phone all fit without bulk. Comfortable through a 12 hour call.',n:'Sample reviewer',d:1764000000000},{r:5,t:'Moves with me',b:'The stretch is excellent and the knee panels stay put when I crouch.',n:'Sample reviewer',d:1763400000000},{r:4,t:'Great fit',b:'Love the belt. Would like a few more pocket options.',n:'Sample reviewer',d:1762800000000}]};
  function rstat(id){var a=rl()[id]||[],sd=SEED[id]||[0,0,0,0,0,0],c=sd.slice(),n=0,t=0,k;a.forEach(function(x){c[x.r]++});for(k=1;k<=5;k++){n+=c[k];t+=c[k]*k}return{n:n,avg:n?t/n:0,c:c,a:a.concat((SAMPLES[id]||[]).map(function(x){var y={};for(var z in x)y[z]=x[z];y.sample=true;return y}))}}
  function rate(id,v,ex){var o=rl(),a=(o[id]||[]).filter(function(x){return !x.own});var e={r:v,own:true,d:Date.now()};if(ex){e.n=ex.n;e.t=ex.t;e.b=ex.b}a.push(e);o[id]=a;rsv(o);renderRatings()}
  function unrate(id){var o=rl();o[id]=(o[id]||[]).filter(function(x){return !x.own});rsv(o);renderRatings()}
  function starsEl(avg){var w=d.createElement('span');w.className='stars';w.setAttribute('aria-hidden','true');var a=d.createElement('span');a.textContent='★★★★★';var i=d.createElement('i');i.textContent='★★★★★';i.style.width=(avg/5*100)+'%';w.appendChild(a);w.appendChild(i);return w}
  function rlabel(s){return s.n?s.avg.toFixed(1)+' · '+s.n+(s.n===1?' rating':' ratings'):'No ratings yet'}
  function renderRatings(){
    [].forEach.call(d.querySelectorAll('[data-rt]'),function(el){
      var id=el.getAttribute('data-rt'),s=rstat(id),it=el.hasAttribute('data-rt-int'),own=0;
      s.a.forEach(function(x){if(x.own)own=x.r});
      el.textContent='';
      var row=d.createElement('span');row.className='rt-row';
      if(it){
        var grp=d.createElement('span');grp.className='rt-pick';grp.setAttribute('role','group');grp.setAttribute('aria-label','Rate this product');
        for(var i=1;i<=5;i++){(function(i){var b=d.createElement('button');b.type='button';b.className='sb'+(i<=Math.round(own||s.avg)?' on':'');b.setAttribute('aria-label','Rate '+i+' out of 5');b.textContent='★';
          b.addEventListener('mouseenter',function(){grp.classList.add('hov');[].forEach.call(grp.children,function(c,k){c.classList.toggle('hv',k<i)})});
          b.addEventListener('focus',function(){grp.classList.add('hov');[].forEach.call(grp.children,function(c,k){c.classList.toggle('hv',k<i)})});
          b.addEventListener('click',function(){rate(id,i)});grp.appendChild(b)})(i)}
        var clr=function(){grp.classList.remove('hov');[].forEach.call(grp.children,function(c){c.classList.remove('hv')})};
        grp.addEventListener('mouseleave',clr);grp.addEventListener('focusout',clr);
        row.appendChild(grp)
      }else{row.appendChild(starsEl(s.avg))}
      var t=d.createElement('span');t.className='rt-txt';
      t.textContent=it?(own?('You rated '+own+' of 5 · '+rlabel(s)):(s.n?rlabel(s):'Be the first to rate')):rlabel(s);
      row.appendChild(t);el.appendChild(row)
    });
    renderReviews()
  }
  var rvs=d.getElementById('reviews'),filt=0,sort='new';
  function fdate(t){try{return new Date(t).toLocaleDateString('en-GB',{day:'numeric',month:'short',year:'numeric'})}catch(e){return''}}
  function renderReviews(){
    if(!rvs)return;
    var id=rvs.getAttribute('data-reviews'),s=rstat(id);
    rvs.querySelector('[data-avg]').textContent=s.n?s.avg.toFixed(1):'0.0';
    var bs=rvs.querySelector('[data-big-stars]');bs.textContent='';bs.appendChild(starsEl(s.avg));
    rvs.querySelector('[data-count]').textContent=s.n?(s.n+(s.n===1?' rating':' ratings')):'No ratings yet';
    [].forEach.call(rvs.querySelectorAll('[data-star]'),function(r){var k=+r.getAttribute('data-star');r.querySelector('.rb i').style.width=(s.n?s.c[k]/s.n*100:0)+'%';r.querySelector('em').textContent=s.c[k];r.classList.toggle('act',filt===k);r.setAttribute('aria-pressed',filt===k)});
    var items=s.a.filter(function(x){return(x.t||x.b)&&(!filt||x.r===filt)});
    items.sort(function(a,b){return sort==='hi'?b.r-a.r:sort==='lo'?a.r-b.r:b.d-a.d});
    var list=rvs.querySelector('[data-list]');list.textContent='';
    var em=rvs.querySelector('[data-empty]');em.hidden=items.length>0;
    em.textContent=filt?'No reviews with '+filt+' star'+(filt>1?'s':'')+' yet.':'No reviews yet. Be the first to share how the Signature Fit works for you.';
    rvs.querySelector('[data-shown]').textContent=items.length?('Showing '+items.length+(items.length===1?' review':' reviews')):'';
    items.forEach(function(x){
      var a=d.createElement('article');a.className='rev-item';
      var top=d.createElement('div');top.className='ri-top';top.appendChild(starsEl(x.r));
      var dt=d.createElement('time');dt.textContent=fdate(x.d);top.appendChild(dt);a.appendChild(top);
      if(x.t){var h=d.createElement('h4');h.textContent=x.t;a.appendChild(h)}
      if(x.b){var p=d.createElement('p');p.textContent=x.b;a.appendChild(p)}
      var f=d.createElement('div');f.className='ri-foot';var n=d.createElement('span');n.textContent=(x.n||'Artist')+(x.own?' (you)':'')+(x.sample?' \u00b7 sample review':'');f.appendChild(n);
      if(x.own){var rm=d.createElement('button');rm.type='button';rm.textContent='Remove my review';rm.addEventListener('click',function(){unrate(id)});f.appendChild(rm)}
      a.appendChild(f);list.appendChild(a)
    })
  }
  if(rvs){
    [].forEach.call(rvs.querySelectorAll('[data-star]'),function(r){r.addEventListener('click',function(){var k=+r.getAttribute('data-star');filt=filt===k?0:k;renderReviews()})});
    rvs.querySelector('[data-sort]').addEventListener('change',function(e){sort=e.target.value;renderReviews()});
    var rf=rvs.querySelector('.rev-form');
    rf.addEventListener('submit',function(e){
      e.preventDefault();
      var v=rf.querySelector('input[name=r]:checked'),n=rf.n.value.trim(),t=rf.t.value.trim(),b=rf.b.value.trim(),m=rf.querySelector('.msg'),ok=rf.querySelector('.rev-ok');
      ok.hidden=true;m.textContent='';
      if(!v){m.textContent='Please choose a star rating.';return}
      if(!b&&!t){m.textContent='Add a title or a few words about your experience.';return}
      rate(rvs.getAttribute('data-reviews'),+v.value,{n:n,t:t,b:b});
      rf.reset();ok.hidden=false
    })
  }
  renderRatings();
  // search
  var sb=d.querySelector('.srch-btn'),sp=d.getElementById('srch');
  if(sb&&sp){
    var si=sp.querySelector('input'),sr=sp.querySelector('.srch-res');
    var IDX=[['The Signature Fit','product.html','Close-fitting utility leggings'],['The Studio Flare','collection.html#flare','A flattering flared silhouette'],['Professional brush set','collection.html#essentials','Artist’s Essentials'],['Artist’s carry bag','collection.html#essentials','Artist’s Essentials'],['Roll-up brush organiser','collection.html#essentials','Artist’s Essentials'],['Ratings and reviews','product.html#reviews','What artists say'],['Our story','index.html#story','The woman behind the brand'],['Function meets fashion','index.html#innovation','Design details'],['Journal','index.html#journal','Behind the scenes'],['Newsletter','index.html#newsletter','First looks and new drops']];
    function showRes(q){q=q.trim().toLowerCase();sr.textContent='';var h=d.createElement('span');h.className='srch-h';h.textContent=q?'Results':'Popular';sr.appendChild(h);
      var m=IDX.filter(function(x){return!q||(x[0]+' '+x[2]).toLowerCase().indexOf(q)>-1});
      if(!m.length){var p=d.createElement('p');p.textContent='Nothing found. Try “fit”, “brush” or “story”.';sr.appendChild(p);return}
      m.slice(0,6).forEach(function(x){var a=d.createElement('a');a.href=x[1];var b=d.createElement('b');b.textContent=x[0];var s=d.createElement('small');s.textContent=x[2];a.appendChild(b);a.appendChild(s);sr.appendChild(a)})}
    function setS(o){sp.hidden=!o;sb.setAttribute('aria-expanded',o);if(o){showRes(si.value);si.focus()}}
    sb.addEventListener('click',function(){setS(sp.hidden)});
    si.addEventListener('input',function(){showRes(si.value)});
    d.addEventListener('keydown',function(e){if(e.key==='Escape'&&!sp.hidden){setS(false);sb.focus()}});
    d.addEventListener('click',function(e){if(!sp.hidden&&!e.target.closest('.srch')&&!e.target.closest('.srch-btn'))setS(false)});
  }
  // scroll progress
  var hdr=d.querySelector('.hdr');
  if(hdr){var pgb=d.createElement('div');pgb.className='prog';hdr.appendChild(pgb);var upd=function(){var h=d.documentElement.scrollHeight-innerHeight;pgb.style.transform='scaleX('+(h>0?Math.min(1,scrollY/h):0)+')'};addEventListener('scroll',upd,{passive:true});upd()}
  // back to top
  var tt=d.querySelector('.totop');if(tt)tt.addEventListener('click',function(){window.scrollTo({top:0,behavior:'smooth'})});
  // multi-image product cards: hover (or scroll-into-view on touch) auto-cycles the images
  var RM=matchMedia('(prefers-reduced-motion:reduce)').matches,HOV=matchMedia('(hover:hover)').matches;
  [].forEach.call(d.querySelectorAll('[data-pcard]'),function(c){
    var sl=[].slice.call(c.querySelectorAll('.sl')),th=[].slice.call(c.querySelectorAll('.th')),ct=c.querySelector('.pc-count b'),mn=c.querySelector('.pc-main'),i=0,tm=null,st=null,IV=HOV?1500:2600;
    var bar=d.createElement('span');bar.className='pc-bar';bar.appendChild(d.createElement('i'));mn.appendChild(bar);c.style.setProperty('--iv',IV+'ms');
    function mark(){c.classList.remove('run');void c.offsetWidth;if(tm)c.classList.add('run')}
    function go(n){i=(n+sl.length)%sl.length;sl.forEach(function(s,k){s.classList.toggle('on',k===i)});th.forEach(function(t,k){t.classList.toggle('on',k===i)});if(ct)ct.textContent=i+1;mark()}
    function stop(){clearInterval(tm);tm=null;clearTimeout(st);c.classList.remove('run')}
    function play(first){stop();if(RM||sl.length<2)return;st=setTimeout(function(){go(i+1);tm=setInterval(function(){go(i+1)},IV);mark()},first||IV)}
    th.forEach(function(t,k){t.addEventListener('click',function(){stop();go(k)});t.addEventListener('mouseenter',function(){stop();go(k)});t.addEventListener('mouseleave',function(){if(HOV)play(IV)})});
    c.querySelector('.prev').addEventListener('click',function(){stop();go(i-1)});
    c.querySelector('.next').addEventListener('click',function(){stop();go(i+1)});
    if(HOV){mn.addEventListener('mouseenter',function(){play(380)});c.addEventListener('mouseleave',function(){stop();go(0)})}
    else if('IntersectionObserver' in window){new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting&&e.intersectionRatio>.6)play(1200);else{stop();}})},{threshold:[0,.6]}).observe(mn)}
  });
  // headline word-by-word reveal
  function splitWords(el){var idx=0;(function walk(n){[].slice.call(n.childNodes).forEach(function(c){
    if(c.nodeType===3){var f=d.createDocumentFragment();c.textContent.split(/(\s+)/).forEach(function(p){if(!p)return;if(/^\s+$/.test(p)){f.appendChild(d.createTextNode(' '));return}
      var w=d.createElement('span');w.className='w';var s=d.createElement('span');s.className='wi';s.textContent=p;s.style.transitionDelay=(idx++*65)+'ms';w.appendChild(s);f.appendChild(w)});n.replaceChild(f,c)}
    else if(c.nodeType===1&&c.tagName!=='BR')walk(c)})})(el);el.classList.add('split')}
  var hds=[].slice.call(d.querySelectorAll('h1,.h-xl,.h-lg,.h-md'));
  if(!RM){hds.forEach(splitWords);
    if('IntersectionObserver' in window){var hio=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');hio.unobserve(e.target)}})},{threshold:.25});hds.forEach(function(h){hio.observe(h)})}else hds.forEach(function(h){h.classList.add('in')})}
  // parallax
  var px=[].slice.call(d.querySelectorAll('[data-px]'));
  function pxu(){px.forEach(function(el){var r=el.parentNode.getBoundingClientRect();if(r.bottom<-120||r.top>innerHeight+120)return;el.style.translate='0 '+(((r.top+r.height/2-innerHeight/2)/innerHeight)*-el.getAttribute('data-px')).toFixed(1)+'px'})}
  if(px.length&&!RM){addEventListener('scroll',pxu,{passive:true});addEventListener('resize',pxu);pxu()}
  // header condenses on scroll
  var hh=d.querySelector('.hdr');
  if(hh){var cond=function(){hh.classList.toggle('shrunk',scrollY>70)};addEventListener('scroll',cond,{passive:true});cond()}
  // cursor follower + magnetic buttons (pointer devices only)
  if(HOV&&!RM){
    var cu=d.createElement('div');cu.className='cur';cu.innerHTML='<span>View</span>';d.body.appendChild(cu);
    var cx=0,cy=0,tx=0,ty=0;
    d.addEventListener('mousemove',function(e){tx=e.clientX;ty=e.clientY;var t=e.target.closest&&e.target.closest('.pc-main,.tile');cu.classList.toggle('on',!!t&&!e.target.closest('.ar-btn'))});
    d.documentElement.addEventListener('mouseleave',function(){cu.classList.remove('on')});
    (function loop(){cx+=(tx-cx)*.2;cy+=(ty-cy)*.2;cu.style.transform='translate('+cx.toFixed(1)+'px,'+cy.toFixed(1)+'px) translate(-50%,-50%)';requestAnimationFrame(loop)})();
    [].forEach.call(d.querySelectorAll('.btn-red,.hdr-cta,.btn-line,.totop'),function(b){
      b.addEventListener('mousemove',function(e){var r=b.getBoundingClientRect();b.style.translate=((e.clientX-r.left-r.width/2)*.18).toFixed(1)+'px '+((e.clientY-r.top-r.height/2)*.28).toFixed(1)+'px'});
      b.addEventListener('mouseleave',function(){b.style.translate=''})})
  }
  // collection filter
  var chips=d.querySelectorAll('.chip');
  [].forEach.call(chips,function(c){c.addEventListener('click',function(){
    [].forEach.call(chips,function(x){x.setAttribute('aria-pressed',x===c)});
    var f=c.dataset.f;
    [].forEach.call(d.querySelectorAll('.pc[data-fit]'),function(p){p.style.display=(f==='all'||p.dataset.fit===f)?'':'none'});
    var g=d.querySelector('.pgrid'); if(g) g.style.gridTemplateColumns=(f==='all'||innerWidth<=640)?'':'minmax(0,1fr)';
  })});
  // sticky mobile cta on product page
  var st=d.getElementById('sticky'),jn=d.getElementById('buy');
  if(st&&jn&&'IntersectionObserver' in window){
    var so=new IntersectionObserver(function(es){var e=es[0];st.classList.toggle('show',!e.isIntersecting&&e.boundingClientRect.top<0)},{threshold:0});
    so.observe(jn);
  }
(function(d){
  // cart (sample design: kept in this browser only, no real checkout)
  var CK='slaqs-cart',cart=[];
  try{cart=JSON.parse(localStorage.getItem(CK))||[]}catch(e){cart=[]}
  if(!Array.isArray(cart))cart=[];
  function persist(){try{localStorage.setItem(CK,JSON.stringify(cart))}catch(e){}}
  function money(n){return '£'+n}
  function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  var ov=d.createElement('div');ov.className='cart-ov';
  var ca=d.createElement('aside');ca.className='cart';ca.id='cart';
  ca.setAttribute('role','dialog');ca.setAttribute('aria-modal','true');ca.setAttribute('aria-label','Your cart');ca.setAttribute('aria-hidden','true');
  ca.innerHTML='<div class="cart-h"><h2>Your cart</h2><button type="button" class="cart-x" aria-label="Close cart">&times;</button></div><div class="cart-body"></div><div class="cart-f"></div>';
  d.body.appendChild(ov);d.body.appendChild(ca);
  var cb=ca.querySelector('.cart-body'),cf=ca.querySelector('.cart-f'),lastF=null;
  function count(){return cart.reduce(function(a,i){return a+i.q},0)}
  function total(){return cart.reduce(function(a,i){return a+i.p*i.q},0)}
  function render(){
    var n=count();
    [].forEach.call(d.querySelectorAll('[data-cart-n]'),function(e){e.textContent=n;e.hidden=!n});
    ca.querySelector('h2').textContent='Your cart'+(n?' ('+n+')':'');
    if(!cart.length){cb.innerHTML='<div class="cart-empty"><p>Your cart is empty.</p><a class="btn btn-ink" href="collection.html">Shop the collection</a></div>';cf.innerHTML='';return}
    cb.innerHTML=cart.map(function(i,k){
      return '<div class="ci" data-k="'+k+'"><a class="ci-img" href="'+esc(i.href||'#')+'"><img src="'+esc(i.img)+'" alt=""></a><div class="ci-b"><b>'+esc(i.name)+'</b>'+(i.size?'<small>Size '+esc(i.size)+'</small>':'')+
      '<div class="ci-r"><span class="cq"><button type="button" data-d="-1" aria-label="Decrease quantity of '+esc(i.name)+'">&minus;</button><span>'+i.q+'</span><button type="button" data-d="1" aria-label="Increase quantity of '+esc(i.name)+'">+</button></span><span class="ci-p">'+money(i.p*i.q)+'</span></div></div>'+
      '<button type="button" class="ci-x" data-rm aria-label="Remove '+esc(i.name)+'">&times;</button></div>'}).join('');
    cf.innerHTML='<div class="cart-sub"><span>Subtotal</span><b>'+money(total())+'</b></div><p class="cart-note">Sample design. Prices are placeholders; delivery and tax would be added at checkout.</p><button type="button" class="btn btn-red btn-block" data-checkout>Checkout</button><div class="cart-msg" role="status"></div><button type="button" class="cart-cont">Continue shopping</button>';
  }
  function openCart(){
    var dr=d.getElementById('drawer');if(dr&&dr.classList.contains('open')){dr.classList.remove('open');dr.setAttribute('aria-hidden','true');var bb=d.querySelector('.burger');if(bb)bb.setAttribute('aria-expanded','false')}
    lastF=d.activeElement;ov.classList.add('open');ca.classList.add('open');ca.setAttribute('aria-hidden','false');d.body.style.overflow='hidden';
    setTimeout(function(){ca.querySelector('.cart-x').focus()},60)}
  function closeCart(){ov.classList.remove('open');ca.classList.remove('open');ca.setAttribute('aria-hidden','true');d.body.style.overflow='';if(lastF&&lastF.focus)lastF.focus()}
  function bump(){[].forEach.call(d.querySelectorAll('[data-cart-n]'),function(e){e.classList.remove('bump');void e.offsetWidth;e.classList.add('bump')})}
  function add(it){
    var f=cart.filter(function(x){return x.id===it.id&&x.size===it.size})[0];
    if(f)f.q=Math.min(9,f.q+it.q);else cart.push(it);
    persist();render();bump();openCart()}
  // size chips + quantity stepper (product page)
  var szs=[].slice.call(d.querySelectorAll('.szrow .sz:not(.sw)')),szErr=d.querySelector('.sz-err');
  szs.forEach(function(s){s.addEventListener('click',function(){
    var on=s.getAttribute('aria-pressed')!=='true';szs.forEach(function(x){x.setAttribute('aria-pressed',x===s&&on)});if(on&&szErr)szErr.hidden=true})});
  var qv=d.querySelector('[data-qv]');
  [].forEach.call(d.querySelectorAll('[data-q]'),function(q){q.addEventListener('click',function(){qv.textContent=Math.max(1,Math.min(9,(+qv.textContent)+(+q.getAttribute('data-q'))))})});
  d.addEventListener('click',function(e){
    var a=e.target.closest('[data-add]');
    if(a){
      e.preventDefault();var it={id:a.dataset.id,name:a.dataset.name,p:+a.dataset.price,img:a.dataset.img,href:a.dataset.href||'',q:1,size:''};
      if(a.hasAttribute('data-pdp')){
        var sel=d.querySelector('.szrow .sz[aria-pressed="true"]:not(.sw)');
        if(!sel){if(szErr)szErr.hidden=false;var o=d.getElementById('size');if(o)o.scrollIntoView({behavior:'smooth',block:'center'});return}
        it.size=sel.textContent;if(qv)it.q=+qv.textContent}
      add(it);return}
    if(e.target.closest('[data-cart-open]')){e.preventDefault();openCart();return}
    if(e.target.closest('.cart-x,.cart-cont')||e.target===ov){closeCart();return}
    var row=e.target.closest('.ci');
    if(row&&ca.contains(row)){
      var k=+row.dataset.k;
      if(e.target.closest('[data-rm]')){cart.splice(k,1)}
      else if(e.target.closest('[data-d]')){var dl=+e.target.closest('[data-d]').dataset.d;cart[k].q=Math.max(0,Math.min(9,cart[k].q+dl));if(!cart[k].q)cart.splice(k,1)}
      else return;
      persist();render()}
    if(e.target.closest('[data-checkout]')){var m=ca.querySelector('.cart-msg');if(m)m.textContent='Checkout is not part of this sample design.'}
  });
  d.addEventListener('keydown',function(e){if(e.key==='Escape'&&ca.classList.contains('open'))closeCart()});
  render();

})(document);
})();
