"""Builds the Mangaroa v5 mock-up pages from Figma copy (Dec 2026).
Run from the repo root:  python3 build/build.py
Copy is word for word from the Figma page frames. Shared header, footer and
sections live here so every page carries the same nav and sitemap footer.
"""
import html, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape

def img(h):
    fallback = {"23eb383e5e": "images/event-home-garden.jpg", "b31e0571b7": "images/event-foraging.jpg",
                "632ec78133": "images/village-2.jpg", "c5e2d34d36": "images/village-3.jpg"}
    return fallback.get(h, f"images/p/{h}.jpg")

# ---------- Links ----------
PAGES = {
    "home": "index.html", "purpose": "purpose.html", "farm": "farm.html", "learn": "learn.html",
    "life": "life.html", "visit": "visit-us.html", "tours": "visit-us.html#tours", "stay": "stay.html", "book": "book-your-event.html",
    "volunteer": "volunteer.html", "meat": "order-meat.html", "stories": "stories.html", "contact": "contact.html",
}
EXPLORE = [("Visit us", "visit", "Hours, directions and the Farm Loop"),
           ("Tours", "tours", "Garden tours and private group visits"),
           ("Stay with us", "stay", "Woodcote Lodge and retreat stays"),
           ("Book venue", "book", "Weddings, workshops and venue hire"),
           ("Volunteer", "volunteer", "Planting days and Mahi Exchange"),
           ("Order meat online", "meat", "Beef and lamb, pickup or delivery"),
           ("Stories", "stories", "News and recipes from the valley")]

# Button and link labels -> page. Anything not listed stays "#".
LINKS = {
    "Our impact": "purpose.html#impact", "See our impact": "purpose.html#impact", "Meet the people": "purpose.html#people",
    "Our story": "purpose.html#about", "Order online": "order-meat.html", "Visit the Farm Shop": "visit-us.html",
    "Pick your own": "farm.html#pick-your-own", "Farm Shop hours": "visit-us.html", "Plan your visit": "visit-us.html",
    "About our meat": "order-meat.html", "Plant with us": "volunteer.html", "Join a trap line": "volunteer.html",
    "Riparian planting": "farm.html#water", "Get involved": "volunteer.html", "Get involved →": "volunteer.html",
    "Find a workshop": "learn.html#workshops", "Meet Earth School": "learn.html#earth-school",
    "Visit Earth School": "https://earthschool.nz", "Visit earthschool.nz ↗": "https://earthschool.nz",
    "Plan a stay": "stay.html", "Join the Mahi Exchange": "volunteer.html#mahi-exchange", "Apply": "volunteer.html#mahi-exchange",
    "Life at Mangaroa": "life.html", "Get directions": "https://maps.google.com/?q=98+Whitemans+Valley+Road+Upper+Hutt",
    "Get directions ↗": "https://maps.google.com/?q=98+Whitemans+Valley+Road+Upper+Hutt", "What's on": "visit-us.html#whats-on",
    "Private tours": "visit-us.html#tours", "Book now": "stay.html", "See our stays": "stay.html",
    "Book a stay →": "stay.html", "Host your event →": "book-your-event.html", "Email us": "mailto:welcome@mangaroa.org",
    "Email us →": "mailto:welcome@mangaroa.org", "Call, text or WhatsApp": "tel:+64273694758",
    "Contact us →": "contact.html", "Enquire now": "contact.html", "Read the latest": "stories.html",
    "Get the newsletter": "#newsletter", "Join the community": "#newsletter", "Read all stories": "stories.html",
    "See all events →": "https://events.mangaroa.org/", "Shop meat ↗": "https://mangaroa.org/collections/meat",
    "Mangaroa on Ma Earth ↗": "https://maearth.nz", "What is Ma Earth? ↗": "https://maearth.nz",
    "Follow on Ma Earth ↗": "https://maearth.nz", "See all projects on Ma Earth →": "https://maearth.nz",
    "Visit Biome Trust ↗": "https://biometrust.org", "Biome Trust ↗": "https://biometrust.org",
    "Instagram ↗": "https://www.instagram.com/mangaroafarms/", "Facebook ↗": "https://www.facebook.com/mangaroafarms",
    "Apply to volunteer": "contact.html", "Upcoming volunteer days": "volunteer.html#volunteer-days",
    "Pickup & delivery": "order-meat.html#range", "See shop hours →": "visit-us.html",
}
def href(label):
    return LINKS.get(label, "#")

def ext(u):
    return ' target="_blank" rel="noopener"' if u.startswith("http") else ""

def a(label, cls):
    u = href(label)
    return f'<a href="{E(u)}" class="{cls}"{ext(u)}>{E(label)}</a>'

# ---------- Shared chrome ----------
def header(active):
    nav = []
    for key, label in [("purpose", "Purpose"), ("farm", "Farm"), ("learn", "Learn"), ("life", "Life")]:
        cur = ' aria-current="page"' if key == active else ""
        nav.append(f'<a href="{PAGES[key]}"{cur}>{label}</a>')
    ex_active = active in [k for _, k, _ in EXPLORE]
    items = "".join(
        f'<a href="{PAGES[k]}"{" aria-current=\"page\"" if k == active else ""}>{E(t)}</a>'
        for t, k, d in EXPLORE)
    explore = f'''<div class="nav__drop{" is-current" if ex_active else ""}">
          <button type="button" class="nav__drop-btn btn btn--green" aria-expanded="false" aria-controls="explore-menu">Explore <svg class="chev" width="12" height="8" viewBox="0 0 12 8" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M1 1.5 6 6.5 11 1.5"/></svg></button>
          <div class="nav__drop-menu" id="explore-menu">{items}</div>
        </div>'''
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="announce"><span class="announce__text">Pick Your Own is now open seven days a week during shop hours</span><a href="https://visit.mangaroa.org" class="announce__btn" target="_blank" rel="noopener">Visit us</a></div>
  <div class="nav">
    <div class="wrap nav__inner">
      <a href="index.html" class="nav__logo"><img src="images/mangaroa-logo.png" alt="Mangaroa Farms home" width="152" height="66"></a>
      <button class="nav__toggle" type="button" aria-expanded="false" aria-controls="primary-nav" aria-label="Open menu"><span></span><span></span><span></span></button>
      <nav class="nav__links" id="primary-nav" aria-label="Main">
        {"".join(nav)}
      </nav>
      <div class="nav__actions">
        <a href="#" class="nav__search" aria-label="Search"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><line x1="16.5" y1="16.5" x2="21" y2="21"/></svg></a>
        {explore}
      </div>
    </div>
  </div>
</header>'''

FOOTER_COLS = [
    ("PURPOSE", [("About us", "purpose.html#about"), ("People", "purpose.html#people"), ("Impact", "purpose.html#impact"),
                 ("Biome Trust ↗", "https://biometrust.org"), ("Ma Earth projects ↗", "https://maearth.nz")]),
    ("FARM", [("Market garden", "farm.html#market-garden"), ("Farm", "farm.html"), ("Reforestation", "farm.html#reforestation"),
              ("Predator Free", "farm.html#predator-free"), ("MRV", "farm.html#mrv"), ("Water", "farm.html#water"), ("Volunteer", "volunteer.html")]),
    ("LEARN", [("Earth School", "learn.html#earth-school"), ("Education workshops", "learn.html#workshops"),
               ("Education blog", "learn.html#blog"), ("Worldschool", "learn.html#worldschool")]),
    ("LIFE", [("Life in the valley", "life.html"), ("Network of organisations", "life.html#network"),
              ("Things to do", "life.html#things-to-do"), ("Volunteer", "volunteer.html")]),
    ("EXPLORE", [("Visit us", "visit-us.html"), ("Stay with us", "stay.html"), ("Book your event", "book-your-event.html"),
                 ("Volunteer", "volunteer.html"), ("Order meat online", "order-meat.html"), ("Stories", "stories.html"), ("Contact", "contact.html")]),
]

def footer():
    cols = "".join(
        f'<div><p class="footer__h">{h}</p><ul>' + "".join(f'<li><a href="{u}"{ext(u)}>{E(t)}</a></li>' for t, u in ls) + "</ul></div>"
        for h, ls in FOOTER_COLS)
    return f'''<footer class="footer">
  <div class="wrap">
    <div class="footer__top">
      <div class="footer__left">
        <img src="images/mangaroa-logo-footer.png" alt="Mangaroa Farms" width="180" height="78" loading="lazy">
        <div class="footer__news">
          <p class="footer__news-title">Subscribe to our newsletter</p>
          <form class="footer__form" data-mock-form>
            <label class="sr-only" for="ft-email">Your email</label>
            <input id="ft-email" type="email" placeholder="Your email" autocomplete="email">
            <button type="submit">Subscribe</button>
          </form>
          <div class="footer__socials">
            <a href="https://www.instagram.com/mangaroafarms/" target="_blank" rel="noopener" aria-label="Instagram"><svg width="18" height="18" viewBox="0 0 18 18" fill="none" aria-hidden="true"><rect x="2" y="2" width="14" height="14" rx="4" stroke="#fff" stroke-width="1.35"/><circle cx="9" cy="9" r="3" stroke="#fff" stroke-width="1.35"/><circle cx="13.2" cy="4.8" r=".7" fill="#fff"/></svg></a>
            <a href="https://www.facebook.com/mangaroafarms" target="_blank" rel="noopener" aria-label="Facebook"><svg width="18" height="18" viewBox="0 0 18 18" fill="none" aria-hidden="true"><path d="M12 3h-1.8A2.7 2.7 0 0 0 7.5 5.7V8H5.6v2.4h1.9V16h2.4v-5.6h1.9L12.2 8H9.9V6.1c0-.4.3-.7.7-.7H12z" stroke="#fff" stroke-width="1.35" stroke-linejoin="round"/></svg></a>
            <a href="#" aria-label="LinkedIn"><svg width="18" height="18" viewBox="0 0 18 18" fill="none" aria-hidden="true"><rect x="2" y="2" width="14" height="14" rx="2.5" stroke="#fff" stroke-width="1.35"/><path d="M6 8v5M6 5.6v.1M9 13V8m0 2.4c0-1.4 1-2.4 2-2.4s1.8.7 1.8 2V13" stroke="#fff" stroke-width="1.35" stroke-linecap="round"/></svg></a>
          </div>
        </div>
        <p class="footer__contact">98 Whitemans Valley Road<br>Whitemans Valley, Upper Hutt 5371<br>Te Awa Kairangi<br>welcome@mangaroa.org · 027 369 4758</p>
        <div class="footer__hours">
          <p class="footer__h">SHOP HOURS</p>
          <p>Mon–Fri 11am–5pm · Sat 9am–5pm<br>Sun 10am–5pm · Honesty fridge 24/7</p>
        </div>
      </div>
      <div class="footer__cols footer__cols--5">{cols}</div>
    </div>
    <div class="footer__bottom">
      <div>
        <p class="footer__legal">© 2026 Mangaroa Farms <a href="#">Privacy Policy</a> <a href="#">Terms</a></p>
        <p class="footer__owned">Mangaroa Farms Ltd is a charitable company owned by Biome Trust Aotearoa.</p>
      </div>
      <p class="footer__owned">Ka ora te whenua, ka ora te tangata.</p>
    </div>
  </div>
</footer>'''

# Standard estate signup — embeds.mangaroa.org/newsletter.js (crm relay + Klaviyo + Turnstile).
# Fallback link stays visible until the embed renders (same SEO-hardened pattern as the live estate).
NEWSLETTER = '''<section class="newsletter newsletter--embed" id="newsletter">
  <div class="wrap">
    <div id="mf-newsletter-root" style="min-height:300px"><a href="https://mangaroa.org/newsletter">Subscribe to the Mangaroa Farms newsletter</a></div>
  </div>
  <script src="https://embeds.mangaroa.org/newsletter.js" defer></script>
</section>'''

def page(key, title, body):
    return f'''<!DOCTYPE html>
<html lang="en-NZ">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{E(title)} · Mangaroa Farms wireframe v5</title>
<link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>🌻</text></svg>">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Jost:wght@600;700&family=Source+Serif+4:ital,wght@1,400&family=Tiro+Devanagari+Marathi&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css?v=21">
</head>
<body>

{header(key)}

<main id="main">
{body}
{NEWSLETTER}
</main>

{footer()}

<div class="wf-tag" aria-hidden="true">Wireframe mock-up</div>
<script src="main.js?v=21" defer></script>
</body>
</html>
'''

# ---------- Sections ----------
def btns(labels, primary_first=False):
    out = []
    for i, l in enumerate(labels):
        cls = "btn btn--green" if (primary_first and i == 0) else "btn btn--outline"
        out.append(a(l, cls))
    return f'<div class="btn-row">{"".join(out)}</div>' if out else ""

def hero(h, title, lede, b1=None, b2=None):
    bs = "".join(a(l, c) for l, c in [(b1, "btn btn--white"), (b2, "btn btn--outline-light")] if l)
    return f'''<section class="phero">
  <img class="phero__img" src="{img(h)}" alt="" fetchpriority="high">
  <div class="phero__shade"></div>
  <div class="wrap phero__content">
    <h1 class="phero__title">{E(title)}</h1>
    <p class="phero__lede">{E(lede)}</p>
    <div class="hero__ctas">{bs}</div>
  </div>
</section>'''

def split(side, h, title, body, buttons=(), eyebrow=None, sid=None, alt=""):
    t = E(title).replace("\n", "<br>")
    eb = f'<p class="eyebrow eyebrow--green">{E(eyebrow)}</p>' if eyebrow else ""
    im = f'<div class="split__img"><img src="{img(h)}" alt="{E(alt)}" loading="lazy"></div>'
    tx = f'''<div class="split__text">
    {eb}<h2 class="h-section">{t}</h2>
    <p class="body-lg">{E(body)}</p>
    {btns(buttons, primary_first=len(buttons) > 1)}
  </div>'''
    idattr = f' id="{sid}"' if sid else ""
    inner = im + tx if side == "L" else tx + im
    return f'<section class="split split--img-{"left" if side == "L" else "right"}"{idattr}>\n  {inner}\n</section>'

def cards(title, items, sid=None, bg="#fff", plain=True):
    """3.5 visible, full bleed right, cream 4:5 cards, underlined arrow links."""
    cs = []
    for it in items:
        h, t, b = it[0], it[1], it[2]
        link = it[3] if len(it) > 3 else None
        l = ""
        if plain:
            u = href(link) if link in LINKS else (link if link and (link.startswith(("http", "#")) or ".html" in link) else "#")
            arrow = "↗" if u.startswith("http") else "→"
            cs.append(f'''<article class="card35">
      <a href="{E(u)}" class="card35__img"{ext(u)}><img src="{img(h)}" alt="" loading="lazy"></a>
      <div class="card35__body"><h3><a href="{E(u)}"{ext(u)}>{E(t)} <span aria-hidden="true">{arrow}</span></a></h3><p>{E(b)}</p></div>
    </article>''')
            continue
        if link:
            u = href(link) if link in LINKS else "#"
            lab = link if link.endswith(("→", "↗")) else link + " →"
            l = f'<a href="{E(u)}" class="card35__link"{ext(u)}>{E(lab)}</a>'
        cs.append(f'''<article class="card35">
      <div class="card35__img"><img src="{img(h)}" alt="" loading="lazy"></div>
      <div class="card35__body"><h3>{E(t)}</h3><p>{E(b)}</p>{l}</div>
    </article>''')
    idattr = f' id="{sid}"' if sid else ""
    cls = "crow crow--plain" if plain else "crow"
    return f'''<section class="{cls}"{idattr} style="background:{bg}">
  <div class="wrap"><h2 class="h-section">{E(title)}</h2></div>
  <div class="crow__row" tabindex="0" aria-label="{E(title)}, scroll sideways for more">
    {"".join(cs)}
  </div>
</section>'''

EVENTS = {
    "home-garden": ("23eb383e5e", "DEC – FEB · 3 SATURDAYS", "Home Garden Workshop Series", "Grow your own kai through the peak of the season with our garden team.", "https://events.mangaroa.org/home-garden-series"),
    "yoga": ("f73e280ba0", "WED 16 DEC · 6PM", "Hatha Yoga & Meditation", "A gentle, grounding practice to calm the mind. Free, koha welcome.", "https://store.mangaroa.org/products/hatha-yoga-meditation-wed-16th-december"),
    "breath": ("e55fb74d2b", "THU 17 DEC · 6PM", "Somatic Breathwork Journey", "Join Amy Webber for a journey into your breath.", "https://store.mangaroa.org/products/somatic-breathwork-journey-thu-17th-december"),
    "soil": ("b8128ed35a", "WED 6 JAN · 10AM", "Family Soil & Worm Exploration", "Growing Together: a morning in the soil for the whole family.", "https://store.mangaroa.org/products/growing-together-family-soil-and-worm-exploration-wed-6th-january"),
    "disc": ("d376e3f398", "TUE 12 JAN · 10AM", "Family Disc Golf", "A family-friendly morning learning to play disc golf.", "https://store.mangaroa.org/products/family-disc-golf-tue-12th-january"),
    "forage": ("b31e0571b7", "TUE 19 JAN · 10AM", "Family Foraging", "A guided walk along our Fruit & Forage Trail.", "https://store.mangaroa.org/products/guided-fruit-forage-trail-family-foraging-tue-19th-january"),
    "harvest": ("bf36b4e440", "SAT 10 APR · 10AM–3PM", "Harvest Festival", "Our autumn celebration of local kai. Free entry.", "https://store.mangaroa.org/products/mangaroa-harvest-festival-2027-sat-10th-april"),
}
ALL_EVENTS = ["home-garden", "yoga", "breath", "soil", "disc", "forage", "harvest"]

def events(title, keys=ALL_EVENTS, sid=None):
    cs = "".join(f'''<article class="ecard">
        <img src="{img(EVENTS[k][0])}" alt="" loading="lazy">
        <div class="ecard__text"><p class="ecard__date">{E(EVENTS[k][1])}</p><h3>{E(EVENTS[k][2])}</h3><p>{E(EVENTS[k][3])}</p>
        <a href="{EVENTS[k][4]}" class="btn btn--outline" target="_blank" rel="noopener">Register</a></div>
      </article>''' for k in keys)
    idattr = f' id="{sid}"' if sid else ""
    return f'''<section class="events"{idattr}>
  <div class="wrap head-row"><h2 class="h-section">{E(title)}</h2><a href="https://events.mangaroa.org/" class="link-underline" target="_blank" rel="noopener">See all events →</a></div>
  <div class="marquee" data-marquee data-speed="40" data-drag aria-label="{E(title)}, drag or swipe to see more"><div class="marquee__track">{cs}</div></div>
</section>'''

STORIES = {
    "loop": ("ad44ab17d0", "Why our Farm Loop is becoming edible", "How a walking track around the farm is turning into fruit trees, nut trees and food to pick.", "4 min read"),
    "trap": ("83fdd2b08e", "Building Trap Lines, Building Community", "Neighbours, volunteers and Pest Free Upper Hutt on what it takes to keep the bush safe.", "5 min read"),
    "risotto": ("6b23f0ec4d", "Recipe: Creamy kale and leek risotto", "A simple winter risotto using greens straight from the market garden.", "3 min read"),
    "impact": ("9e76330b2c", "Our first impact report is out", "What we tried, what we measured and what we still can’t answer, from our first full year.", "6 min read"),
    "garden": ("23eb383e5e", "Inside the Home Garden Workshop Series", "Three Saturdays with our garden team, learning to grow kai at home through summer.", "4 min read"),
}

def stories(title, keys, sid=None):
    cs = "".join(f'''<article class="scard">
        <img src="{img(STORIES[k][0])}" alt="" loading="lazy">
        <div class="scard__text"><h3>{E(STORIES[k][1])}</h3><p>{E(STORIES[k][2])}</p>
          <div class="tags"><span>Placeholder date</span><span>{STORIES[k][3]}</span></div>
          <a href="#" class="link-underline">Read the story →</a></div>
      </article>''' for k in keys)
    idattr = f' id="{sid}"' if sid else ""
    return f'''<section class="stories"{idattr}>
  <div class="wrap stories__head"><h2 class="h-section h-56">{E(title)}</h2><a href="stories.html" class="link-underline">Read all stories</a></div>
  <div class="marquee" data-marquee data-speed="40" data-drag aria-label="Stories, drag or swipe to see more"><div class="marquee__track">{cs}</div></div>
</section>'''

IMPACT = '''<section class="impact" id="impact">
  <h2 class="h-section">Our impact so far</h2>
  <div class="impact__stats">
    <div class="stat"><p class="stat__num" data-count="8546">8,546</p><p>native trees planted in the year to March 2026</p></div>
    <div class="stat"><p class="stat__num" data-count="1410">1,410</p><p>invasive animals removed from the whenua since 2019</p></div>
    <div class="stat"><p class="stat__num" data-count="10067">10,067</p><p>people through the gate at events and workshops since April 2024</p></div>
    <div class="stat"><p class="stat__num" data-count="263" data-suffix=" kg">263 kg</p><p>of surplus kai donated to Ōrongomai Marae since April 2025</p></div>
  </div>
  <a href="#" class="btn btn--outline-cream">See our impact</a>
</section>'''

TICKER = '''<div class="ticker marquee" data-marquee data-speed="40" aria-label="Themes">
  <div class="marquee__track">
    <span>TREE PLANTING</span><i>•</i><span>PREDATOR CONTROL</span><i>•</i><span>YOGA</span><i>•</i><span>BREATHWORK</span><i>•</i><span>ORGANIC PRINCIPLES</span><i>•</i><span>DEFERRED GRAZING</span><i>•</i><span>SOIL HEALTH</span><i>•</i><span>MARKET GARDENING</span><i>•</i><span>PERMACULTURE</span><i>•</i><span>FORAGING</span><i>•</i><span>SEED SAVING</span><i>•</i><span>FERMENTATION</span><i>•</i>
  </div>
</div>'''

FAQ = '''<section class="faq">
  <div class="wrap faq__inner">
    <div class="faq__left">
      <h2 class="h-section h-56">Common questions</h2>
      <p class="body-lg">Email welcome@mangaroa.org for more information.</p>
      <a href="contact.html" class="link-underline link-underline--bold">Contact us →</a>
    </div>
    <div class="faq__list">
      <div class="qa is-open"><h3><button type="button" aria-expanded="true">Where is Mangaroa Farms?<span aria-hidden="true"></span></button></h3><div class="qa__a"><p>In Upper Hutt, about 40 minutes from Wellington. The Farm Shop / Kete Kai is at 98 Whitemans Valley Road.</p></div></div>
      <div class="qa"><h3><button type="button" aria-expanded="false">When is the Farm Shop open?<span aria-hidden="true"></span></button></h3><div class="qa__a"></div></div>
      <div class="qa"><h3><button type="button" aria-expanded="false">Is Mangaroa Farms a charity?<span aria-hidden="true"></span></button></h3><div class="qa__a"></div></div>
      <div class="qa"><h3><button type="button" aria-expanded="false">Can I buy your meat online?<span aria-hidden="true"></span></button></h3><div class="qa__a"></div></div>
      <div class="qa"><h3><button type="button" aria-expanded="false">Can I pick my own veges?<span aria-hidden="true"></span></button></h3><div class="qa__a"></div></div>
      <div class="qa"><h3><button type="button" aria-expanded="false">Are your vegetables organic?<span aria-hidden="true"></span></button></h3><div class="qa__a"></div></div>
      <div class="qa"><h3><button type="button" aria-expanded="false">Can my child join Earth School?<span aria-hidden="true"></span></button></h3><div class="qa__a"></div></div>
    </div>
  </div>
</section>'''

def village(imgs):
    strip = "".join(f'<img src="{img(h)}" alt="" loading="lazy">' for h in imgs)
    return f'''<section class="village">
  <div class="village__strip marquee" data-marquee data-speed="30" data-drag aria-label="Photos of life at Mangaroa"><div class="marquee__track">{strip}</div></div>
  <div class="wrap village__body">
    <div class="village__text">
      <p class="eyebrow eyebrow--gold">Live in Mangaroa</p>
      <h2 class="h-section h-56">Our village is growing</h2>
      <p class="body-lg">As our community expands, there are more opportunities to call Mangaroa home. Come and see what life is like for the families, growers and makers who already live here.</p>
    </div>
  </div>
</section>'''

def fullwidth(h, title, body, buttons, sid=None):
    idattr = f' id="{sid}"' if sid else ""
    bs = "".join(a(l, c) for l, c in zip(buttons, ["btn btn--white", "btn btn--outline-light"]))
    return f'''<section class="fullband"{idattr}>
  <img src="{img(h)}" alt="" loading="lazy"><div class="fullband__shade"></div>
  <div class="fullband__text"><h2 class="h-section">{E(title)}</h2><p class="body-lg">{E(body)}</p><div class="hero__ctas">{bs}</div></div>
</section>'''

# ---------- Pages ----------
PEOPLE = [("1b564a2eef", "Chris Upton"), ("f2ef2bdd0e", "Murray Pilcher"), ("6df33b7dc9", "Cam Dixon"), ("87727e9ca9", "Sarah Quinlan"),
          ("5e0f4d6ea7", "Tyler Langerveld"), ("3ed637e475", "Billy Lewis"), ("032c84546b", "Raelene Millar"), ("53a861c62b", "Halina Horn"),
          ("ba82ee48c9", "Zebulon Horrell"), ("52d8b5de9f", "Kari Shadwell"), ("5528f80cb5", "Graedon Parker"), ("e31c1f1392", "Kathleen Kirton"),
          ("351f10ea88", "Casey McNeil"), ("a3629a0ae8", "Carlos Reigel"), ("1b4b7fb9d2", "Brooke Millar"), ("c7c09825e7", "Miki Coulston"),
          ("6e14f21518", "Jake Coulston"), ("cf825fd0e8", "Diana Dixon"), ("7030f05a30", "Melanie Morris"), ("21d2d17853", "Natalie Keenan"),
          ("b54763fdde", "Jan Hania"), ("4d130b3254", "Dani Van Niekirk")]
MONAHAN = [("f69e95610f", "Matthew Monahan"), ("185eceb449", "Brian Monahan"), ("581730afaa", "Catlin Powers"), ("78891fb921", "Neci Monahan")]

def person(h, n):
    src = img(h)
    if not os.path.exists(os.path.join(ROOT, src)):
        return f'<li class="person"><span class="person__ph" aria-hidden="true"></span><span>{E(n)}</span></li>'
    return f'<li class="person"><img src="{src}" alt="" loading="lazy"><span>{E(n)}</span></li>'

def people():
    return f'''<section class="people" id="people">
  <div class="wrap">
    <h2 class="h-section">Our people</h2>
    <p class="body-lg people__intro">Cultivating an eco-cultural landscape with a wide range of projects, people and skills keeps our approach diverse, and our feet grounded in the soil. Here’s some of our community contributing to the mission.</p>
    <ul class="people__grid">{"".join(person(*p) for p in PEOPLE)}</ul>
    <p class="people__gift">Mangaroa Farms was established through a gift from the Monahan family in 2018.</p>
    <ul class="people__grid">{"".join(person(*p) for p in MONAHAN)}</ul>
  </div>
</section>'''

def projects():
    P = [("4756d3cde4", "Native Forest Regeneration in Te Awa Kairangi"), ("6f27faf9cc", "Riparian River Planting: Restoring the Mangaroa River Corridor"),
         ("76aa955aff", "Predator Free Mangaroa"), ("7ac946ca21", "Fruit & Forage Walking Trail"),
         ("3dc7470854", "Permaculture Orchard at Mangaroa Farms"), ("db008feaaf", "Community Food Hub: Pick Your Own at Mangaroa Farms")]
    cs = "".join(f'''<article class="pcard"><img src="{img(h)}" alt="" loading="lazy"><div class="pcard__body"><p class="eyebrow eyebrow--green">Ma Earth project</p><h3>{E(t)}</h3><a href="https://maearth.nz" target="_blank" rel="noopener" class="link-underline">Follow the project →</a></div></article>''' for h, t in P)
    return f'''<section class="stories projects">
  <div class="wrap head-row">
    <div><p class="eyebrow eyebrow--green">Our impact areas</p><h2 class="h-section">Explore our impact projects</h2>
    <p class="body-lg" style="max-width:640px;margin-top:16px">We share how each project is going on Ma Earth, where you can follow along and back the work directly.</p></div>
    <a href="https://maearth.nz" target="_blank" rel="noopener" class="link-underline">See all projects on Ma Earth →</a>
  </div>
  <div class="marquee" data-marquee data-speed="40" data-drag aria-label="Ma Earth projects"><div class="marquee__track">{cs}</div></div>
</section>'''

def logos():
    names = ["Biome Trust", "Ma Earth", "Earth School Aotearoa", "Pest Free Upper Hutt", "Ōrongomai Marae", "[+ more]"]
    return f'''<section class="logos" id="network">
  <h2 class="h-section">Working alongside</h2>
  <ul class="logos__row">{"".join(f"<li>{E(n)}</li>" for n in names)}</ul>
  <p class="logos__note">[Grey wordmarks are stand-ins. Billy to confirm the organisations and send logo files.]</p>
</section>'''

BUILD = {}

BUILD["purpose"] = ("Purpose", [
    hero("6c79a0aaa8", "Why we're here", "Mangaroa Farms looks after 1,222 hectares of pasture, forest, gardens and river flats in Upper Hutt. We're working out how this land can hold healthy soil, native forest and good food again.", "Our impact", "Meet the people"),
    split("L", "01f1d679b2", "A living laboratory of regenerative farming", "Mangaroa Farms is a community food hub and resilience education centre in Te Awa Kairangi, Upper Hutt, turning dairy and pine into regenerative agriculture and native forest. It was established through a gift from the Monahan family in 2018.", ["Our story"], "About us", sid="about"),
    cards("Our focus", [
        ("2c0a65bdda", "Community events & experiences", "Events, workshops and volunteer days that share our team’s knowledge, build connection to food systems and get native trees in the ground."),
        ("a9e35ff556", "A resilient community food hub", "Our market garden team grows a weekly range of fresh produce with organic principles, to order online or pick up at the honesty fridge."),
        ("ebe963b161", "Forest & river conservation", "The Mangaroa River is the lifeblood of the project. The farm backs onto 500+ acres of native old growth forest, beside 700+ acres of pine to become native forest."),
        ("474f97fcc6", "Regenerative grazing & soil health", "Pasture-raised cows and sheep feed the soil and its mycelium network, and stress-free cattle give our community nutrient-dense kai.")]),
    IMPACT, TICKER, people(),
    split("L", "9e76330b2c", "Part of Biome Trust", "Mangaroa Farms is a registered nonprofit company and proud to be part of Biome Trust. [One line on what Biome Trust does. Copy from Billy.]", ["Visit Biome Trust ↗", "Biome Trust ↗"], "Biome Trust"),
    split("R", "6c79a0aaa8", "Follow our projects on Ma Earth", "We share how each project is going on Ma Earth, where you can follow along and back the work directly.", ["Mangaroa on Ma Earth ↗", "What is Ma Earth? ↗"], "Ma Earth"),
    projects(),
])

BUILD["farm"] = ("The farm", [
    hero("6f27faf9cc", "The farm", "Pasture, forest, gardens and river flats across 1,222 hectares in the Mangaroa valley. Here is how we farm it, what we grow and what we raise.", "Order online", "Visit the Farm Shop"),
    split("R", "3dc7470854", "Market\ngarden", "Organically grown produce from the market garden goes straight to the Farm Shop / Kete Kai. When the garden grows more than the shop can sell, vegetables go to Ōrongomai Marae. [What we grow and how. Copy from Billy.]", ["Pick your own", "What's in season"], sid="market-garden"),
    split("L", "b68ef4b407", "Fill a crate for $20", "Any day the Farm Shop is open, grab a crate and pick your own veges straight from the market garden. Bring the family.", ["Pick your own", "Farm Shop hours"], "Pick your own", sid="pick-your-own"),
    split("R", "4ce657c669", "From the garden to the shelf", "Fresh produce from the market garden, meat from the farm and goods from 101 local suppliers. The honesty fridge is open 24/7.", ["Plan your visit"], "Farm Shop · Kete Kai"),
    TICKER,
    split("L", "4756d3cde4", "Farming with the land, not against it", "Deferred grazing, organic principles, tree planting and predator control, all aimed at healthier soil. [More on our farming techniques and what we measure. Copy from Billy.]", ["See our impact"], "Land & regeneration"),
    split("R", "eff2779965", "Pasture to plate", "Regenerative beef and lamb, raised on our pastures in Whitemans Valley. Order online for pickup from the Farm Shop or delivery to your door.", ["Order online", "About our meat"], "Order online"),
    split("L", "6c79a0aaa8", "Reforestation", "8,546 native trees planted in the year to March 2026, along the river, across old pasture and into the pine. [Where we plant next. Copy from Billy.]", ["Plant with us", "Follow on Ma Earth ↗"], sid="reforestation"),
    fullwidth("76aa955aff", "Predator Free Mangaroa", "Since 2019 we've removed 1,410 invasive animals from the whenua, alongside neighbours, volunteers and Pest Free Upper Hutt, so native birds and seedlings have room to return.", ["Follow on Ma Earth ↗", "Join a trap line"], sid="predator-free"),
    split("L", "4756d3cde4", "Measuring what changes", "[How we measure, report and verify change on the land: soil, biodiversity, water and carbon. Copy from Billy.]", ["See our impact"], "MRV · Measurement, reporting & verification", sid="mrv"),
    split("R", "6f27faf9cc", "The Mangaroa River", "The Mangaroa River is the lifeblood of our regeneration project, giving life to the forests, the birds and the aquatic life. [Riparian planting and water testing. Copy from Billy.]", ["Riparian planting", "See our impact"], "Water", sid="water"),
    split("L", "9e76330b2c", "Join the regeneration", "We regularly run volunteer days, from tree planting to weeding and garden work. Check out the ways you can get involved.", ["Get involved", "Join the community"]),
])

BUILD["learn"] = ("Learn", [
    hero("01f1d679b2", "Learn on the land", "The farm is the classroom. Tamariki learn outdoors with Earth School Aotearoa. Adults come for foraging, fermenting, pruning and time in the garden. You don't need to know anything before you arrive.", "Find a workshop", "Meet Earth School"),
    split("R", "46de15f631", "Learn on\nthe farm", "Through children’s weekly programmes, worldschooling stays and practical land-based courses for young people and adults, we connect learning with the living world.", ["Visit Earth School", "Explore Programs"], sid="earth-school"),
    split("L", "528e0a1a4c", "A living classroom", "Children aged about 5–12 learn through hands-on exploration, movement, storytelling and creative practice, outdoors and in the schoolhouse. One-day-a-week and seasonal programmes sit alongside homeschooling or mainstream school.", ["Visit earthschool.nz ↗"], "Earth School Aotearoa"),
    cards("Why Earth School is at Mangaroa", [
        ("8bbae2e0bc", "Real-world learning", "Learning grounded in real ecological processes on a working farm."),
        ("dc9810ac8b", "Respect for food, land & labour", "Children see where food comes from and the work it takes to grow it."),
        ("1cf4bfaa27", "Across generations", "Relationships across generations and roles on the farm."),
        ("9e76330b2c", "Shared stewardship", "Modelling shared stewardship and responsibility for the land.")]),
    events("Education workshops", ["home-garden", "soil", "forage"], sid="workshops"),
    stories("From the education blog", ["loop", "trap", "impact", "garden"], sid="blog"),
    split("L", "ec00f90c54", "Worldschooling families", "Earth School Aotearoa welcomes visiting and international families staying at Mangaroa Farms for events, retreats or longer. Children can join learning days, and families are welcomed into the wider learning community.", ["Plan a stay"], "Worldschool", sid="worldschool"),
])

BUILD["life"] = ("Life at Mangaroa", [
    hero("addfa3b24d", "Life at Mangaroa", "People were looking after each other in this valley long before the farm came along. We're one part of that, with neighbours, growers, families, volunteers and visitors. Some come for an afternoon. Some stay for a season. Some live here.", "Visit the Farm Shop", "Join the Mahi Exchange"),
    split("L", "4ce657c669", "The heart of the valley", "Fresh from the market garden and 101 suppliers, and where the community gathers. Open Mon–Fri 11am–5pm, Sat 9am–5pm and Sun 10am–5pm, with an honesty fridge 24/7.", ["Plan your visit", "Order online"], "Farm Shop · Kete Kai"),
    split("R", "b3e7544cea", "Mahi\nExchange", "Live at the farm and trade your time for lodging and food. [How long people stay, what the work is and how to apply. Copy from Billy.]", ["Apply", "Ask a question"]),
    village(["b3e7544cea", "632ec78133", "addfa3b24d", "b68ef4b407", "8241e57e12", "9e76330b2c", "4ce657c669", "46de15f631", "d5b2412f85"]),
    logos(),
    cards("Things to do on the farm", [
        ("b68ef4b407", "Pick your own veges", "$20, fill a crate, any day the farm shop is open. Bring the family.", "farm.html#pick-your-own"),
        ("f836e321d4", "Farm Loop Trail", "Walk the loop from the Farm Shop, across the paddocks and back. [Distance and time. Copy from Billy.]", "Learn more"),
        ("d5b2412f85", "Disc golf", "Play our world-class disc golf course on the farm, from beginners to advanced. Play free with every $20 spent at the farm shop across the road.", "life.html#things-to-do"),
        ("3dc7470854", "Fruit & Forage Trail", "Walk from the Farm Shop, across the paddocks and onto our loop trail, with fruit, nuts and herbs to reach out and harvest along the way.", "life.html#things-to-do")], sid="things-to-do"),
    split("L", "9e76330b2c", "Join the regeneration", "We regularly run volunteer days, from tree planting to weeding and garden work. Check out the ways you can get involved.", ["Get involved", "Join the community"]),
])

BUILD["visit"] = ("Visit us", [
    hero("6f27faf9cc", "Plan your visit", "We're in Whitemans Valley, Upper Hutt, about 40 minutes from Wellington. Start at the Farm Shop / Kete Kai, 98 Whitemans Valley Road.", "Get directions", "What's on"),
    split("L", "4ce657c669", "Farm Shop hours", "Mon–Fri 11am–5pm · Sat 9am–5pm · Sun 10am–5pm. Honesty fridge 24/7. 98 Whitemans Valley Road, Whitemans Valley, Upper Hutt 5371.", ["Get directions ↗"], "Visit us"),
    split("R", "f836e321d4", "Find your way around", "Walk the Farm Loop trail and the Fruit & Forage Trail, or play the disc golf course. Download a map before you come.", ["Farm Loop trail", "Download the map"], "Maps & trails"),
    split("L", "4756d3cde4", "Private\ntours", "See the farm with someone who works it. [Who tours suit, length and price. Copy from Billy.]", ["Book a tour", "Group enquiries"], sid="tours"),
    split("R", "c5e2d34d36", "Coffee on the farm", "[Hours, where it is and what it serves. Copy from Billy.]", ["Find the Coffee Shack"], "Coffee Shack"),
    events("What's on", sid="whats-on"),
    FAQ,
])

BUILD["stay"] = ("Stay with us", [
    hero("0db6dd9437", "Stay at Mangaroa", "Come home to the land. Land-based stays in the green heart of Te Awa Kairangi, about 40 minutes from Wellington CBD.", "See our stays", "Book now"),
    split("L", "390c87ced6", "Sanctuary stay at Woodcote", "Our premium farmstay: 10 acres of natural beauty with 5 bedrooms, a large fireplace, a spacious kitchen and dining, a sauna and more. Book a room, or book out the whole lodge.", ["Book Woodcote", "See inside"], "Woodcote Lodge"),
    split("R", "e11edc5c87", "Restorative\nretreat", "Tucked among 3 acres of flourishing gardens and heritage fruit trees, our Restorative Wellbeing Retreat is a premium sanctuary in the heart of the valley. [Is this Red Door? Billy to confirm.]", ["Book now", "See inside"]),
    cards("What to expect", [
        ("f836e321d4", "Walks in nature", "The 3.4 km Farm Trail Loop through gardens, pastures, bush and streams."),
        ("e11edc5c87", "Fireside kōrero", "Evenings by the fire, sharing stories."),
        ("4ce657c669", "Nourishing organic kai", "Seasonal produce and meat, grown on the farm."),
        ("eff2779965", "Animals and birds", "Birdsong, paddocks and farm animals on your doorstep.")]),
    split("L", "4ce657c669", "A short walk to the Farm Shop", "Fresh produce from the market garden, meat from the farm and goods from local makers, a short walk from every stay.", ["Farm Shop hours"], "Farm Shop · Kete Kai"),
])

BUILD["book"] = ("Book your event", [
    hero("15c5d10b05", "Host your event", "Premium event spaces grounded in nature, for yoga classes, gatherings, hui, workshops or retreats. Small or large, easy-going or structured.", "Enquire now", "See our spaces"),
    cards("Our spaces", [
        ("1ee09cbd86", "The Yurt", "Heated, with fast WiFi and a full audio/visual system. Seats 30, with yoga mats and bolsters for 20.", "Learn more"),
        ("bc348dda66", "Te Wharekai", "A certified commercial kitchen with a 6-burner stove, dishwashing, two bathrooms and seating.", "Learn more"),
        ("d283e8621c", "Wallaceville Church", "Built in 1893 from local native timbers. Seats up to 60, for weddings, funerals and community events.", "Learn more"),
        ("0db6dd9437", "Places to stay", "Eco-luxury stays across 3–4 houses, a short walk from the Yurt, Wharekai and Farm Shop.", "See stays →")]),
    split("R", "4611980f9e", "Weddings at\nthe church", "The Wallaceville Church seats up to 60. Hire covers a rehearsal the day before, with setup, and 4 hours on the day, including pack down. Bluetooth speakers are included, and there's a bathroom in a separate building out back.", ["Enquire about a wedding", "Terms & conditions"]),
    split("L", "4ce657c669", "Food from the farm", "Hire Te Wharekai's certified kitchen and cater yourself, or ask us to cater with vegetables, meat and artisan products from the farm.", ["Ask about catering", "About Te Wharekai"], "Catering"),
    split("R", "f836e321d4", "More time in the valley", "Walk the Farm Loop Trail beside the Mangaroa River, or take your guests on a farm and garden tour to see regenerative farming up close.", ["Private tours"], "Add to your event"),
])

BUILD["volunteer"] = ("Volunteer", [
    hero("6c79a0aaa8", "Volunteer with us", "We love having people come and share their skills at Mangaroa Farms. We run regular volunteer days, from tree planting to weeding and garden work.", "Apply to volunteer", "Upcoming volunteer days"),
    cards("Ways to help", [
        ("6c79a0aaa8", "Tree planting", "Help get native trees in the ground. We planted 8,546 in the year to March 2026.", "Learn more"),
        ("ec00f90c54", "Market garden", "Weeding, planting and harvest with the garden team.", "Learn more"),
        ("76aa955aff", "Predator Free", "Help check trap lines that have removed 1,410 invasive animals since 2019.", "Learn more"),
        ("9e76330b2c", "Mahi Exchange", "Live at the farm and trade your time for lodging and food.", "Learn more")]),
    split("L", "9e76330b2c", "Join the regeneration", "We regularly run volunteer days, from tree planting to weeding and garden work. Check out the ways you can get involved.", ["Get involved", "Join the community"]),
    split("R", "6c79a0aaa8", "Mahi\nExchange", "Live and work at Mangaroa Farms, exchanging your skills for accommodation and food. [How long people stay, what the work is and how to apply. Copy from Billy.]", ["Register now", "Ask a question"], sid="mahi-exchange"),
    events("Upcoming volunteer days", sid="volunteer-days"),
])

BUILD["meat"] = ("Order meat online", [
    hero("eff2779965", "Order meat online", "Pasture-raised beef and lamb from the farm, free from added hormones, GMOs and antibiotics. Packed frozen for pickup or delivery.", "Shop meat ↗", "Pickup & delivery"),
    split("L", "eff2779965", "Pasture to plate", "Regenerative beef and lamb, raised on our pastures in Whitemans Valley. Order online for pickup from the Farm Shop or delivery to your door.", ["Order online", "About our meat"], "Order online"),
    cards("Our range, pickup & delivery", [
        ("eff2779965", "Beef", "Mostly Angus or Angus cross, raised to 3 years for flavour and marbling, on diverse pasture with kelp, salt and minerals.", "Shop beef ↗"),
        ("f836e321d4", "Lamb", "Coopworth ewes with some dairy breeds, so we finish lamb all year round. Low-stress handling and diverse pasture.", "Shop lamb ↗"),
        ("4ce657c669", "Pickup", "Order by 12pm Wednesday. Collect from the Farm Shop from 10am Thursday, 98 Whitemans Valley Road.", "Pickup times →"),
        ("3dc7470854", "Delivery", "Frozen delivery in Wellington for $20, or overnight courier across the North Island for $15. Sent Thursdays.", "Delivery details →")], sid="range"),
    split("R", "4756d3cde4", "Raised in harmony with nature", "Pasture raised. No synthetic hormones, GMOs or antibiotics. Farmed with regenerative principles and raised with kindness and care, as part of an ecosystem that rebuilds the soil.", ["About our meat"], "The regenerative difference"),
    FAQ,
])

BUILD["stories"] = ("Stories", [
    hero("9e76330b2c", "Stories from the valley", "News, people and projects from the farm.", "Read the latest", "Get the newsletter"),
    stories("Stories from the valley.", ["loop", "trap", "risotto", "impact", "garden"]),
    split("L", "6b23f0ec4d", "Cook with what’s growing", "32 recipes using produce from the market garden and meat from the farm, like creamy kale and leek risotto.", ["Browse recipes", "What’s in season"], "Recipes"),
])

BUILD["contact"] = ("Contact", [
    hero("6f27faf9cc", "Get in touch", "We're here to help. Email us at welcome@mangaroa.org, or call, text or WhatsApp the Farm Shop.", "Email us", "Call, text or WhatsApp"),
    cards("Who to contact", [
        ("4ce657c669", "General enquiries", "Questions about the farm, the shop or anything else. Email welcome@mangaroa.org.", "Email us →"),
        ("e7dccd0897", "Events & venue hire", "Book the Yurt, Te Wharekai or the Wallaceville Church for your gathering.", "Host your event →"),
        ("addfa3b24d", "Stay with us", "Premium accommodation on the farm, booked through Airbnb.", "Book a stay →"),
        ("6c79a0aaa8", "Volunteer & Mahi Exchange", "Give a hand on the farm, or live here and trade your time for lodging and food.", "Get involved →")]),
    split("L", "4ce657c669", "Farm Shop / Kete Kai", "[Mon or Tue]–Fri 11am–5pm · Sat 9am–5pm · Sun 10am–5pm. 98 Whitemans Valley Road, Upper Hutt.", ["Get directions ↗"], "Visit us"),
    split("R", "9e76330b2c", "See the farm day to day", "What's growing, who's visiting and what's coming up, on Instagram and Facebook.", ["Instagram ↗", "Facebook ↗"], "Follow our journey"),
    FAQ,
])

# ---------- Homepage: swap in shared header/footer, new cards, banner ----------
FAV = '<link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>🌻</text></svg>">'

def update_home():
    p = os.path.join(ROOT, "index.html")
    s = open(p, encoding="utf-8").read()
    s = re.sub(r'<a class="skip".*?</header>', header("home"), s, flags=re.S)
    s = re.sub(r'<footer class="footer">.*?</footer>', footer(), s, flags=re.S)
    drop = cards("Drop in any day", [
        ("panel-pyo", "Pick your own veges", "$20, fill a crate, any day the farm shop is open. Bring the family.", "Learn more"),
        ("panel-farm-shop", "Kete Kai Farm Shop", "Organically grown produce from the market gardens right next door, beef and lamb regeneratively raised on the surrounding pastures, and a selection of local and artisan goods.", "visit-us.html"),
        ("panel-disc-golf", "Disc golf", "Play our world-class disc golf course on the farm, from beginners to advanced. Play free with every $20 spent at the farm shop across the road.", "Learn more"),
        ("panel-forage", "Walk the Farm Loop", "Follow the Fruit & Forage loop from the Farm Shop, across the paddocks and around the farm, with fruit, nuts and herbs to reach out and harvest along the way.", "Learn more")], plain=True)
    for k in ["panel-pyo", "panel-farm-shop", "panel-disc-golf", "panel-forage"]:
        drop = drop.replace(f"images/p/{k}.jpg", f"images/{k}.jpg")
    drop = drop.replace('<section class="crow crow--plain"', '<section class="crow crow--center crow--plain" id="drop-in"')
    banner = '''<!-- 03 Purpose photo · scrolling banner -->
<section class="banner" data-banner aria-roledescription="carousel" aria-label="Photos of the farm">
  <div class="banner__track">
    <img src="images/banner/banner-1.jpg" alt="Golden evening light over the Mangaroa valley">
    <img src="images/banner/banner-2.jpg" alt="The farm campus and market gardens from above" loading="lazy">
    <img src="images/banner/banner-3.jpg" alt="The Mangaroa River bending around regenerating hills" loading="lazy">
    <img src="images/banner/banner-4.jpg" alt="Layered hills and pasture across the valley" loading="lazy">
  </div>
  <button type="button" class="banner__arrow banner__arrow--prev" aria-label="Previous photo">←</button>
  <button type="button" class="banner__arrow banner__arrow--next" aria-label="Next photo">→</button>
  <div class="banner__dots" aria-hidden="true"><i class="is-on"></i><i></i><i></i><i></i></div>
</section>

'''
    s = re.sub(r'(<!-- 03 Purpose photo · scrolling banner -->\n)?<section class="banner".*?</section>\n\n', "", s, flags=re.S)
    s = re.sub(r'<!-- 03 Always on · Drop in any day -->\n<section class="(dropin|crow)[^"]*".*?</section>',
               banner + "<!-- 03 Always on · Drop in any day -->\n" + drop, s, flags=re.S)
    # homepage links into the new pages
    for old, new in [('<a href="#" class="link-arrow">See shop hours →</a>', '<a href="visit-us.html" class="link-arrow">See shop hours →</a>'),
                     ('<a href="#" class="btn btn--outline">Our purpose</a>', '<a href="purpose.html" class="btn btn--outline">Our purpose</a>'),
                     ('<a href="#" class="btn btn--outline-cream">See our impact</a>', '<a href="purpose.html#impact" class="btn btn--outline-cream">See our impact</a>'),
                     ('<a href="#" class="btn btn--gold">Life at Mangaroa</a>', '<a href="life.html" class="btn btn--gold">Life at Mangaroa</a>'),
                     ('<a href="#" class="btn btn--white">Visit us</a>', '<a href="visit-us.html" class="btn btn--white">Visit us</a>')]:
        s = s.replace(old, new)
    s = s.replace('<a href="https://mangaroa.org/contact" class="link-underline link-underline--bold">Contact us →</a>', '<a href="contact.html" class="link-underline link-underline--bold">Contact us →</a>')
    s = s.replace('<a href="https://mangaroa.org/blogs/stories" class="link-underline">Read all stories</a>', '<a href="stories.html" class="link-underline">Read all stories</a>')
    if 'rel="icon"' not in s:
        s = s.replace("</title>\n", "</title>\n" + FAV + "\n", 1)
    open(p, "w", encoding="utf-8").write(s)

if __name__ == "__main__":
    for key, (title, secs) in BUILD.items():
        with open(os.path.join(ROOT, PAGES[key]), "w", encoding="utf-8") as f:
            f.write(page(key, title, "\n\n".join(secs)))
    update_home()
    print("built", len(BUILD) + 1, "pages")
