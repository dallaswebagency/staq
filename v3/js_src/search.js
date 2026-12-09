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
