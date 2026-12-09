#!/usr/bin/env python3
"""Builds the three SLAQS Originals pages: index.html, collection.html, product.html"""
import os
ROOT = os.path.dirname(os.path.abspath(__file__))

ARROW = '<span class="ar" aria-hidden="true">&rarr;</span>'

def head(title, desc, page):
    return f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="claude:search" content="Ecommerce website concept for SLAQS Originals, a professional clothing and accessories brand for makeup artists. Browse the home, collection and product pages, and try the sample cart. Dark and cream editorial design with red accents, serif headings and utility-legging product photography.">
<meta name="theme-color" content="#0e0c0d">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="img/hero-trio.jpg">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="fonts/bodoni-moda-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/manrope-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/style.css">
</head>
<body data-page="{page}">
<a class="skip" href="#main">Skip to content</a>
'''


PRICE={'signature':'\u00a379','flare':'\u00a385','brush':'\u00a349','bag':'\u00a369','roll':'\u00a334'}

def ico(n):
    p={
     "search":'<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
     "cart":'<path d="M3 4h2.2l2.2 11h10.2l2-8H6.3"/><circle cx="9.5" cy="19.5" r="1.3"/><circle cx="17" cy="19.5" r="1.3"/>',
     "heart":'<path d="M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.5A4 4 0 0 1 19 10c0 5.5-7 10-7 10z"/>',
     "ig":'<rect x="4" y="4" width="16" height="16" rx="5"/><circle cx="12" cy="12" r="3.6"/><circle cx="17" cy="7" r=".6"/>',
     "yt":'<rect x="3" y="6" width="18" height="12" rx="4"/><path d="M10.5 9.5l4 2.5-4 2.5z"/>',
     "fb":'<path d="M14 8h2V5h-2a3 3 0 0 0-3 3v2H9v3h2v6h3v-6h2l.5-3H14V8z"/>',
     "tt":'<path d="M14 4v10.2a3 3 0 1 1-3-3M14 4c0 2.2 1.7 4 4 4"/>',
     "up":'<path d="M12 19V5M5 12l7-7 7 7"/>',
     "mail":'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
     "belt":'<rect x="3" y="9" width="18" height="6" rx="1"/><path d="M9 9v6M15 9v6"/>',
     "brush":'<path d="M18 3l3 3-9 9-3-3zM9 12c-3 0-4 2-4 4s-1 3-2 4c3 0 6 0 7-3 .5-1.5 0-2.500-1-3.500"/>',
     "layers":'<path d="M12 3l9 5-9 5-9-5zM3 13l9 5 9-5"/>',
     "stretch":'<path d="M4 8h16M4 16h16M7 5L4 8l3 3M17 13l3 3-3 3"/>',
    }[n]
    return f'<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'

SOCIAL = ''.join(f'<a href="#" aria-label="{l}">{ico(k)}</a>' for k,l in [("ig","Instagram"),("tt","TikTok"),("yt","YouTube"),("fb","Facebook")])

def header(active):
    def a(href, label, key):
        cur = ' aria-current="page"' if active == key else ''
        return f'<a href="{href}"{cur}>{label}</a>'
    mega = f"""<div class="has-mega">
      <a href="collection.html"{' aria-current="page"' if active=='collection' else ''} aria-haspopup="true">Collection</a>
      <div class="mega" role="region" aria-label="Collection menu"><div class="wrap mega-in">
        <div class="mg-list"><h4>Shop</h4>
          <a href="collection.html">The full collection</a>
          <a href="product.html">The Signature Fit</a>
          <a href="collection.html#flare">The Studio Flare</a>
          <a href="collection.html#essentials">Artist&rsquo;s Essentials</a>
          <a href="product.html#reviews">Ratings &amp; reviews</a>
        </div>
        <a class="mg-card" href="product.html"><span class="mi"><img src="img/signature-front-2.jpg" alt="" loading="lazy"></span><b>The Signature Fit</b><small>Close-fitting utility leggings</small><span class="rt-tile" data-rt="signature"></span></a>
        <a class="mg-card" href="collection.html#flare"><span class="mi"><img src="img/flare-runway.jpg" alt="" loading="lazy"></span><b>The Studio Flare</b><small>A flattering flared silhouette</small><span class="rt-tile" data-rt="flare"></span></a>
        <div class="mg-ess"><h4>The Artist&rsquo;s Essentials</h4>
          <a href="collection.html#essentials"><img src="img/brush-set.jpg" alt="" loading="lazy"><span>Professional brush set</span></a>
          <a href="collection.html#essentials"><img src="img/carry-bag.jpg" alt="" loading="lazy"><span>Artist&rsquo;s carry bag</span></a>
          <a href="collection.html#essentials"><img src="img/brush-roll.jpg" alt="" loading="lazy"><span>Roll-up brush organiser</span></a>
        </div>
      </div></div>
    </div>"""
    nav = mega + ''.join([
        a('collection.html#essentials', "Artist&rsquo;s Essentials", 'ess'),
        a('index.html#story', 'Our Story', 'story'),
        a('index.html#innovation', 'Innovation', 'inno'),
        a('index.html#journal', 'Journal', 'journal'),
    ])
    mob = ''.join([
        '<a class="m" href="collection.html">Collection</a>',
        '<a class="m" href="product.html">The Signature Fit</a>',
        '<a class="m" href="collection.html#flare">The Studio Flare</a>',
        '<a class="m" href="collection.html#essentials">Artist&rsquo;s Essentials</a>',
        '<a class="m" href="index.html#story">Our Story</a>',
        '<a class="m" href="index.html#journal">Journal</a>',
        f'<button type="button" class="btn btn-red" data-cart-open>View cart {ARROW}</button>',
        f'<div class="dr-soc">{SOCIAL}</div>',
    ])
    return f"""<div class="bar"><div class="wrap bar-in">
  <span class="bar-l"><i class="live"></i>New in: The Signature Fit and The Studio Flare <a href="collection.html">Shop now</a></span>
  <span class="bar-c">Created by an artist. Designed for artists.</span>
  <span class="bar-r"><a href="index.html#journal">Journal</a><a href="#">FAQ</a><a href="#">Contact</a><span class="soc">{SOCIAL}</span></span>
</div></div>
<header class="hdr">
  <div class="hdr-main">
    <div class="wrap">
      <a class="logo" href="index.html" aria-label="SLAQS Originals home"><img src="img/logo.png" alt="SLAQS Originals" width="106" height="46"></a>
      <nav class="nav" aria-label="Main">{nav}</nav>
      <div class="hdr-act">
        <button class="ib srch-btn" type="button" aria-label="Search" aria-expanded="false" aria-controls="srch">{ico('search')}</button>
        <button class="ib cart-btn" type="button" aria-label="Open cart" data-cart-open>{ico('cart')}<span class="cart-n" data-cart-n hidden>0</span></button>
        <button class="burger" aria-label="Open menu" aria-expanded="false" aria-controls="drawer"><span></span><span></span><span></span></button>
      </div>
    </div>
  </div>
  <div class="hdr-sub"><div class="wrap">
    <span class="sub-l"><b>Shop</b><a href="product.html">Signature Fit</a><a href="collection.html#flare">Studio Flare</a><a href="collection.html#essentials">Brush set</a><a href="collection.html#essentials">Carry bag</a><a href="collection.html#essentials">Brush organiser</a></span>
    <span class="sub-r"><a href="product.html#reviews">&#9733; Ratings &amp; reviews</a><a href="index.html#innovation">Function meets fashion</a></span>
  </div></div>
  <div class="srch" id="srch" hidden><div class="wrap">
    <label class="srch-f">{ico('search')}<input type="search" placeholder="Search the collection" aria-label="Search the collection" autocomplete="off"></label>
    <div class="srch-res" aria-live="polite"></div>
  </div></div>
</header>
<div class="drawer" id="drawer" aria-hidden="true">{mob}</div>
"""

FOOTER = f"""<footer class="ftr">
  <div class="ftr-feat"><div class="wrap">
    <div>{ico('stretch')}<b>Heavyweight stretch</b><span>Brushed interior for all-day comfort</span></div>
    <div>{ico('layers')}<b>Neoprene-backed panels</b><span>Knee and pocket panels that hold their shape</span></div>
    <div>{ico('brush')}<b>Dedicated brush storage</b><span>Built in, so the tools stay close</span></div>
    <div>{ico('belt')}<b>Removable utility belt</b><span>Modular, and yours to configure</span></div>
  </div></div>
  <div class="wrap">
    <div class="ftr-join">
      <div><span class="eyebrow on-dark">Newsletter</span><h3>Something original is coming.</h3><p>First looks, new drops and details as they are approved.</p></div>
      <form class="form" data-signup novalidate>
        <div class="field"><input type="email" id="ft-email" name="email" placeholder="Email address" autocomplete="email" aria-label="Email address" required><button class="btn btn-red" type="submit">Subscribe {ARROW}</button></div>
        <label class="consent"><input type="checkbox" name="consent" required><span>I agree to receive news from SLAQS Originals and can unsubscribe at any time. <a href="#">Privacy policy</a></span></label>
        <div class="msg" role="alert" aria-live="polite"></div>
        <div class="ok" role="status"><b>You&rsquo;re subscribed.</b><span>We&rsquo;ll send first looks and new drops.</span></div>
      </form>
    </div>
    <div class="ftr-top">
      <div class="ft-brand">
        <img src="img/logo.png" alt="SLAQS Originals" width="125" height="54">
        <p>Created by an artist. Designed for artists. Professional clothing and accessories inspired by life behind the scenes.</p>
        <div class="soc">{SOCIAL}</div>
        <a class="ft-mail" href="#">{ico('mail')}Contact the team</a>
      </div>
      <div><h4>Shop</h4><ul>
        <li><a href="collection.html">The Collection</a></li>
        <li><a href="product.html">The Signature Fit</a></li>
        <li><a href="collection.html#flare">The Studio Flare</a></li>
        <li><a href="collection.html#essentials">Brush set</a></li>
        <li><a href="collection.html#essentials">Carry bag</a></li>
        <li><a href="collection.html#essentials">Roll-up organiser</a></li></ul></div>
      <div><h4>Discover</h4><ul>
        <li><a href="index.html#story">Our Story</a></li>
        <li><a href="index.html#innovation">Innovation</a></li>
        <li><a href="index.html#essentials">Artist&rsquo;s Essentials</a></li>
        <li><a href="index.html#journal">Journal</a></li>
        <li><a href="product.html#reviews">Ratings &amp; reviews</a></li></ul></div>
      <div><h4>Help</h4><ul>
        <li><a href="#">FAQ</a></li>
        <li><a href="#">Contact</a></li>
        <li><a href="#">Size guide</a></li>
        <li><a href="#">Delivery &amp; returns</a></li>
        <li><a href="#">Care</a></li></ul></div>
      <a class="ft-prod" href="product.html"><span class="mi"><img src="img/signature-front-2.jpg" alt="" loading="lazy"></span><small>Featured</small><b>The Signature Fit</b><span class="rt-tile" data-rt="signature"></span></a>
    </div>
    <div class="ftr-bot">
      <span>&copy; 2026 SLAQS Originals. All rights reserved.</span>
      <span class="ft-legal"><a href="#">Privacy</a><a href="#">Terms</a><a href="#">Cookies</a><a href="#">Accessibility</a></span>
      <span>Concept imagery shown for illustration only</span>
      <button class="totop" type="button" aria-label="Back to top">{ico('up')}</button>
    </div>
  </div>
</footer>
<script src="js/main.js"></script>
<script src="js/fx.js" defer></script>
</body>
</html>
"""

def signup_form(idp, dark_note=True, compact=False):
    return f'''<form class="form" data-signup novalidate>
  <div class="field">
    <input type="email" id="{idp}-email" name="email" placeholder="Email address" autocomplete="email" aria-label="Email address" required>
    <button class="btn btn-red" type="submit">Subscribe {ARROW}</button>
  </div>
  <label class="consent"><input type="checkbox" name="consent" required><span>I agree to receive news and first looks from SLAQS Originals, and understand I can unsubscribe at any time. <a href="#">Privacy policy</a></span></label>
  <div class="msg" role="alert" aria-live="polite"></div>
  <div class="ok" role="status"><b>You&rsquo;re subscribed.</b><span>We&rsquo;ll send first looks and new drops.</span></div>
</form>'''


def tile(cls, href, imgs, alt, title, sub="", tag="", price=False, pos="", rid=""):
    if isinstance(imgs, str): imgs=[imgs]
    style = f' style="object-position:{pos}"' if pos else ""
    im = "".join(f'<img src="{i}" alt="{alt if k==0 else ""}"{style} loading="lazy">' for k,i in enumerate(imgs))
    tg = ""
    pr = f'<span class="pr">{PRICE[rid]}</span>' if (price and rid) else ""
    sb = f'<p>{sub}</p>' if sub else ""
    rt = f'<span class="rt-tile" data-rt="{rid}"></span>' if rid else ""
    return f'''<a class="tile {cls}" href="{href}"><span class="imgs">{im}</span>{tg}<span class="cap"><h3>{title}</h3>{sb}{rt}{pr}</span></a>'''


PROD={'signature':('The Signature Fit',79),'flare':('The Studio Flare',85),'brush':('Professional brush set',49),'bag':('Artist\u2019s carry bag',69),'roll':('Roll-up brush organiser',34)}

def pcard(href, title, sub, imgs, alts, ratio="4/5", price=True, pos="50% 20%", rid=""):
    n=len(imgs)
    slides="".join(f'<img class="sl{" on" if i==0 else ""}" src="{s}" alt="{alts[i]}" style="object-position:{pos}" {"" if i==0 else "loading=\"lazy\""}>' for i,s in enumerate(imgs))
    thumbs="".join(f'<button type="button" class="th{" on" if i==0 else ""}" aria-label="Show image {i+1} of {n}: {alts[i]}"><img src="{s}" alt="" loading="lazy"></button>' for i,s in enumerate(imgs))
    pr=f'<span class="pp">{PRICE[rid]}</span>' if (price and rid) else ""
    if rid in ("signature","flare"):
        act=f'<a class="btn btn-outline pc-add" href="{href}">Choose size</a>'
    elif rid:
        nm,pc=PROD[rid]
        act=f'<button type="button" class="btn btn-red pc-add" data-add data-id="{rid}" data-name="{nm}" data-price="{pc}" data-img="{imgs[0]}" data-href="{href}">Add to cart</button>'
    else:
        act=""
    return f'''<article class="pcard" data-pcard>
  <div class="pc-main" style="aspect-ratio:{ratio}">
    <a class="pc-link" href="{href}" aria-label="{title}"></a>
    {slides}
    <button type="button" class="ar-btn prev" aria-label="Previous image">&lsaquo;</button>
    <button type="button" class="ar-btn next" aria-label="Next image">&rsaquo;</button>
    <span class="pc-count"><b>1</b> / {n}</span>
  </div>
  <div class="pc-thumbs">{thumbs}</div>
  <div class="pc-info"><div><h3><a href="{href}">{title}</a></h3><p>{sub}</p><div class="pc-rt" data-rt="{rid}" data-rt-int></div></div>{pr}</div>
  {act}
</article>'''

# ------------------------------------------------------------------ HOME
def home():
    t = "SLAQS Originals | The art of being ready"
    d = "Professional clothing and accessories inspired by life behind the scenes. Fashion meets function, without compromise. Add it to your cart."
    h = head(t, d, "home") + header("home")
    h += f'''<main id="main">

<section class="hero">
  <div class="grid">
    <div class="hero-copy">
      <span class="eyebrow on-dark">Created by an artist. Designed for artists.</span>
      <h1 class="h-xl">Creativity never <em>stands still.</em></h1>
      <span class="rule"></span>
      <p class="lead">Professional clothing and accessories inspired by life behind the scenes. Fashion meets function, without compromise.</p>
      <div class="ctas">
        <a class="btn btn-red" href="collection.html">Discover the collection {ARROW}</a>
        <a class="tlink" href="product.html" style="color:#fff">View The Signature Fit {ARROW}</a>
      </div>
    </div>
    <div class="hero-img">
      <img data-px="70" src="img/hero-trio.jpg" alt="Three makeup artists in black SLAQS utility leggings and fitted tops" width="1077" height="952" fetchpriority="high">
      <div class="hero-tag">The art of being ready</div>
    </div>
  </div>
</section>

<section class="sec light" id="collection">
  <div class="wrap">
    <div class="sec-head rv">
      <div>
        <span class="eyebrow">The collection</span>
        <h2 class="h-lg">Two silhouettes. <em>One purpose.</em></h2>
        <span class="rule"></span>
      </div>
      <div style="max-width:42ch">
        <p class="lead" style="margin:0 0 22px">Two fits, one idea: clothing that keeps up with the work. Pick the silhouette that moves the way you do.</p>
        <a class="btn btn-ink" href="collection.html">View the collection {ARROW}</a>
      </div>
    </div>
    <div class="pgrid2 rv">
      {pcard("product.html","The Signature Fit","Close-fitting utility leggings.",["img/signature-front-2.jpg","img/signature-back.jpg","img/signature-front.jpg","img/details.jpg"],["The Signature Fit, front view","The Signature Fit, back view","The Signature Fit, studio view","Details: belt loops, woven label and neoprene panel"],rid="signature")}
      {pcard("collection.html","The Studio Flare","A flattering flared silhouette.",["img/flare-runway.jpg","img/studio-flare.jpg","img/studio-walk.jpg"],["The Studio Flare, front view","The Studio Flare worn on set","The Studio Flare in motion on set"],rid="flare")}
    </div>
  </div>
</section>

<section class="sec dark" id="innovation">
  <div class="wrap">
    <div class="inno">
      <div class="inno-img rv"><img src="img/details.jpg" alt="Close-up details: utility belt loops, woven SLAQS size label, neoprene-backed pocket panel" width="1077" height="952" loading="lazy"></div>
      <div class="rv d1">
        <span class="eyebrow on-dark">Beauty in the details</span>
        <h2 class="h-lg">Function meets <em>fashion.</em></h2>
        <span class="rule"></span>
        <ul class="specs">
          <li>Heavyweight stretch fabric with brushed interior</li>
          <li>Neoprene-backed knee and pocket panels</li>
          <li>Dedicated brush storage</li>
          <li>Modular belt</li>
        </ul>
        <a class="btn btn-line" href="product.html">Explore the design {ARROW}</a>
      </div>
    </div>
  </div>
</section>

<section class="sec sand light" id="story">
  <div class="wrap">
    <div class="story">
      <figure class="portrait rv"><img data-px="46" src="img/kate.jpg" alt="Kate Griffiths, founder of SLAQS Originals" width="1100" height="1100" loading="lazy"><figcaption><span>Founder</span><b>Kate Griffiths</b></figcaption></figure>
      <div class="rv d1">
        <span class="eyebrow">The woman behind the brand</span>
        <h2 class="h-lg">A lifetime of creativity. <em>A new chapter.</em></h2>
        <span class="rule"></span>
        <div style="height:30px"></div>
        <p>Kate is an award-winning makeup and special effects artist whose career spans film, television, theatre and creative education.</p>
        <p style="margin-top:16px">SLAQS grew from her own practical clothing prototype and the demands of working behind the scenes.</p>
        <div style="height:34px"></div>
        <a class="tlink" href="#story">Discover Kate&rsquo;s story {ARROW}</a>
      </div>
    </div>
  </div>
</section>

<section class="sec wine" id="essentials">
  <div class="wrap">
    <div class="ess-top">
      <div class="rv">
        <span class="eyebrow on-dark">The Artist&rsquo;s Essentials</span>
        <h2 class="h-lg">Beyond the <em>uniform.</em></h2>
        <span class="rule"></span>
        <p class="lead" style="margin:26px 0 30px;color:#d8c9cc">A future collection of professional beauty accessories, designed around the tools of the trade.</p>
        <a class="btn btn-red" href="collection.html#essentials">Shop the essentials {ARROW}</a>
      </div>
      <div class="rv d1"><img src="img/essentials.jpg" alt="SLAQS professional brush set, towel, brush cleanser and makeup wipes" width="1077" height="952" loading="lazy"></div>
    </div>

    <div class="pgrid3 rv" id="essentials-products">
      {pcard("collection.html#essentials","Professional brush set","Rose gold brushes in a zipped velvet case.",["img/brush-set.jpg","img/essentials.jpg"],["Professional brush set in a zipped case","Brush set with towel, cleanser and wipes"],"1/1",True,"40% 50%",rid="brush")}
      {pcard("collection.html#essentials","Artist&rsquo;s carry bag","Brush storage and room for the kit.",["img/carry-bag.jpg","img/finishing.jpg"],["Artist's carry bag, open with brush storage","Makeup bag with towel, cleanser and wipes"],"1/1",True,"50% 50%",rid="bag")}
      {pcard("collection.html#essentials","Roll-up brush organiser","A roll-up case for the tools of the trade.",["img/brush-roll.jpg","img/essentials.jpg"],["Roll-up brush organiser","Brush set with towel, cleanser and wipes"],"1/1",True,"45% 50%",rid="roll")}
    </div>

    <div class="finish rv">
      <div class="tx">
        <span class="eyebrow">Everyday artistry</span>
        <h2 class="h-md">The finishing <em>touches.</em></h2>
        <p>Makeup bags, artist towels, wipes and brush cleansing essentials. Future concepts, subject to sampling and commercial approval.</p>
        <a class="tlink" href="collection.html#essentials">Shop the essentials {ARROW}</a>
      </div>
      <img src="img/finishing.jpg" alt="Makeup bag, towel, brush cleanser and wipes" width="1077" height="952" loading="lazy">
    </div>
  </div>
</section>

<section class="sec light" id="journal">
  <div class="wrap">
    <div class="jour">
      <div class="rv">
        <span class="eyebrow">The SLAQS Journal</span>
        <h2 class="h-lg">Behind the <em>scenes.</em></h2>
        <span class="rule"></span>
        <p class="lead" style="margin:26px 0 0">From prototype to production. Life on set. The tools of the trade. Meet the artists shaping the collection.</p>
        <ul class="topics" aria-label="Journal topics"><li>Prototype to production</li><li>Life on set</li><li>Tools of the trade</li><li>Meet the artists</li></ul>
        <a class="btn btn-ink" href="#journal">Read the journal {ARROW}</a>
      </div>
      <div class="jour-imgs rv d1">
        <img class="a" src="img/studio-walk.jpg" alt="Artists walking through a photo studio in SLAQS leggings" width="915" height="615" loading="lazy">
        <img class="b" src="img/studio-pose.jpg" alt="Artists posing on set while being photographed" width="1077" height="952" loading="lazy">
      </div>
    </div>
  </div>
</section>

<section class="wl dark" id="newsletter">
  <div class="wl-copy rv">
    <span class="eyebrow on-dark">Be the first to know</span>
    <h2 class="h-lg">Something original <em>is coming.</em></h2>
    <span class="rule"></span>
    <p class="lead" style="margin-top:26px">Join our community for first looks, new drops and the story behind the collection.</p>
    {signup_form("wl")}
  </div>
  <div class="wl-img"><img src="img/signup.jpg" alt="Three artists in SLAQS black fitted tops and utility belts" width="1077" height="952" loading="lazy"></div>
</section>

</main>
''' + FOOTER
    return h

# ------------------------------------------------------------------ COLLECTION
def collection():
    t = "The Collection | SLAQS Originals"
    d = "Two silhouettes, one purpose. The Signature Fit and The Studio Flare: professional utility leggings designed for artists. Add it to your cart."
    h = head(t, d, "collection") + header("collection")
    h += f'''<main id="main">

<section class="chead light">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><i>/</i><span>Collection</span></nav>
    <div class="chead-in">
      <div>
        <span class="eyebrow">The collection</span>
        <h1 class="h-xl">Two silhouettes. <em>One purpose.</em></h1>
        <span class="rule"></span>
      </div>
      <p class="lead">Professional clothing inspired by life behind the scenes. Close-fitting or flared, both fits are designed for movement, with considered storage built in.</p>
    </div>
  </div>
</section>

<section class="light" style="padding:0 0 clamp(70px,9vw,130px)">
  <div class="wrap">
    <div class="toolbar">
      <span class="pill">2 styles &middot; 3 essentials</span>
    </div>
    <div class="bento rv" id="flare">
      <a class="tile s7 r2 split" href="product.html"><span class="imgs"><img src="img/signature-front-2.jpg" alt="The Signature Fit, front view" width="465" height="877"><img src="img/signature-back.jpg" alt="The Signature Fit, back view" width="465" height="877" loading="lazy"></span><span class="cap"><h3>The Signature Fit</h3><p>Close-fitting utility leggings.</p><span class="rt-tile" data-rt="signature"></span><span class="pr">£79</span></span></a>
      {tile("s5 r2","product.html#flare","img/flare-runway.jpg","The Studio Flare, front view","The Studio Flare","A flattering flared silhouette.","",True,"50% 20%","flare")}
      {tile("s4","product.html","img/details.jpg","Utility belt loops, size label and pocket panel","The details","Belt loops, woven label, neoprene panels","","")}
      {tile("s4","index.html#journal","img/studio-flare.jpg","The Studio Flare worn on set","On set","Both fits in motion","","","60% 50%")}
      {tile("s4","index.html#essentials","img/essentials.jpg","SLAQS brush set, towel, cleanser and wipes","Artist&rsquo;s Essentials","Future range","Coming soon","")}
    </div>
  </div>
</section>

<section class="sec dark">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow on-dark">Beauty in the details</span><h2 class="h-lg">Function meets <em>fashion.</em></h2></div>
      <a class="tlink" href="product.html">Explore the design {ARROW}</a>
    </div>
    <div class="shared rv">
      <div><i>01</i><b>Heavyweight stretch</b><span>Brushed interior for comfort through long days on set.</span></div>
      <div><i>02</i><b>Neoprene-backed panels</b><span>Knee and pocket panels built to take the wear.</span></div>
      <div><i>03</i><b>Brush storage</b><span>Dedicated storage for the tools you reach for most.</span></div>
      <div><i>04</i><b>Modular belt</b><span>A removable utility belt that adapts to the job.</span></div>
    </div>
  </div>
</section>

<section class="sec wine" id="essentials">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow on-dark">The Artist&rsquo;s Essentials</span><h2 class="h-lg">The Artist&rsquo;s <em>Essentials.</em></h2></div>
      <p class="lead" style="margin:0;color:#d8c9cc">Professional beauty accessories, designed around the tools of the trade.</p>
    </div>
    <div class="pgrid3 rv">
      {pcard("index.html#essentials","Professional brush set","Rose gold brushes in a zipped velvet case.",["img/brush-set.jpg","img/essentials.jpg"],["Professional brush set in a zipped case","Brush set with towel, cleanser and wipes"],"1/1",True,"40% 50%",rid="brush")}
      {pcard("index.html#essentials","Artist&rsquo;s carry bag","Brush storage and room for the kit.",["img/carry-bag.jpg","img/finishing.jpg"],["Artist's carry bag, open","Makeup bag with towel, cleanser and wipes"],"1/1",True,"50% 50%",rid="bag")}
      {pcard("index.html#essentials","Roll-up brush organiser","A roll-up case for the tools of the trade.",["img/brush-roll.jpg","img/essentials.jpg"],["Roll-up brush organiser","Brush set with towel, cleanser and wipes"],"1/1",True,"45% 50%",rid="roll")}
    </div>
  </div>
</section>

<section class="banner">
  <img src="img/studio-trio.jpg" alt="" aria-hidden="true">
  <div class="wrap"><div class="box rv">
    <span class="eyebrow on-dark">Be the first to know</span>
    <h2 class="h-lg">Something original <em>is coming.</em></h2>
    <span class="rule"></span>
    <p class="lead" style="margin-top:26px;color:#d9d2cb">Join our community for first looks, new drops and the story behind the collection.</p>
    {signup_form("cw")}
  </div></div>
</section>

</main>
''' + FOOTER
    return h

# ------------------------------------------------------------------ PRODUCT
def product():
    t = "The Signature Fit | SLAQS Originals"
    d = "Close-fitting utility leggings in black, designed for movement with considered storage and a removable utility belt. Add it to your cart."
    h = head(t, d, "product") + header("collection")
    h += f'''<main id="main">

<div class="light" style="padding-top:28px"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><i>/</i><a href="collection.html">Collection</a><i>/</i><span>The Signature Fit</span></nav>
</div></div>

<section class="light">
  <div class="wrap">
    <div class="pdp">
      <div class="gal">
        <figure class="fb"><img src="img/signature-front-2.jpg" alt="The Signature Fit, front view" width="465" height="877" fetchpriority="high"><figcaption>Front</figcaption></figure>
        <figure class="fb"><img src="img/signature-back.jpg" alt="The Signature Fit, back view" width="465" height="877"><figcaption>Back</figcaption></figure>
      </div>

      <div class="info">
        <span class="pill">New in</span>
        <h1>The Signature Fit</h1>
        <div class="pdp-rt"><span data-rt="signature"></span><a href="#reviews">Read reviews</a><span class="sep">|</span><a href="#write">Write a review</a></div>
        <div class="meta-line"><span class="swatch"><i></i>Black</span><span class="dot"></span><span class="price">£79</span><span class="ph">Placeholder price</span></div>
        <p class="desc">Designed for movement, with considered storage and a removable utility belt. Close-fitting utility leggings made for life behind the scenes.</p>
        <ul class="hl">
          <li>Heavyweight stretch fabric with brushed interior</li>
          <li>Neoprene-backed knee and pocket panels</li>
          <li>Dedicated brush storage</li>
          <li>Removable, modular utility belt</li>
        </ul>

        <div class="wcard" id="buy">
          <h2>Choose your size</h2>
          <p>Sample design: sizes and prices are placeholders, and delivery and returns are to be confirmed.</p>
          <div class="opt" id="size"><div class="szrow" role="group" aria-label="Choose a size"><button type="button" class="sz" aria-pressed="false">XS</button><button type="button" class="sz" aria-pressed="false">S</button><button type="button" class="sz" aria-pressed="false">M</button><button type="button" class="sz" aria-pressed="false">L</button><button type="button" class="sz" aria-pressed="false">XL</button><button type="button" class="sz" aria-pressed="false">2XL</button></div></div>
          <p class="sz-err" role="alert" hidden>Please choose a size first.</p>
          <div class="buy">
            <div class="qty" aria-label="Quantity"><button type="button" aria-label="Decrease quantity" data-q="-1">&minus;</button><span data-qv>1</span><button type="button" aria-label="Increase quantity" data-q="1">+</button></div>
            <button type="button" class="btn btn-red" data-add data-pdp data-id="signature" data-name="The Signature Fit" data-price="79" data-img="img/signature-front-2.jpg" data-href="product.html">Add to cart {ARROW}</button>
          </div>
        </div>

        <div class="acc">
          <details open>
            <summary>Fit &amp; materials</summary>
            <div class="in"><p>Close-fitting utility leggings with a heavyweight stretch fabric and brushed interior. Neoprene-backed knee and pocket panels, dedicated brush storage and a modular belt.</p></div>
          </details>
          <details>
            <summary>Size guide</summary>
            <div class="in"><span class="tbc">To be confirmed</span><p>The full size guide will be published once sizes are approved for launch.</p></div>
          </details>
          <details>
            <summary>Care</summary>
            <div class="in"><span class="tbc">To be confirmed</span><p>Care instructions will be added with the final product labelling.</p></div>
          </details>
          <details>
            <summary>Delivery &amp; returns</summary>
            <div class="in"><span class="tbc">To be confirmed</span><p>Delivery and returns details will be confirmed before checkout opens.</p></div>
          </details>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="pdetail dark">
  <div class="tx rv">
    <span class="eyebrow on-dark">Beauty in the details</span>
    <h2 class="h-lg">Function meets <em>fashion.</em></h2>
    <span class="rule"></span>
    <ul class="specs">
      <li>Heavyweight stretch fabric with brushed interior</li>
      <li>Neoprene-backed knee and pocket panels</li>
      <li>Dedicated brush storage</li>
      <li>Modular belt</li>
    </ul>
  </div>
  <img src="img/details.jpg" alt="Close-up details of the Signature Fit" width="1077" height="952" loading="lazy">
</section>


<section class="sec light revsec" id="reviews" data-reviews="signature">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">Ratings &amp; reviews</span><h2 class="h-lg">What artists <em>say.</em></h2></div>
    </div>
    <div class="rev-grid rv">
      <div class="rev-left">
        <div class="rev-sum">
          <div class="rev-big"><b data-avg>0.0</b><div><span data-big-stars></span><small data-count>No ratings yet</small></div></div>
          <ul class="rev-bars" aria-label="Filter reviews by rating">
            <li><button type="button" data-star="5"><span>5 <i class="s">&#9733;</i></span><span class="rb"><i></i></span><em>0</em></button></li>
            <li><button type="button" data-star="4"><span>4 <i class="s">&#9733;</i></span><span class="rb"><i></i></span><em>0</em></button></li>
            <li><button type="button" data-star="3"><span>3 <i class="s">&#9733;</i></span><span class="rb"><i></i></span><em>0</em></button></li>
            <li><button type="button" data-star="2"><span>2 <i class="s">&#9733;</i></span><span class="rb"><i></i></span><em>0</em></button></li>
            <li><button type="button" data-star="1"><span>1 <i class="s">&#9733;</i></span><span class="rb"><i></i></span><em>0</em></button></li>
          </ul>
          <p class="rev-note">Sample ratings and reviews are placeholders for this design preview. Your own rating is saved in your browser only.</p>
        </div>
        <form class="rev-form" id="write" novalidate>
          <h3>Write a review</h3>
          <fieldset class="sp"><legend>Your rating</legend>
            <input type="radio" name="r" id="rr5" value="5"><label for="rr5" title="5 out of 5"><span class="vh">5 out of 5</span>&#9733;</label>
            <input type="radio" name="r" id="rr4" value="4"><label for="rr4" title="4 out of 5"><span class="vh">4 out of 5</span>&#9733;</label>
            <input type="radio" name="r" id="rr3" value="3"><label for="rr3" title="3 out of 5"><span class="vh">3 out of 5</span>&#9733;</label>
            <input type="radio" name="r" id="rr2" value="2"><label for="rr2" title="2 out of 5"><span class="vh">2 out of 5</span>&#9733;</label>
            <input type="radio" name="r" id="rr1" value="1"><label for="rr1" title="1 out of 5"><span class="vh">1 out of 5</span>&#9733;</label>
          </fieldset>
          <div class="row2"><div class="field"><input type="text" name="n" placeholder="Your name" aria-label="Your name" maxlength="40"></div><div class="field"><input type="text" name="t" placeholder="Review title" aria-label="Review title" maxlength="80"></div></div>
          <div class="field"><textarea name="b" rows="4" placeholder="How do they fit, move and store your kit?" aria-label="Your review" maxlength="800"></textarea></div>
          <button class="btn btn-ink" type="submit">Submit review</button>
          <div class="msg" role="alert" aria-live="polite"></div>
          <div class="rev-ok" role="status" hidden>Thank you. Your review has been added below.</div>
        </form>
      </div>
      <div class="rev-right">
        <div class="rev-tools"><span data-shown></span><label>Sort <select data-sort aria-label="Sort reviews"><option value="new">Newest</option><option value="hi">Highest rated</option><option value="lo">Lowest rated</option></select></label></div>
        <p class="rev-empty" data-empty>No reviews yet. Be the first to share how the Signature Fit works for you.</p>
        <div class="rev-list" data-list></div>
      </div>
    </div>
  </div>
</section>

<section class="sec light">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">Complete the look</span><h2 class="h-lg">Also in the <em>collection.</em></h2></div>
      <a class="tlink" href="collection.html">View all {ARROW}</a>
    </div>
    <div class="bento rv">
      {tile("s5 r2","collection.html#flare","img/flare-runway.jpg","The Studio Flare","The Studio Flare","A flattering flared silhouette.","",True,"50% 20%","flare")}
      {tile("s7","index.html#essentials","img/essentials.jpg","The Artist's Essentials accessories","The Artist&rsquo;s Essentials","Professional beauty accessories","Coming soon","")}
      {tile("s4","collection.html","img/studio-walk.jpg","Artists in SLAQS on set","The full collection","Both fits","","","55% 50%")}
      {tile("s3","index.html#journal","img/studio-pose.jpg","Posing on set","Journal","Behind the scenes","","")}
    </div>
  </div>
</section>

</main>
<div class="sticky-cta" id="sticky"><div><b>The Signature Fit</b><small>Black &middot; £79</small></div><button type="button" class="btn btn-red" data-add data-pdp data-id="signature" data-name="The Signature Fit" data-price="79" data-img="img/signature-front-2.jpg" data-href="product.html">Add to cart</button></div>
''' + FOOTER
    return h

JS = r'''(function(){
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
})();
'''
JS = JS.replace("\n})();\n", "\n(function(d){\n" + open(os.path.join(ROOT, "js_src", "cart.js"), encoding="utf-8").read() + "\n})(document);\n})();\n")

FAV = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#0e0c0d"/><text x="32" y="43" text-anchor="middle" font-family="Georgia,serif" font-style="italic" font-weight="700" font-size="38" fill="#fff">S</text><rect x="12" y="50" width="40" height="3.5" fill="#e8212f"/></svg>'''

def w(path, s):
    with open(os.path.join(ROOT, path), 'w', encoding='utf-8') as f:
        f.write(s)

if __name__ == '__main__':
    w('index.html', home())
    w('collection.html', collection())
    w('product.html', product())
    w('js/main.js', JS)
    w('img/favicon.svg', FAV)
    print('built')
