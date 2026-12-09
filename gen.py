#!/usr/bin/env python3
"""Builds the SLAQS Originals pages: index.html, collection.html, product.html
Look and feel: friendly, shop-first, rounded (reference: Designed By Debz concept), in SLAQS black / red / cream.
Ratings, reviews and prices are placeholder sample values for the design preview."""
import os, json
ROOT = os.path.dirname(os.path.abspath(__file__))
ARROW = '<span class="ar" aria-hidden="true">&rarr;</span>'

# ---------------------------------------------------------------- data (placeholders)
# SEED: star counts [_, 1*, 2*, 3*, 4*, 5*]
SEED = {
    "signature": [0, 0, 1, 2, 9, 36],
    "flare":     [0, 0, 1, 2, 6, 22],
    "brush":     [0, 0, 1, 2, 13, 71],
    "bag":       [0, 0, 1, 3, 9, 41],
    "roll":      [0, 0, 1, 2, 6, 20],
    "finish":    [0, 0, 0, 1, 5, 16],
}
def seed_stats():
    n = sum(sum(v[1:]) for v in SEED.values())
    t = sum(sum(i * c for i, c in enumerate(v)) for v in SEED.values())
    return round(t / n, 1), n
AVG, TOTAL = seed_stats()

PRODUCTS = {
    "signature": dict(name="The Signature Fit", sub="Close-fitting utility leggings", color="Black", price="£79", href="product.html", cat="leggings", badge="New in", cta="Choose size",
        imgs=["img/signature-front-2.jpg", "img/signature-back.jpg", "img/signature-front.jpg", "img/details.jpg"],
        alts=["The Signature Fit, front view", "The Signature Fit, back view", "The Signature Fit, studio view", "Details: belt loops, woven label and neoprene panel"], pos="50% 12%", fit="contain"),
    "flare": dict(name="The Studio Flare", sub="A flattering flared silhouette", color="Black", price="£85", href="product.html", cat="leggings", badge="New in", cta="Choose size",
        imgs=["img/flare-runway.jpg", "img/studio-flare.jpg", "img/studio-walk.jpg"],
        alts=["The Studio Flare, front view", "The Studio Flare worn on set", "The Studio Flare in motion on set"], pos="50% 15%", fit="cover"),
    "brush": dict(name="Professional brush set", sub="Rose gold brushes in a zipped velvet case", color="", price="£49", href="collection.html#essentials", cat="essentials", badge="", cta="Join the waitlist",
        imgs=["img/brush-set.jpg", "img/essentials.jpg"],
        alts=["Professional brush set in a zipped case", "Brush set with towel, cleanser and wipes"], pos="40% 50%", fit="cover"),
    "bag": dict(name="Artist’s carry bag", sub="Brush storage and room for the kit", color="", price="£69", href="collection.html#essentials", cat="essentials", badge="", cta="Join the waitlist",
        imgs=["img/carry-bag.jpg", "img/finishing.jpg"],
        alts=["Artist's carry bag, open with brush storage", "Makeup bag with towel, cleanser and wipes"], pos="50% 50%", fit="cover"),
    "roll": dict(name="Roll-up brush organiser", sub="A roll-up case for the tools of the trade", color="", price="£34", href="collection.html#essentials", cat="essentials", badge="", cta="Join the waitlist",
        imgs=["img/brush-roll.jpg", "img/essentials.jpg"],
        alts=["Roll-up brush organiser", "Brush set with towel, cleanser and wipes"], pos="45% 50%", fit="cover"),
    "finish": dict(name="The finishing touches set", sub="Towel, cleanser and wipes", color="", price="£29", href="collection.html#essentials", cat="essentials", badge="", cta="Join the waitlist",
        imgs=["img/finishing.jpg", "img/essentials.jpg"],
        alts=["Makeup bag with towel, cleanser and wipes", "Brush set with towel, cleanser and wipes"], pos="50% 50%", fit="cover"),
}

# ---------------------------------------------------------------- icons
def ico(n, cls="ic"):
    p = {
     "search": '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
     "heart": '<path d="M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.5A4 4 0 0 1 19 10c0 5.5-7 10-7 10z"/>',
     "ig": '<rect x="4" y="4" width="16" height="16" rx="5"/><circle cx="12" cy="12" r="3.6"/><circle cx="17" cy="7" r=".6"/>',
     "yt": '<rect x="3" y="6" width="18" height="12" rx="4"/><path d="M10.5 9.5l4 2.5-4 2.5z"/>',
     "fb": '<path d="M14 8h2V5h-2a3 3 0 0 0-3 3v2H9v3h2v6h3v-6h2l.5-3H14V8z"/>',
     "tt": '<path d="M14 4v10.2a3 3 0 1 1-3-3M14 4c0 2.2 1.7 4 4 4"/>',
     "up": '<path d="M12 19V5M5 12l7-7 7 7"/>',
     "ruler": '<rect x="2.5" y="8" width="19" height="8" rx="1.5" transform="rotate(-30 12 12)"/><path d="M8 13.5l1.5 1M11 11.8l1 .7M14 10l1.5 1"/>',
     "brush": '<path d="M18 3l3 3-9 9-3-3zM9 12c-3 0-4 2-4 4s-1 3-2 4c3 0 6 0 7-3 .5-1.5 0-2.5-1-3.5"/>',
     "bag": '<path d="M5 8h14l-1 12H6zM9 8V6a3 3 0 0 1 6 0v2"/>',
     "chat": '<path d="M4 5h16v11H9l-5 4z"/>',
     "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
     "truck": '<path d="M2 6h11v10H2zM13 10h4l3 3v3h-7zM6 18.5a1.5 1.5 0 1 0 .01 0M16 18.5a1.5 1.5 0 1 0 .01 0"/>',
     "care": '<path d="M4 8l4-3 4 2 4-2 4 3-2.5 3L16 10v9H8v-9l-1.5 1z"/>',
     "star": '<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
    }[n]
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'

SOCIAL = ''.join(f'<a href="#" aria-label="{l}">{ico(k)}</a>' for k, l in [("ig", "Instagram"), ("tt", "TikTok"), ("yt", "YouTube"), ("fb", "Facebook")])

# ---------------------------------------------------------------- shared chrome
def head(title, desc, page):
    return f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="claude:search" content="Pre-launch ecommerce website concept for SLAQS Originals, a professional clothing and accessories brand for makeup artists. Browse the home, collection and product pages.">
<meta name="theme-color" content="#2a0d14">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="img/hero-trio.jpg">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="fonts/fredoka-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/dm-sans-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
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
        a('product.html', 'The Signature Fit', 'product'),
        a('collection.html#flare', 'The Studio Flare', 'flare'),
        a('collection.html#essentials', "Artist&rsquo;s Essentials", 'ess'),
        a('index.html#story', 'Our Story', 'story'),
        a('index.html#journal', 'Journal', 'journal'),
    ])
    mob = ''.join([
        '<a class="m" href="collection.html">Collection</a>',
        '<a class="m" href="product.html">The Signature Fit</a>',
        '<a class="m" href="collection.html#flare">The Studio Flare</a>',
        '<a class="m" href="collection.html#essentials">Artist&rsquo;s Essentials</a>',
        '<a class="m" href="index.html#story">Our Story</a>',
        '<a class="m" href="index.html#journal">Journal</a>',
        f'<a class="btn btn-red" href="index.html#waitlist">Join the waitlist {ARROW}</a>',
    ])
    return f'''<div class="bar">Pre-launch &middot; Join the waitlist for first access <a href="index.html#waitlist">Sign up</a></div>
<header class="hdr">
  <div class="wrap hdr-in">
    <a class="logo" href="index.html" aria-label="SLAQS Originals home"><img src="img/logo-dark.png" alt="SLAQS Originals" width="106" height="46"></a>
    <nav class="nav" aria-label="Main">{nav}</nav>
    <div class="hdr-act">
      <button class="ib srch-btn" type="button" aria-label="Search" aria-expanded="false" aria-controls="srch">{ico('search')}</button>
      <a class="ib" href="index.html#waitlist" aria-label="Wish list: join the waitlist">{ico('heart')}</a>
      <a class="btn btn-red btn-sm hdr-cta" href="index.html#waitlist">Join the waitlist</a>
      <button class="burger" aria-label="Open menu" aria-expanded="false" aria-controls="drawer"><span></span><span></span><span></span></button>
    </div>
  </div>
  <div class="hdr-line" aria-hidden="true"></div>
  <div class="srch" id="srch" hidden><div class="wrap">
    <label class="srch-f">{ico('search')}<input type="search" placeholder="Search the collection" aria-label="Search the collection" autocomplete="off"></label>
    <div class="srch-res" aria-live="polite"></div>
  </div></div>
</header>
<div class="drawer" id="drawer" aria-hidden="true">{mob}</div>
'''

def waitlist_form(idp, label="Keep me in the loop"):
    return f'''<form class="form" data-waitlist novalidate>
  <div class="field">
    <input type="email" id="{idp}-email" name="email" placeholder="Email address" autocomplete="email" aria-label="Email address" required>
    <button class="btn btn-ink" type="submit">{label}</button>
  </div>
  <label class="consent"><input type="checkbox" name="consent" required><span>I agree to receive launch news and first looks from SLAQS Originals, and understand I can unsubscribe at any time. <a href="#">Privacy policy</a></span></label>
  <div class="msg" role="alert" aria-live="polite"></div>
  <div class="ok" role="status"><b>You&rsquo;re on the list.</b><span>We&rsquo;ll be in touch with first looks and launch news.</span></div>
</form>'''

def footer():
    return f'''<footer class="ftr">
  <div class="wrap">
    <div class="ftr-top">
      <div class="ft-brand">
        <img src="img/logo.png" alt="SLAQS Originals" width="125" height="54">
        <p>Created by an artist. Designed for artists. Professional clothing and accessories inspired by life behind the scenes.</p>
        <div class="ft-rate"><span class="stars"><span>&#9733;&#9733;&#9733;&#9733;&#9733;</span><i style="width:{AVG/5*100:.0f}%">&#9733;&#9733;&#9733;&#9733;&#9733;</i></span> <b>{AVG}</b> from {TOTAL} sample ratings</div>
        <div class="soc">{SOCIAL}</div>
      </div>
      <div><h4>Shop</h4><ul>
        <li><a href="collection.html">The Collection</a></li>
        <li><a href="product.html">The Signature Fit</a></li>
        <li><a href="collection.html#flare">The Studio Flare</a></li>
        <li><a href="collection.html#essentials">Artist&rsquo;s Essentials</a></li></ul></div>
      <div><h4>Size and fit</h4><ul>
        <li><a href="product.html#size">Size guide</a></li>
        <li><a href="product.html#reviews">Ratings &amp; reviews</a></li>
        <li><a href="collection.html#faq">Fit questions</a></li>
        <li><a href="index.html#waitlist">Join the waitlist</a></li></ul></div>
      <div><h4>The brand</h4><ul>
        <li><a href="index.html#story">Our Story</a></li>
        <li><a href="index.html#innovation">Function meets fashion</a></li>
        <li><a href="index.html#journal">Journal</a></li>
        <li><a href="#">Contact</a></li></ul></div>
      <div class="ft-news"><h4>New drops, first</h4>
        <form class="form mini" data-waitlist novalidate>
          <div class="field"><input type="email" id="ft-email" name="email" placeholder="Email address" autocomplete="email" aria-label="Email address" required><button class="btn btn-red btn-sm" type="submit">Sign up</button></div>
          <label class="consent"><input type="checkbox" name="consent" required><span>I agree to receive launch news and can unsubscribe at any time.</span></label>
          <div class="msg" role="alert" aria-live="polite"></div>
          <div class="ok" role="status"><b>You&rsquo;re on the list.</b><span>Thank you.</span></div>
        </form>
      </div>
    </div>
    <div class="ftr-bot">
      <div class="ft-sel"><span class="pillsel">United Kingdom (&pound; GBP)</span><span class="pillsel">English</span></div>
      <span>&copy; 2026 SLAQS Originals. This is a design concept: ratings, reviews and prices are sample values and imagery is for illustration only.</span>
      <button class="totop" type="button" aria-label="Back to top">{ico('up')}</button>
    </div>
  </div>
</footer>
<script src="js/main.js"></script>
</body>
</html>
'''

# ---------------------------------------------------------------- components
def pcard(pid, badge=None, cta=None, ratio="4/5", idx=0):
    p = PRODUCTS[pid]
    imgs, alts = p["imgs"], p["alts"]
    n = len(imgs)
    slides = "".join(f'<img class="sl{" on" if i == 0 else ""}" src="{s}" alt="{alts[i]}" style="object-position:{p["pos"]}"{"" if i == 0 else " loading=\"lazy\""}>' for i, s in enumerate(imgs))
    dots = "".join(f'<button type="button" class="th{" on" if i == 0 else ""}" aria-label="Show image {i+1} of {n}"></button>' for i in range(n))
    b = badge if badge is not None else p["badge"]
    btag = f'<span class="badge">{b}</span>' if b else ""
    sub = p["sub"] + (f' &middot; {p["color"]}' if p["color"] else "")
    return f'''<article class="pcard" data-pcard data-id="{pid}" data-cat="{p["cat"]}" data-price="{p["price"][1:]}" data-i="{idx}">
  <div class="pc-main fit-{p["fit"]}" style="aspect-ratio:{ratio}">
    <a class="pc-link" href="{p["href"]}" aria-label="{p["name"]}"></a>
    {slides}{btag}
    <button type="button" class="ar-btn prev" aria-label="Previous image">&lsaquo;</button>
    <button type="button" class="ar-btn next" aria-label="Next image">&rsaquo;</button>
    <span class="pc-dots">{dots}</span>
  </div>
  <div class="pc-body">
    <div class="pc-rt" data-rt="{pid}" data-compact></div>
    <h3><a href="{p["href"]}">{p["name"]}</a></h3>
    <p class="pc-sub">{sub}</p>
    <div class="pc-price">{p["price"]}</div>
    <a class="btn btn-outline btn-block" href="{p["href"]}">{cta or p["cta"]}</a>
  </div>
</article>'''

def sample_reviews():
    rv = [("Holds everything I need", "Brushes, a spare palette and my phone all fit without bulk. Comfortable through a 12 hour call.", "Sample reviewer"),
          ("Moves with me", "The stretch is excellent and the knee panels stay put when I crouch.", "Sample reviewer"),
          ("Great on a long shoot", "Love the belt. The brushed interior is a lifesaver on cold set days.", "Sample reviewer")]
    return "".join(f'''<article class="rcard"><div class="stars"><span>&#9733;&#9733;&#9733;&#9733;&#9733;</span><i style="width:100%">&#9733;&#9733;&#9733;&#9733;&#9733;</i></div><h4>{t}</h4><p>{b}</p><div class="rc-by"><b>{n}</b><span class="tagmint">Sample review</span></div></article>''' for t, b, n in rv)

# ---------------------------------------------------------------- HOME
def home():
    t = "SLAQS Originals | Professional clothing for makeup artists"
    d = "Created by an artist. Designed for artists. Close-fitting and flared utility leggings with built-in storage, plus The Artist's Essentials. Join the waitlist."
    h = head(t, d, "home") + header("home")
    h += f'''<main id="main">

<section class="hero">
  <div class="wrap hero-in">
    <div class="hero-copy">
      <span class="eyebrow">Created by an artist. Designed for artists.</span>
      <h1>Creativity never stands still.</h1>
      <p class="lead">Professional clothing and accessories inspired by life behind the scenes. Fashion meets function, without compromise.</p>
      <div class="ctas"><a class="btn btn-ink" href="collection.html">Shop the collection</a><a class="btn btn-outline" href="#waitlist">Join the waitlist</a></div>
      <div class="hero-rate"><span class="stars"><span>&#9733;&#9733;&#9733;&#9733;&#9733;</span><i style="width:{AVG/5*100:.0f}%">&#9733;&#9733;&#9733;&#9733;&#9733;</i></span><b>{AVG}</b><span>from {TOTAL} sample ratings</span></div>
    </div>
    <div class="hero-card">
      <img src="img/hero-trio.jpg" alt="Three makeup artists in black SLAQS utility leggings and fitted tops" width="1077" height="952" fetchpriority="high">
      <span class="float f1">Brush storage built in</span>
      <span class="float f2">Made for artists</span>
    </div>
  </div>
</section>

<section class="sec tight">
  <div class="wrap">
    <div class="fcards">
      <a class="fcard" href="product.html#size"><span class="fi">{ico('ruler')}</span><div><h3>Find your fit</h3><p>See the size guide for both silhouettes.</p></div></a>
      <a class="fcard" href="product.html"><span class="fi">{ico('brush')}</span><div><h3>Built for the kit</h3><p>Dedicated brush storage and a modular belt.</p></div></a>
      <a class="fcard" href="collection.html#essentials"><span class="fi">{ico('bag')}</span><div><h3>Complete the look</h3><p>Shop The Artist&rsquo;s Essentials.</p></div></a>
    </div>
  </div>
</section>

<div class="trust"><div class="wrap"><span>Created by an artist</span><span>Designed for movement</span><span>Dedicated brush storage</span><span>Removable utility belt</span></div></div>

<section class="sec">
  <div class="wrap">
    <div class="sec-head rv"><span class="eyebrow">Shop by style</span><h2>Start with what suits you</h2></div>
    <div class="circles rv">
      <a class="circle" href="product.html"><span class="cimg c1"><img src="img/signature-front.jpg" alt="The Signature Fit" loading="lazy" style="object-position:50% 20%"></span><b>The Signature Fit</b></a>
      <a class="circle" href="collection.html#flare"><span class="cimg c2"><img src="img/flare-runway.jpg" alt="The Studio Flare" loading="lazy" style="object-position:50% 18%"></span><b>The Studio Flare</b></a>
      <a class="circle" href="product.html#details"><span class="cimg c3"><img src="img/details.jpg" alt="Utility details close-up" loading="lazy"></span><b>The details</b></a>
      <a class="circle" href="collection.html#essentials"><span class="cimg c4"><img src="img/essentials.jpg" alt="The Artist's Essentials" loading="lazy"></span><b>Artist&rsquo;s Essentials</b></a>
    </div>
  </div>
</section>

<section class="sec tint">
  <div class="wrap">
    <div class="sec-head rv"><span class="eyebrow">The collection</span><h2>Best-rated by artists</h2></div>
    <div class="pgrid4 rv">
      {pcard("signature", idx=0)}
      {pcard("flare", idx=1)}
      {pcard("brush", idx=2)}
      {pcard("bag", idx=3)}
    </div>
    <div class="center"><a class="btn btn-ink" href="collection.html">See the full collection</a></div>
  </div>
</section>

<section class="sec" id="innovation">
  <div class="wrap split">
    <div class="photo rv"><img src="img/details.jpg" alt="Close-up details: belt loops, woven SLAQS label and neoprene pocket panels" width="1077" height="952" loading="lazy"></div>
    <div class="rv">
      <span class="eyebrow">Beauty in the details</span>
      <h2>Function meets fashion.</h2>
      <p class="lead">Designed for movement, with considered storage and a removable utility belt. Every detail earns its place on set.</p>
      <ul class="chips">
        <li><i></i>Heavyweight stretch fabric with brushed interior</li>
        <li><i></i>Neoprene-backed knee and pocket panels</li>
        <li><i></i>Dedicated brush storage</li>
        <li><i></i>Modular belt</li>
      </ul>
      <a class="btn btn-ink" href="product.html">Explore the design</a>
    </div>
  </div>
  <div class="wrap">
    <div class="rsum rv">
      <div><span class="stars lg"><span>&#9733;&#9733;&#9733;&#9733;&#9733;</span><i style="width:{AVG/5*100:.0f}%">&#9733;&#9733;&#9733;&#9733;&#9733;</i></span></div>
      <div><b class="big">{AVG}</b> <span>out of 5, from {TOTAL} sample ratings</span></div>
      <a class="tlink" href="product.html#reviews">Read the reviews {ARROW}</a>
    </div>
    <div class="rcards rv">{sample_reviews()}</div>
  </div>
</section>

<section class="sec tint" id="story">
  <div class="wrap split rev">
    <div class="rv">
      <span class="eyebrow">The woman behind the brand</span>
      <h2>A lifetime of creativity. A new chapter.</h2>
      <p class="lead">Kate is an award-winning makeup and special effects artist whose career spans film, television, theatre and creative education.</p>
      <p class="lead">SLAQS grew from her own practical clothing prototype and the demands of working behind the scenes.</p>
      <a class="btn btn-outline" href="#journal">Discover Kate&rsquo;s story</a>
    </div>
    <figure class="portrait rv"><img src="img/kate.jpg" alt="Kate Griffiths, founder of SLAQS Originals" width="1100" height="1100" loading="lazy"><figcaption><span>Founder</span><b>Kate Griffiths</b></figcaption></figure>
  </div>
</section>

<section class="sec" id="essentials">
  <div class="wrap">
    <div class="ess rv">
      <div class="ess-copy">
        <span class="eyebrow on-dark">The Artist&rsquo;s Essentials</span>
        <h2>The tools of the trade, beautifully made.</h2>
        <p>Professional beauty accessories, designed around life behind the scenes.</p>
        <div class="ess-thumbs">
          <a href="collection.html#essentials"><img src="img/brush-set.jpg" alt="Professional brush set" loading="lazy"><span>Brush set</span></a>
          <a href="collection.html#essentials"><img src="img/carry-bag.jpg" alt="Artist's carry bag" loading="lazy"><span>Carry bag</span></a>
          <a href="collection.html#essentials"><img src="img/brush-roll.jpg" alt="Roll-up brush organiser" loading="lazy"><span>Roll-up organiser</span></a>
        </div>
        <a class="btn btn-red" href="collection.html#essentials">Shop the essentials</a>
      </div>
      <div class="ess-img"><img src="img/essentials.jpg" alt="SLAQS brush set, towel, cleanser and wipes" width="1000" height="800" loading="lazy"></div>
    </div>
  </div>
</section>

<section class="sec tight" id="journal">
  <div class="wrap">
    <div class="sec-head rv"><span class="eyebrow">Journal</span><h2>Behind the scenes</h2></div>
    <div class="jgrid rv">
      <a class="jcard" href="#"><span class="jimg"><img src="img/studio-walk.jpg" alt="Artists in SLAQS walking on set" loading="lazy" style="object-position:50% 40%"></span><span class="tagpill">Behind the scenes</span></a>
      <a class="jcard" href="#"><span class="jimg"><img src="img/studio-pose.jpg" alt="Posing on set in SLAQS" loading="lazy" style="object-position:50% 30%"></span><span class="tagpill">Between takes</span></a>
      <a class="jcard" href="#"><span class="jimg"><img src="img/studio-flare.jpg" alt="The Studio Flare worn on set" loading="lazy" style="object-position:55% 40%"></span><span class="tagpill">Both fits in motion</span></a>
    </div>
  </div>
</section>

<section class="sec" id="waitlist">
  <div class="wrap">
    <div class="wl-card rv">
      <div class="wl-copy">
        <span class="eyebrow">Join the waitlist</span>
        <h2>Something original is coming.</h2>
        <p class="lead">Be the first to hear about launch dates, first looks and The Artist&rsquo;s Essentials.</p>
        {waitlist_form("wl")}
      </div>
      <div class="wl-img"><img src="img/waitlist.jpg" alt="SLAQS utility leggings and accessories" width="900" height="900" loading="lazy"></div>
    </div>
  </div>
</section>

</main>
''' + footer()
    return h

# ---------------------------------------------------------------- COLLECTION
def collection():
    t = "The Collection | SLAQS Originals"
    d = "Two silhouettes, one purpose. The Signature Fit and The Studio Flare utility leggings, plus The Artist's Essentials. Join the waitlist."
    order = ["signature", "flare", "brush", "bag", "roll", "finish"]
    cards = "\n      ".join(pcard(pid, idx=i) for i, pid in enumerate(order))
    h = head(t, d, "collection") + header("collection")
    h += f'''<main id="main">

<section class="chead">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><i>/</i><span>Collection</span></nav>
    <div class="chead-in">
      <div>
        <span class="eyebrow">Shop</span>
        <h1>Two silhouettes. One purpose.</h1>
        <p class="lead">Close-fitting or flared, both fits are designed for movement, with considered storage built in. Pick a silhouette, then add The Artist&rsquo;s Essentials.</p>
        <div class="tags"><span>Utility storage</span><span>Removable belt</span><span>Made for artists</span></div>
      </div>
      <div class="chead-img"><img src="img/studio-flare.jpg" alt="Artist wearing The Studio Flare on set" width="600" height="600" style="object-position:55% 25%"></div>
    </div>
    <div class="hcards">
      <a class="hcard" href="product.html#size"><b>Not sure of your size?</b><span>Use the size guide</span></a>
      <a class="hcard" href="#"><b>Want help from a person?</b><span>Contact the team</span></a>
      <a class="hcard" href="product.html#details"><b>Made for artists</b><span>See the utility details</span></a>
      <a class="hcard" href="product.html#reviews"><b>Rated {AVG}</b><span>{TOTAL} sample ratings</span></a>
    </div>
  </div>
</section>

<section class="sec tight" id="flare">
  <div class="wrap">
    <div class="toolbar">
      <div class="tb-l"><b data-count>6 products</b>
        <span class="fchips" role="group" aria-label="Filter products"><button class="fchip" type="button" data-f="all" aria-pressed="true">All</button><button class="fchip" type="button" data-f="leggings" aria-pressed="false">Leggings</button><button class="fchip" type="button" data-f="essentials" aria-pressed="false">Essentials</button></span>
      </div>
      <label class="sortsel">Sort by
        <select data-sort-products aria-label="Sort products"><option value="feat">Featured</option><option value="rate">Best rated</option><option value="rev">Most reviewed</option><option value="lo">Price: low to high</option></select>
      </label>
    </div>
    <div class="pgrid3" data-grid id="essentials">
      {cards}
    </div>
  </div>
</section>

<section class="sec tint" id="faq">
  <div class="wrap narrow">
    <h2 class="center">Fit questions</h2>
    <div class="faq">
      <details><summary>How do the sizes work?</summary><p>The full size range and guide are being finalised for launch. Pick a size on the product page and join the waitlist, and we will tell you as soon as it is confirmed.</p></details>
      <details><summary>What are the utility details?</summary><p>Heavyweight stretch fabric with a brushed interior, neoprene-backed knee and pocket panels, dedicated brush storage and a removable, modular utility belt.</p></details>
      <details><summary>Can I join the waitlist for a specific size?</summary><p>Yes. Choose your usual size on the product page, then join the waitlist. Sizes are optional, so you can also join without one.</p></details>
    </div>
  </div>
</section>

<section class="sec tight">
  <div class="wrap">
    <div class="wl-card slim rv">
      <div class="wl-copy">
        <span class="eyebrow">Join the waitlist</span>
        <h2>Be first in line.</h2>
        <p class="lead">First looks, launch news and The Artist&rsquo;s Essentials, straight to your inbox.</p>
        {waitlist_form("cw")}
      </div>
    </div>
  </div>
</section>

</main>
''' + footer()
    return h

# ---------------------------------------------------------------- PRODUCT
def product():
    t = "The Signature Fit | SLAQS Originals"
    d = "Close-fitting utility leggings in black, designed for movement with considered storage and a removable utility belt. Join the waitlist."
    p = PRODUCTS["signature"]
    thumbs = "".join(f'<button type="button" class="gt{" on" if i == 0 else ""}" data-i="{i}" aria-label="Show image {i+1}: {a}"><img src="{s}" alt="" loading="lazy"></button>' for i, (s, a) in enumerate(zip(p["imgs"], p["alts"])))
    sizes = "".join(f'<button type="button" class="sz" aria-pressed="false">{s}</button>' for s in ["XS", "S", "M", "L", "XL", "2XL"])
    h = head(t, d, "product") + header("product")
    h += f'''<main id="main">

<section class="pdp-top">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><i>/</i><a href="collection.html">Collection</a><i>/</i><span>The Signature Fit</span></nav>
    <div class="pdp">
      <div class="gal">
        <div class="gmain"><img id="gimg" src="{p["imgs"][0]}" alt="{p["alts"][0]}" width="465" height="877" fetchpriority="high"><span class="badge">New in</span></div>
        <div class="gthumbs">{thumbs}</div>
        <p class="gnote">Concept imagery for illustration only.</p>
      </div>

      <div class="info" id="buy">
        <span class="eyebrow">SLAQS Originals</span>
        <h1>The Signature Fit</h1>
        <div class="pdp-rt"><span data-rt="signature"></span><a href="#reviews">Read reviews</a><span class="sep">|</span><a href="#write">Write a review</a></div>
        <div class="pdp-price"><b>{p["price"]}</b><span>Close-fitting utility leggings, black</span></div>
        <p class="desc">Designed for movement, with considered storage and a removable utility belt. Close-fitting utility leggings made for life behind the scenes.</p>

        <div class="opt" id="size">
          <div class="opt-h"><b>Size</b><span class="tbc">Placeholder sizes, final range to be confirmed</span></div>
          <div class="szrow" role="group" aria-label="Choose a size">{sizes}</div>
          <p class="hint">Not sure? See the <a href="#sizeguide">size guide</a> or <a href="#">ask the team</a>.</p>
        </div>
        <div class="opt"><div class="opt-h"><b>Colour</b></div><div class="szrow"><button type="button" class="sz sw" aria-pressed="true"><i></i>Black</button></div></div>

        <div class="buy">
          <div class="qty" aria-label="Quantity"><button type="button" aria-label="Decrease quantity" data-q="-1">&minus;</button><span data-qv>1</span><button type="button" aria-label="Increase quantity" data-q="1">+</button></div>
          <button type="button" class="btn btn-red btn-lg" data-wl>Join the waitlist</button>
        </div>
        <div class="wl-form" hidden>
          <form class="form" data-waitlist data-size novalidate>
            <div class="field"><input type="email" id="pp-email" name="email" placeholder="Email address" autocomplete="email" aria-label="Email address" required><button class="btn btn-ink" type="submit">Notify me</button></div>
            <label class="consent"><input type="checkbox" name="consent" required><span>I agree to receive launch news from SLAQS Originals and can unsubscribe at any time. <a href="#">Privacy policy</a></span></label>
            <div class="msg" role="alert" aria-live="polite"></div>
            <div class="ok" role="status"><b>You&rsquo;re on the list.</b><span data-okmsg>We&rsquo;ll be in touch about the Signature Fit.</span></div>
          </form>
        </div>
        <div class="infobox">Pre-launch. Sizes, delivery and returns are being finalised, so join the waitlist and we will tell you the moment it is available.</div>

        <ul class="ticks">
          <li>{ico('check')}Heavyweight stretch fabric with brushed interior</li>
          <li>{ico('check')}Neoprene-backed knee and pocket panels</li>
          <li>{ico('check')}Dedicated brush storage</li>
          <li>{ico('check')}Removable, modular utility belt</li>
        </ul>

        <div class="dcards" id="sizeguide">
          <details class="dcard"><summary><span class="fi sm">{ico('ruler')}</span><div><b>Size guide</b><small>To be confirmed</small></div></summary><p>The full size guide will be published once sizes are approved for launch.</p></details>
          <details class="dcard"><summary><span class="fi sm">{ico('care')}</span><div><b>Care</b><small>To be confirmed</small></div></summary><p>Care instructions will be added with the final product labelling.</p></details>
          <details class="dcard"><summary><span class="fi sm">{ico('truck')}</span><div><b>Delivery &amp; returns</b><small>To be confirmed</small></div></summary><p>Delivery and returns details will be confirmed before checkout opens.</p></details>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="sec tint" id="details">
  <div class="wrap split">
    <div class="rv">
      <span class="eyebrow">Beauty in the details</span>
      <h2>Function meets fashion.</h2>
      <p class="lead">Every detail is there for a reason: from the woven label to the pocket panels that keep the tools of the trade close.</p>
      <ul class="chips">
        <li><i></i>Heavyweight stretch fabric with brushed interior</li>
        <li><i></i>Neoprene-backed knee and pocket panels</li>
        <li><i></i>Dedicated brush storage</li>
        <li><i></i>Modular belt</li>
      </ul>
    </div>
    <div class="photo rv"><img src="img/details.jpg" alt="Close-up details of the Signature Fit" width="1077" height="952" loading="lazy"></div>
  </div>
</section>

<section class="sec" id="reviews" data-reviews="signature">
  <div class="wrap">
    <div class="sec-head rv"><span class="eyebrow">Ratings &amp; reviews</span><h2>Customer reviews</h2></div>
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
          <div class="row2"><input type="text" name="n" placeholder="Your name" aria-label="Your name" maxlength="40"><input type="text" name="t" placeholder="Review title" aria-label="Review title" maxlength="80"></div>
          <textarea name="b" rows="4" placeholder="How do they fit, move and store your kit?" aria-label="Your review" maxlength="800"></textarea>
          <button class="btn btn-ink" type="submit">Submit review</button>
          <div class="msg" role="alert" aria-live="polite"></div>
          <div class="rev-ok" role="status" hidden>Thank you. Your review has been added.</div>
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

<section class="sec tint">
  <div class="wrap">
    <div class="sec-head rv"><span class="eyebrow">Complete the look</span><h2>You may also like</h2></div>
    <div class="pgrid4 rv">
      {pcard("flare", idx=0)}
      {pcard("brush", idx=1)}
      {pcard("bag", idx=2)}
      {pcard("roll", idx=3)}
    </div>
  </div>
</section>

</main>
<div class="sticky-bar" id="sticky"><div class="wrap"><b>The Signature Fit, {p["price"]}</b><a class="btn btn-red" href="#buy" data-jump>Join the waitlist</a></div></div>
''' + footer()
    return h

# ---------------------------------------------------------------- JS
def build_js():
    parts = []
    for f in ["base.js", "rate.js", "search.js", "pcards.js", "shop.js"]:
        parts.append(open(os.path.join(ROOT, "js_src", f), encoding="utf-8").read())
    return "(function(){\n  var d=document;\n  var SEED=" + json.dumps(SEED) + ";\n" + "\n".join(parts) + "\n})();\n"

FAV = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="16" fill="#2a0d14"/><text x="32" y="43" text-anchor="middle" font-family="Georgia,serif" font-style="italic" font-weight="700" font-size="38" fill="#fff">S</text><rect x="14" y="50" width="36" height="3.5" rx="1.7" fill="#e8212f"/></svg>'''

def w(path, s):
    with open(os.path.join(ROOT, path), 'w', encoding='utf-8') as f:
        f.write(s)

if __name__ == '__main__':
    w('index.html', home())
    w('collection.html', collection())
    w('product.html', product())
    w('js/main.js', build_js())
    w('img/favicon.svg', FAV)
    print('built')
