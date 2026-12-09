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
<meta name="claude:search" content="Pre-launch ecommerce website concept for SLAQS Originals, a professional clothing and accessories brand for makeup artists. Browse the home, collection and product pages, and join the waitlist. Dark and cream editorial design with red accents, serif headings and utility-legging product photography.">
<meta name="theme-color" content="#0e0c0d">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="img/hero-trio.jpg">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="fonts/newsreader-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/inter-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/style.css">
</head>
<body data-page="{page}">
<a class="skip" href="#main">Skip to content</a>
'''

def header(active):
    def a(href, label, key):
        cur = ' aria-current="page"' if active == key else ''
        return f'<a href="{href}"{cur}>{label}</a>'
    nav = ''.join([
        a('collection.html', 'Collection', 'collection'),
        a('index.html#essentials', "Artist&rsquo;s Essentials", 'ess'),
        a('index.html#story', 'Our Story', 'story'),
        a('index.html#innovation', 'Innovation', 'inno'),
        a('index.html#journal', 'Journal', 'journal'),
    ])
    mob = ''.join([
        '<a class="m" href="collection.html">Collection</a>',
        '<a class="m" href="index.html#essentials">Artist&rsquo;s Essentials</a>',
        '<a class="m" href="index.html#story">Our Story</a>',
        '<a class="m" href="index.html#innovation">Innovation</a>',
        '<a class="m" href="index.html#journal">Journal</a>',
        f'<a class="btn btn-red" href="index.html#waitlist">Join the waitlist {ARROW}</a>',
    ])
    return f'''<div class="bar">Pre-launch &middot; Waitlist now open <a href="index.html#waitlist">Be the first to know</a></div>
<header class="hdr">
  <div class="wrap">
    <a class="logo" href="index.html" aria-label="SLAQS Originals home"><img src="img/logo.png" alt="SLAQS Originals" width="106" height="46"></a>
    <nav class="nav" aria-label="Main">{nav}</nav>
    <a class="btn btn-red hdr-cta" href="index.html#waitlist">Join the waitlist</a>
    <button class="burger" aria-label="Open menu" aria-expanded="false" aria-controls="drawer"><span></span><span></span><span></span></button>
  </div>
</header>
<div class="drawer" id="drawer" aria-hidden="true">{mob}</div>
'''

FOOTER = '''<footer class="ftr">
  <div class="wrap">
    <div class="ftr-top">
      <div>
        <img src="img/logo.png" alt="SLAQS Originals" width="125" height="54">
        <p style="max-width:34ch;margin:0">Created by an artist. Designed for artists. Professional clothing and accessories inspired by life behind the scenes.</p>
      </div>
      <div>
        <h4>Shop</h4>
        <ul>
          <li><a href="collection.html">The Collection</a></li>
          <li><a href="product.html">The Signature Fit</a></li>
          <li><a href="collection.html#flare">The Studio Flare</a></li>
          <li><a href="index.html#essentials">Artist&rsquo;s Essentials</a></li>
        </ul>
      </div>
      <div>
        <h4>Discover</h4>
        <ul>
          <li><a href="index.html#story">Our Story</a></li>
          <li><a href="index.html#innovation">Innovation</a></li>
          <li><a href="index.html#journal">Journal</a></li>
          <li><a href="index.html#waitlist">Join the waitlist</a></li>
        </ul>
      </div>
      <div>
        <h4>Help</h4>
        <ul>
          <li><a href="#">FAQ</a></li>
          <li><a href="#">Contact</a></li>
          <li><a href="#">Delivery &amp; returns</a></li>
          <li><a href="#">Privacy</a></li>
        </ul>
      </div>
    </div>
    <div class="ftr-bot">
      <span>&copy; 2026 SLAQS Originals. All rights reserved.</span>
      <span>Concept imagery shown for illustration only</span>
    </div>
  </div>
</footer>
<script src="js/main.js"></script>
</body>
</html>
'''

def waitlist_form(idp, dark_note=True, compact=False):
    return f'''<form class="form" data-waitlist novalidate>
  <div class="field">
    <input type="email" id="{idp}-email" name="email" placeholder="Email address" autocomplete="email" aria-label="Email address" required>
    <button class="btn btn-red" type="submit">Keep me in the loop {ARROW}</button>
  </div>
  <label class="consent"><input type="checkbox" name="consent" required><span>I agree to receive launch news and first looks from SLAQS Originals, and understand I can unsubscribe at any time. <a href="#">Privacy policy</a></span></label>
  <div class="msg" role="alert" aria-live="polite"></div>
  <div class="ok" role="status"><b>You&rsquo;re on the list.</b><span>We&rsquo;ll be in touch with first looks and launch news.</span></div>
</form>'''

# ------------------------------------------------------------------ HOME
def home():
    t = "SLAQS Originals | The art of being ready"
    d = "Professional clothing and accessories inspired by life behind the scenes. Fashion meets function, without compromise. Join the waitlist."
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
        <a class="tlink" href="#waitlist" style="color:#fff">Join the waitlist {ARROW}</a>
      </div>
    </div>
    <div class="hero-img">
      <img src="img/hero-trio.jpg" alt="Three makeup artists in black SLAQS utility leggings and fitted tops" width="1077" height="952" fetchpriority="high">
      <div class="hero-tag">The art of being ready</div>
    </div>
  </div>
</section>

<div class="marq" aria-hidden="true">
  <div class="marq-in">
    <span>Created by an artist</span><span>Designed for artists</span><span>Fashion meets function</span><span>Without compromise</span><span>The art of being ready</span>
    <span>Created by an artist</span><span>Designed for artists</span><span>Fashion meets function</span><span>Without compromise</span><span>The art of being ready</span>
  </div>
</div>

<section class="sec light" id="collection">
  <div class="wrap">
    <div class="fits">
      <div class="fits-intro rv">
        <span class="eyebrow">The collection</span>
        <h2 class="h-lg">Two silhouettes. <em>One purpose.</em></h2>
        <span class="rule"></span>
        <p class="lead" style="margin:26px 0 30px">Two fits, one idea: clothing that keeps up with the work. Pick the silhouette that moves the way you do.</p>
        <a class="tlink" href="collection.html">Explore the fits {ARROW}</a>
      </div>
      <a class="fit rv d1" href="product.html">
        <div class="ph"><img src="img/signature-front.jpg" alt="The Signature Fit, close-fitting black utility leggings" width="487" height="847" loading="lazy"><span class="tag">Waitlist</span></div>
        <h3>The Signature Fit</h3>
        <p>Close-fitting utility leggings.</p>
        <div class="pr">Black &middot; Price to be confirmed</div>
        <span class="tlink">Join the waitlist {ARROW}</span>
      </a>
      <a class="fit rv d2" href="collection.html#flare">
        <div class="ph"><img src="img/flare-runway.jpg" alt="The Studio Flare, black flared utility trousers" width="487" height="847" loading="lazy"><span class="tag">Waitlist</span></div>
        <h3>The Studio Flare</h3>
        <p>A flattering flared silhouette.</p>
        <div class="pr">Black &middot; Price to be confirmed</div>
        <span class="tlink">Join the waitlist {ARROW}</span>
      </a>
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
      <div class="portrait rv" role="img" aria-label="Founder portrait placeholder for Kate Griffiths">
        <small>Founder portrait<br>Approved image to be supplied</small>
        <div class="nm">Kate<br>Griffiths</div>
      </div>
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
        <a class="btn btn-red" href="#waitlist">Register your interest {ARROW}</a>
      </div>
      <div class="rv d1"><img src="img/essentials.jpg" alt="SLAQS professional brush set, towel, brush cleanser and makeup wipes" width="1077" height="952" loading="lazy"></div>
    </div>

    <div class="cards3">
      <a class="acard rv" href="#waitlist"><div class="ph"><img src="img/brush-set.jpg" alt="Professional brush set in a zipped case" width="592" height="562" loading="lazy"></div><h3>Professional brush set</h3><span class="st">Coming soon</span><br><span class="tlink on-dark">Register interest {ARROW}</span></a>
      <a class="acard rv d1" href="#waitlist"><div class="ph"><img src="img/carry-bag.jpg" alt="Artist's carry bag with brush storage" width="592" height="562" loading="lazy"></div><h3>Artist&rsquo;s carry bag</h3><span class="st">Coming soon</span><br><span class="tlink on-dark">Register interest {ARROW}</span></a>
      <a class="acard rv d2" href="#waitlist"><div class="ph"><img src="img/brush-roll.jpg" alt="Roll-up brush organiser" width="592" height="562" loading="lazy"></div><h3>Roll-up brush organiser</h3><span class="st">Coming soon</span><br><span class="tlink on-dark">Register interest {ARROW}</span></a>
    </div>

    <div class="finish rv">
      <div class="tx">
        <span class="eyebrow">Everyday artistry</span>
        <h2 class="h-md">The finishing <em>touches.</em></h2>
        <p>Makeup bags, artist towels, wipes and brush cleansing essentials. Future concepts, subject to sampling and commercial approval.</p>
        <a class="tlink" href="#waitlist">Explore the wish list {ARROW}</a>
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

<section class="wl dark" id="waitlist">
  <div class="wl-copy rv">
    <span class="eyebrow on-dark">Be the first to know</span>
    <h2 class="h-lg">Something original <em>is coming.</em></h2>
    <span class="rule"></span>
    <p class="lead" style="margin-top:26px">Join our community for first looks, launch news and the story behind the collection.</p>
    {waitlist_form("wl")}
  </div>
  <div class="wl-img"><img src="img/waitlist.jpg" alt="Three artists in SLAQS black fitted tops and utility belts" width="1077" height="952" loading="lazy"></div>
</section>

</main>
''' + FOOTER
    return h

# ------------------------------------------------------------------ COLLECTION
def collection():
    t = "The Collection | SLAQS Originals"
    d = "Two silhouettes, one purpose. The Signature Fit and The Studio Flare: professional utility leggings designed for artists. Join the waitlist."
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
      <span class="pill">Pre-launch &middot; Waitlist open</span>
      <div class="chips" role="group" aria-label="Filter by fit">
        <button class="chip" aria-pressed="true" data-f="all">All fits</button>
        <button class="chip" aria-pressed="false" data-f="signature">The Signature Fit</button>
        <button class="chip" aria-pressed="false" data-f="flare">The Studio Flare</button>
      </div>
    </div>
    <div class="pgrid">
      <a class="pc rv" href="product.html" data-fit="signature">
        <div class="ph">
          <span class="badge">Waitlist</span>
          <img class="a" src="img/signature-front.jpg" alt="The Signature Fit, front view" width="487" height="847">
          <img class="b" src="img/signature-back.jpg" alt="The Signature Fit, back view" width="465" height="877" loading="lazy">
          <span class="quick">Join the waitlist</span>
        </div>
        <div class="meta">
          <div><h3>The Signature Fit</h3><p class="sub">Close-fitting utility leggings.</p></div>
          <div class="price">Price to be confirmed</div>
        </div>
      </a>
      <a class="pc rv d1" id="flare" href="product.html" data-fit="flare">
        <div class="ph">
          <span class="badge">Waitlist</span>
          <img class="a" src="img/flare-runway.jpg" alt="The Studio Flare, front view" width="487" height="847">
          <img class="b" src="img/studio-flare.jpg" alt="The Studio Flare on set" width="915" height="615" loading="lazy" style="object-position:62% 50%">
          <span class="quick">Join the waitlist</span>
        </div>
        <div class="meta">
          <div><h3>The Studio Flare</h3><p class="sub">A flattering flared silhouette.</p></div>
          <div class="price">Price to be confirmed</div>
        </div>
      </a>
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

<section class="sec wine">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow on-dark">Coming next</span><h2 class="h-lg">The Artist&rsquo;s <em>Essentials.</em></h2></div>
      <p class="lead" style="margin:0;color:#d8c9cc">A future collection of professional beauty accessories. Register your interest and we&rsquo;ll let you know first.</p>
    </div>
    <div class="cards3">
      <a class="acard rv" href="index.html#waitlist"><div class="ph"><img src="img/brush-set.jpg" alt="Professional brush set" width="592" height="562" loading="lazy"></div><h3>Professional brush set</h3><span class="st">Coming soon</span><br><span class="tlink on-dark">Register interest {ARROW}</span></a>
      <a class="acard rv d1" href="index.html#waitlist"><div class="ph"><img src="img/carry-bag.jpg" alt="Artist's carry bag" width="592" height="562" loading="lazy"></div><h3>Artist&rsquo;s carry bag</h3><span class="st">Coming soon</span><br><span class="tlink on-dark">Register interest {ARROW}</span></a>
      <a class="acard rv d2" href="index.html#waitlist"><div class="ph"><img src="img/brush-roll.jpg" alt="Roll-up brush organiser" width="592" height="562" loading="lazy"></div><h3>Roll-up brush organiser</h3><span class="st">Coming soon</span><br><span class="tlink on-dark">Register interest {ARROW}</span></a>
    </div>
  </div>
</section>

<section class="banner">
  <img src="img/studio-trio.jpg" alt="" aria-hidden="true">
  <div class="wrap"><div class="box rv">
    <span class="eyebrow on-dark">Be the first to know</span>
    <h2 class="h-lg">Something original <em>is coming.</em></h2>
    <span class="rule"></span>
    <p class="lead" style="margin-top:26px;color:#d9d2cb">Join our community for first looks, launch news and the story behind the collection.</p>
    {waitlist_form("cw")}
  </div></div>
</section>

</main>
''' + FOOTER
    return h

# ------------------------------------------------------------------ PRODUCT
def product():
    t = "The Signature Fit | SLAQS Originals"
    d = "Close-fitting utility leggings in black, designed for movement with considered storage and a removable utility belt. Join the waitlist."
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
        <span class="pill">Pre-launch &middot; Waitlist open</span>
        <h1>The Signature Fit</h1>
        <div class="meta-line"><span class="swatch"><i></i>Black</span><span class="dot"></span><span>Price to be confirmed</span></div>
        <p class="desc">Designed for movement, with considered storage and a removable utility belt. Close-fitting utility leggings made for life behind the scenes.</p>
        <ul class="hl">
          <li>Heavyweight stretch fabric with brushed interior</li>
          <li>Neoprene-backed knee and pocket panels</li>
          <li>Dedicated brush storage</li>
          <li>Removable, modular utility belt</li>
        </ul>

        <div class="wcard" id="join">
          <h2>Join the waitlist</h2>
          <p>Sizes, pricing and delivery are being finalised. Leave your details and we&rsquo;ll tell you the moment the Signature Fit is available.</p>
          <form class="form" data-waitlist novalidate>
            <div class="row2">
              <div class="field"><input type="text" name="size" placeholder="Your usual size (optional)" aria-label="Your usual size, optional"></div>
              <div class="field"><input type="email" id="pp-email" name="email" placeholder="Email address" autocomplete="email" aria-label="Email address" required></div>
            </div>
            <label class="consent"><input type="checkbox" name="consent" required><span>I agree to receive launch news from SLAQS Originals and can unsubscribe at any time. <a href="#">Privacy policy</a></span></label>
            <button class="btn btn-red" type="submit">Join the waitlist {ARROW}</button>
            <div class="msg" role="alert" aria-live="polite"></div>
            <div class="ok" role="status"><b>You&rsquo;re on the list.</b><span>We&rsquo;ll be in touch about the Signature Fit.</span></div>
          </form>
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

<section class="sec light">
  <div class="wrap">
    <div class="sec-head rv">
      <div><span class="eyebrow">Complete the look</span><h2 class="h-lg">Also in the <em>collection.</em></h2></div>
      <a class="tlink" href="collection.html">View all {ARROW}</a>
    </div>
    <div class="pgrid">
      <a class="pc rv" href="collection.html#flare">
        <div class="ph"><span class="badge">Waitlist</span><img class="a" src="img/flare-runway.jpg" alt="The Studio Flare" width="487" height="847" loading="lazy"><img class="b" src="img/studio-flare.jpg" alt="" aria-hidden="true" width="915" height="615" loading="lazy" style="object-position:62% 50%"></div>
        <div class="meta"><div><h3>The Studio Flare</h3><p class="sub">A flattering flared silhouette.</p></div><div class="price">Price to be confirmed</div></div>
      </a>
      <a class="pc rv d1" href="index.html#essentials">
        <div class="ph"><span class="badge" style="background:var(--ink)">Coming soon</span><img class="a" src="img/essentials.jpg" alt="The Artist's Essentials accessories" width="1077" height="952" loading="lazy" style="object-position:50% 50%"></div>
        <div class="meta"><div><h3>The Artist&rsquo;s Essentials</h3><p class="sub">Professional beauty accessories. Register your interest.</p></div></div>
      </a>
    </div>
  </div>
</section>

</main>
<div class="sticky-cta" id="sticky"><div><b>The Signature Fit</b><small>Black &middot; Price to be confirmed</small></div><a class="btn btn-red" href="#join">Join waitlist</a></div>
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
'''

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
