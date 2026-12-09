  // ratings
  var RK='slaqs-ratings',mem={};
  function rl(){try{return JSON.parse(localStorage.getItem(RK))||{}}catch(e){return mem}}
  function rsv(o){mem=o;try{localStorage.setItem(RK,JSON.stringify(o))}catch(e){}}
  // placeholder sample ratings for the design preview (replace with real data at launch)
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
      t.textContent=it?(own?('You rated '+own+' of 5 · '+rlabel(s)):(s.n?rlabel(s):'Be the first to rate')):(el.hasAttribute('data-compact')?(s.n?s.avg.toFixed(1)+' ('+s.n+')':'No ratings yet'):rlabel(s));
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
