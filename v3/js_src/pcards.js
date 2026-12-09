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
