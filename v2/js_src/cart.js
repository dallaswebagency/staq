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
