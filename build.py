#!/usr/bin/env python3
"""Build the CARE "Data plate" iteration (web-design-pro skill).
Every fact comes from ../FACTS.md (crawled from waste-equipment.com, 2026-11-28).
Run:  python3 build.py   (writes the .html pages next to this file)"""
import os, html
OUT = os.path.dirname(os.path.abspath(__file__))
YEAR = 2026

CHECK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 12.5l5 5L20 6.5"/></svg>'
PHONE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2"/></svg>'
CHEV = '<svg viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M2 4l4 4 4-4"/></svg>'

def ticks(items):
    return '<ul class="ticks">' + ''.join(f'<li>{CHECK}<span>{i}</span></li>' for i in items) + '</ul>'

def plate(title, sub, rows, stamp=None, cls=''):
    dl = ''.join(f'<dt>{k}</dt><dd>{v}</dd>' for k, v in rows)
    st = f'<p class="stamp">{stamp}</p>' if stamp else ''
    return (f'<div class="plate {cls}" role="group" aria-label="{html.escape(title)} data plate"><span class="rv" aria-hidden="true"></span>'
            f'<div class="plate-h"><img src="logo-white.png" alt="" width="34" height="35"><div><b>{title}</b><small>{sub}</small></div></div>'
            f'<dl>{dl}</dl>{st}</div>')

def layers(dark=False, seal=True, rain=False):
    s = '<div class="layer depth-0 grain" data-depth="0" aria-hidden="true"></div>'
    s += '<div class="layer depth-1" data-depth="1" aria-hidden="true"><div class="glow g1"></div><div class="glow g2"></div></div>'
    s += '<div class="layer depth-2" data-depth="2" aria-hidden="true">' + ('<div class="seal"></div>' if seal else '<div class="contour"></div>') + '</div>'
    if rain:
        s += '<div class="layer depth-5" data-depth="5" aria-hidden="true"><div class="rain"></div></div>'
    return s

def scene(inner, cls='', name='', seal=True, rain=False, pad='pad'):
    dark = 'on-dark' in cls
    return (f'<section class="scene {cls} {pad}" data-scene="{name}">{layers(dark, seal, rain)}'
            f'<div class="layer depth-4 content" data-depth="4"><div class="wrap">{inner}</div></div></section>')

def fig(src, alt, cap=None, cls='', ratio=None):
    st = f' style="aspect-ratio:{ratio}"' if ratio else ''
    c = f'<figcaption>{cap}</figcaption>' if cap else ''
    return f'<figure class="fig {cls}"><div class="ph clip-in"{st}><img src="media/{src}" alt="{alt}" loading="lazy" decoding="async"></div>{c}</figure>'

NAV_EQUIP = [
    ('compactors.html', 'Compactors', 'Industrial, apartment, self-contained, stationary'),
    ('chutes.html', 'Trash, linen and debris chutes', 'Doors, cleaning and inspections'),
    ('balers.html', 'Balers', 'Vertical, horizontal and two-ram'),
    ('power-knot.html', 'Power Knot LFC biodigester', 'Exclusive in Oregon and Washington'),
]

def header(cur):
    def a(href, label):
        ac = ' aria-current="page"' if href == cur else ''
        return f'<a href="{href}"{ac}>{label}</a>'
    eq_cur = cur in [h for h, _, _ in NAV_EQUIP]
    menu = ''.join(f'<a href="{h}"{" aria-current=page" if h==cur else ""}><b>{t}</b><small>{s}</small></a>' for h, t, s in NAV_EQUIP)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="hdr"><div class="hdr-in">
  <a class="brand" href="index.html" aria-label="CARE home">
    <img class="logo-w" src="logo-white.png" alt="" width="46" height="47"><img class="logo-c" src="logo.png" alt="" width="46" height="47">
    <span>CARE<small>Compaction And Recycling Equipment</small></span></a>
  <nav class="nav" aria-label="Main">
    {a('services.html','Services')}
    <div class="dd"><button type="button" aria-expanded="false" aria-haspopup="true"{' aria-current="page"' if eq_cur else ''}>Equipment {CHEV}</button><div class="dd-menu">{menu}</div></div>
    {a('about.html','About')}
    {a('faq.html','FAQ')}
    {a('contact.html','Contact')}
    <div class="m-cta"><a class="btn btn-light" href="contact.html#quote">Request a quote</a><a class="btn btn-ghost" href="tel:+15035946900">{PHONE}Call 503-594-6900</a></div>
  </nav>
  <div class="hdr-cta"><a class="tel" href="tel:+15035946900">503-594-6900</a><a class="btn btn-green" href="contact.html#quote">Request a quote</a></div>
  <button class="menu-btn" type="button" aria-expanded="false">Menu</button>
</div></header>'''

FOOTER = f'''<footer class="ftr">
  <div class="layer depth-2" data-depth="2" aria-hidden="true"><div class="contour"></div></div>
  <div class="wrap" style="position:relative;z-index:2">
    <div class="ftr-top">
      <div>
        <a class="brand" href="index.html" aria-label="CARE home"><img src="logo-white.png" alt="" width="64" height="66"><span>CARE<small>Compaction And Recycling Equipment, Inc.</small></span></a>
        <p style="margin-top:18px">Serving the Great Northwest since 1977. Fully licensed and insured in Oregon and Washington.</p>
      </div>
      <div><h4>Services</h4><ul>
        <li><a href="services.html">All services</a></li><li><a href="services.html#repairs">24/7 onsite repairs</a></li>
        <li><a href="services.html#maintenance">Preventive maintenance</a></li><li><a href="services.html#odor">Odor control</a></li><li><a href="services.html#financing">Financing</a></li></ul></div>
      <div><h4>Equipment</h4><ul>
        <li><a href="compactors.html">Compactors</a></li><li><a href="chutes.html">Chutes</a></li><li><a href="balers.html">Balers</a></li><li><a href="power-knot.html">Power Knot LFC</a></li></ul></div>
      <div><h4>Contact</h4><ul>
        <li><a href="tel:+15035946900">503-594-6900</a></li><li><a href="tel:+18005781405">800-578-1405</a></li>
        <li><a href="mailto:info@waste-equipment.com">info@waste-equipment.com</a></li>
        <li><p style="margin:0">12250 SE Capps Rd.<br>Clackamas, OR 97015</p></li></ul></div>
    </div>
    <div class="ftr-big" aria-hidden="true">Since 1977</div>
  </div>
  <div class="sub"><div class="wrap" style="display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;width:100%">
    <span>&copy; {YEAR} Compaction And Recycling Equipment, Inc. (CARE)</span><span>Mailing: PO Box 1991, Clackamas, OR 97015</span></div></div>
</footer>'''

def page(fname, title, desc, body):
    doc = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#112B16">
<link rel="icon" href="logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="site.css">
</head>
<body>
{header(fname)}
<main id="main">
{body}
</main>
{FOOTER}
<script src="vendor/gsap.min.js" defer></script>
<script src="vendor/ScrollTrigger.min.js" defer></script>
<script src="site.js" defer></script>
</body>
</html>
'''
    with open(os.path.join(OUT, fname), 'w') as f:
        f.write(doc)

def phero(h1, lede, crumb, photo=None, alt='', plate_html='', acts=True):
    cls = 'phero scene' + ('' if photo else ' plain')
    bg = (f'<div class="layer depth-0 photo" data-depth="0"><img src="media/{photo}" alt="{alt}" fetchpriority="high"></div>' if photo
          else '<div class="layer depth-0 grain" data-depth="0" aria-hidden="true"></div>')
    a = ('<div class="acts" style="display:flex;flex-wrap:wrap;gap:12px;margin-top:30px"><a class="btn btn-light" href="contact.html#quote">Request a quote</a>'
         f'<a class="btn btn-ghost" href="tel:+15035946900">{PHONE}503-594-6900</a></div>') if acts else ''
    return f'''<section class="{cls}" data-scene="page-hero">
  {bg}
  <div class="layer depth-1 tint" data-depth="1" aria-hidden="true"></div>
  <div class="layer depth-2" data-depth="2" aria-hidden="true"><div class="seal" style="opacity:.07;background-image:url(logo-white.png);filter:none"></div></div>
  <div class="layer depth-5" data-depth="5" aria-hidden="true"><div class="rain"></div></div>
  <div class="layer depth-4" data-depth="4"><div class="wrap phero-grid">
    <div class="phero-copy"><p class="crumb"><a href="index.html">Home</a> / {crumb}</p><h1 class="rl">{h1}</h1><p class="lede">{lede}</p>{a}</div>
    {plate_html}
  </div></div>
</section>'''

def cta_band(h='Tell us what you need on site.', p='Call, email or send the form. CARE covers all of Oregon and Washington.'):
    return scene(f'''<div class="quote-grid">
  <div><div class="kicker-line"></div><h2 class="rl">{h}</h2><p class="lede" style="margin-top:20px">{p}</p>
    <ul class="contact-lines">
      <li><small>Main line</small><a href="tel:+15035946900">503-594-6900</a></li>
      <li><small>Toll free</small><a href="tel:+18005781405">800-578-1405</a></li>
      <li><small>Email</small><a href="mailto:info@waste-equipment.com">info@waste-equipment.com</a></li>
    </ul></div>
  {quote_form()}
</div>''', 'on-dark', 'quote', rain=True)

def quote_form(fid='quote'):
    return f'''<form class="form" id="{fid}" data-mail data-subject="Quote request from the website" aria-label="Request a quote">
    <h3 style="margin-bottom:18px">Request a quote</h3>
    <div class="row"><label>Name<input name="Name" autocomplete="given-name" required></label><label>Surname<input name="Surname" autocomplete="family-name"></label></div>
    <div class="row"><label>Email<input type="email" name="Email" autocomplete="email" required></label><label>Phone<input type="tel" name="Phone" autocomplete="tel"></label></div>
    <label>What do you need?<select name="Need">
      <option>Compactor rental, sale or lease</option><option>Baler rental or sale</option><option>Repair</option><option>Preventive maintenance</option>
      <option>Chute cleaning, inspection or door repair</option><option>Installation or removal</option><option>Power Knot LFC biodigester</option><option>Odor control</option><option>Something else</option></select></label>
    <label>Message<textarea name="Message" placeholder="Equipment, site address and what is happening"></textarea></label>
    <button class="btn btn-green" type="submit">Send request</button>
    <p class="status" role="status" aria-live="polite"></p>
    <p class="note">Sending opens your email app with these details filled in, addressed to info@waste-equipment.com.</p>
  </form>'''

# ---------------------------------------------------------------- HOME
SERVICES6 = [
    ('Trash, linen and debris chutes', ['Cleaning', 'Annual inspections', 'ADA compliant doors'],
     'Chute cleaning and annual inspections, plus optional pneumatic and plug-and-play electric interlocking doors. The doors are fully ADA compliant, and plug-and-play doors need no electrician.',
     'linen-chute-door.webp', 'An open stainless steel chute intake door on a wall', 'A chute intake door', 'chutes.html'),
    ('Power Knot LFC biodigester', ['Exclusive in OR and WA'],
     'CARE is the exclusive Power Knot distributor in Oregon and Washington. The LFC digests food waste on site within 24 hours.',
     'power-knot-lfc.webp', 'A stainless steel Power Knot LFC digester in a commercial kitchen', 'Power Knot LFC in a kitchen', 'power-knot.html'),
    ('Rental and sales', ['Compactors', 'Chutes', 'Cart tippers'],
     'Self-contained, stationary, apartment and front-load compactors, trash chutes, cart tippers and specialty equipment. Rentals include repairs and maintenance.',
     'delivery-22-carts.webp', 'A flatbed truck loaded with recycling carts', 'A delivery of carts', 'services.html#rental'),
    ('Installations and removals', ['Any make or model'],
     'Compactors, balers and shredders installed or removed, whatever the make or model.',
     'alta-install.webp', 'A telehandler moving equipment across a building site', 'Equipment moving on a building site', 'services.html#install'),
    ('24/7 onsite equipment repairs', ['Fully-equipped service trucks'],
     'Balers, compactors, mini compactors, shredders, roll-off containers, cart tippers and specialty containers, repaired on site by factory-trained technicians.',
     'self-contained-compactor.webp', 'A self-contained compactor with its rear door open for service', 'A self-contained compactor opened for service', 'services.html#repairs'),
    ('Preventive maintenance for compactors', ['Scheduled programs'],
     'A preventive maintenance and cleaning program that keeps compactors running between repairs.',
     'compactor-hopper.webp', 'A compactor hopper and power unit in a trash room', 'A compactor and power unit in a trash room', 'services.html#maintenance'),
]

def home():
    figs = ''.join(f'<figure class="{"on" if i==0 else ""}"><img src="media/{s[3]}" alt="{s[4]}" loading="{"eager" if i==0 else "lazy"}"><figcaption>{s[5]}</figcaption></figure>' for i, s in enumerate(SERVICES6))
    rows = ''.join(f'''<article class="jrow" data-i="{i}"><img class="m-img" src="media/{s[3]}" alt="{s[4]}" loading="lazy">
      <h3 class="rl">{s[0]}</h3><ul class="tags">{''.join(f"<li>{t}</li>" for t in s[1])}</ul><p>{s[2]}</p><p style="margin:0"><a class="textlink" href="{s[6]}">More on {s[0].split(' for ')[0].lower()}</a></p></article>''' for i, s in enumerate(SERVICES6))
    reel_items = [
        ('compactor-room-dock.webp', 'A green self-contained compactor at a loading dock', 'Self-contained compactor at a dock', 'Sealed units suit wet waste from restaurants and hospitals.', ''),
        ('chute-install-loading-dock.webp', 'A compactor fed by a chute through a building wall', 'Chute feeding a compactor', 'The chute discharges through the wall straight into the compactor.', ''),
        ('terry-project.webp', 'A compactor with two control boxes in a basement trash room', 'Compactor in a basement trash room', 'Apartment and multi-unit buildings, right where the chute ends.', 'tall'),
        ('stationary-compactors.webp', 'Two green stationary compactors on a concrete pad', 'Stationary compactors', 'Emptied by roll-off trucks.', ''),
        ('compactor-shop.webp', 'A white self-contained compactor with a cart tipper', 'Compactor with a cart tipper', 'Cart tippers lift and empty carts into the hopper.', ''),
        ('albertsons-dc.webp', 'A compactor fed from a raised dock with steps and a guard rail', 'Compactor fed from a dock', 'Loading height and access built around the site.', 'tall'),
        ('chute-door-repair.webp', 'A technician opening a stainless chute door', 'Chute door repair', 'Doors repaired so they close and latch as they should.', ''),
    ]
    reel = ''.join(f'<figure class="card-job {c}"><div class="ph"><img src="media/{s}" alt="{a}" loading="lazy"></div><figcaption><b>{t}</b><span>{d}</span></figcaption></figure>' for s, a, t, d, c in reel_items)
    hero_plate = plate('Compaction And Recycling Equipment, Inc.', 'Clackamas, Oregon 97015', [
        ('In service since', '1977'), ('Licensed and insured', 'Oregon and Washington'), ('Onsite repairs', '24/7'),
        ('Technicians', 'Factory-trained'), ('Power Knot', 'Exclusive in OR and WA')], 'Serving the Great Northwest since 1977')
    body = f'''<section class="hero scene" data-scene="hero">
  <div class="layer depth-0 film" data-depth="0" aria-hidden="true">
    <video autoplay muted loop playsinline preload="auto" poster="media/hero-poster.jpg"><source src="media/hero-film.webm" type="video/webm"><source src="media/hero-film.mp4" type="video/mp4"></video>
  </div>
  <div class="layer depth-1 tint" data-depth="1" aria-hidden="true"></div>
  <div class="layer depth-2" data-depth="2" aria-hidden="true"><div class="contour"></div></div>
  <div class="layer depth-5" data-depth="5" aria-hidden="true"><div class="rain"></div></div>
  <div class="layer depth-4" data-depth="4"><div class="wrap hero-grid">
    <div class="hero-copy">
      <h1 class="rl">Waste equipment that keeps working.</h1>
      <p class="lede">CARE installs, repairs and maintains compactors, balers and chutes across Oregon and Washington. Repairs run 24/7, on site.</p>
      <div class="acts"><a class="btn btn-light" href="contact.html#quote">Request a quote</a><a class="btn btn-ghost" href="tel:+15035946900">{PHONE}Call 503-594-6900</a></div>
    </div>
    <div class="plate-wrap"><div class="float" data-depth="3">{hero_plate}</div></div>
  </div></div>
  <div class="cue" aria-hidden="true"></div>
</section>

{scene(f"""<div class="statement">
  <p class="lw">Trusted by property managers since 1977. CARE looks after the compactors, balers and chutes behind apartments, hotels, hospitals, restaurants and building sites across the Pacific Northwest.</p>
  <div class="meta" data-rise data-stagger>
    <div><b>Over 40 years</b>Of expertise with commercial waste equipment.</div>
    <div><b>Any make or model</b>Installed, removed and repaired.</div>
    <div><b>Rentals included</b>Repairs and maintenance come with every rental.</div>
  </div></div>""", '', 'statement')}

{scene(f"""<div class="head" style="margin-bottom:56px"><div><div class="kicker-line"></div><h2 class="rl">What CARE does</h2></div>
  <p class="lede" data-rise style="max-width:44ch">Six services, one team. Scroll through each one and the photo shows it on a real job.</p></div>
  <div class="journey"><div class="journey-media" aria-hidden="true">{figs}</div><div>{rows}</div></div>""", '', 'services', seal=False)}

<section class="reel scene on-dark" data-scene="reel">
  {layers(True, False)}
  <div class="layer depth-4" data-depth="4">
    <div class="wrap reel-head"><div><div class="kicker-line"></div><h2 class="rl">On the job</h2></div><p data-rise style="max-width:40ch">Photos from CARE installations and service calls in Oregon and Washington.</p></div>
    <div class="reel-track">{reel}</div>
    <div class="reel-progress" aria-hidden="true"><i></i></div>
  </div>
</section>

{scene(f"""<div class="head"><div><div class="kicker-line"></div><h2 class="rl">Equipment</h2></div>
  <p class="lede" data-rise style="max-width:46ch">Sold, rented, leased, installed and serviced by the same team.</p></div>
  <div class="eq-grid">
    <a class="eq" href="compactors.html"><img src="media/compactor-room-dock.webp" alt="" loading="lazy"><div class="txt"><h3>Compactors</h3><p>Industrial, apartment and multi-unit, self-contained, stationary and front-load.</p><span class="go">See compactors</span></div></a>
    <a class="eq" href="chutes.html"><img src="media/linen-chute-door.webp" alt="" loading="lazy"><div class="txt"><h3>Chutes</h3><p>Trash, linen and debris chutes, with doors, cleaning and inspections.</p><span class="go">See chutes</span></div></a>
    <a class="eq noimg" href="balers.html"><img class="bigseal" src="logo-white.png" alt=""><div class="txt"><h3>Balers</h3><p>Vertical, horizontal and two-ram balers. Rent a baler, or lease one with a compactor.</p><span class="go">See balers</span></div></a>
  </div>""", 'on-steel', 'equipment', seal=False)}

{scene(f"""<div class="pk-grid">
  <div class="pk-photo" data-depth="3"><div class="ph clip-in"><img src="media/power-knot-lfc.webp" alt="A stainless steel Power Knot LFC digester in a commercial kitchen" loading="lazy"></div>
   <div class="float">{plate('Power Knot LFC', 'Food waste biodigester', [('Digests food waste', 'Within 24 hours'), ('Volume reduction', 'Up to 90%'), ('Warranty', 'Three years'), ('Typical payback', 'Within two years')])}</div></div>
  <div><div class="kicker-line"></div><h2 class="rl">Food waste gone in a day.</h2>
    <p class="lede" style="margin-top:20px" data-rise>The Power Knot LFC is a fully enclosed aerobic digester. It turns food waste into grey water that goes to normal drainage, running around the clock.</p>
    <div data-rise>{ticks(['CARE is the exclusive distributor in Oregon and Washington', 'Also serviced in Utah, New York, New Jersey and Pennsylvania', 'Stainless steel, touchscreen, remote diagnostics and cloud connectivity', 'Plug-and-play install, in multiple sizes'])}</div>
    <a class="btn btn-light" href="power-knot.html">About the Power Knot LFC</a></div>
</div>""", 'on-dark', 'power-knot')}

{scene(f"""<div class="fin">
  <div><div class="kicker-line"></div><h2 class="rl">Lease it, rent it, or both.</h2>
   <p class="lede" style="margin-top:18px" data-rise>Lease a trash compactor, rent a baler, or lease both, on a plan set up for your site.</p>
   <ul class="opts" data-rise data-stagger><li>Lease a compactor</li><li>Rent a baler</li><li>Lease both</li></ul></div>
  <a class="btn btn-green" href="services.html#financing">How financing works</a></div>""", 'on-light', 'financing', seal=True, pad='pad-s')}

{scene(f"""<div class="split"><div class="sticky-col"><div class="kicker-line"></div><h2 class="rl">Common questions</h2><p class="lede" style="margin-top:18px">Straight answers from CARE's FAQ.</p><p><a class="textlink" href="faq.html">All questions</a></p></div>
  <div class="faq">{faq_items(FAQ[:4])}</div></div>""", '', 'faq', seal=False)}

{cta_band()}'''
    page('index.html', 'CARE | Compactors, balers and chutes in Oregon and Washington',
         'CARE installs, repairs and maintains trash compactors, balers and chutes across Oregon and Washington. 24/7 onsite repairs since 1977.', body)

# ---------------------------------------------------------------- FAQ data
FAQ = [
    ('How loud is a trash compactor?', 'No more noisy than a typical vacuum cleaner heard from the same distance.'),
    ('Do rentals include maintenance?', 'Yes. Rentals of compactors and balers include maintenance and repairs.'),
    ('How often should a chute be inspected?', 'Once a year. Annual inspections check structural integrity, fire safety, cleanliness and that everything works.'),
    ('Can I get help in an emergency?', 'Yes. CARE runs 24/7 onsite equipment repairs from fully-equipped service trucks.'),
    ('What safety rules apply to compactors?', 'Under ANSI standards, the pitch-in opening has to sit above 42 inches, or access has to be interlocked. Nobody under 18 may operate a compactor.'),
    ('What does CARE guarantee?', 'CARE stands behind its team, its service and its products. New products carry a factory warranty, with the option to extend it.'),
    ('Can CARE help spec chutes for a new building?', 'Yes. CARE works with general contractors to spec and quote chute systems.'),
    ('Do you work on equipment you did not supply?', 'Yes. CARE installs and removes compactors, balers and shredders of any make or model, and repairs a wide range of waste equipment.'),
    ('Can I lease instead of buying?', 'Yes. You can lease a trash compactor, rent a baler, or lease both, with a plan set up for you.'),
    ('Where does CARE work?', 'All of Oregon and Washington. For Power Knot, CARE also services Utah, New York, New Jersey and Pennsylvania.'),
]
def faq_items(items):
    return ''.join(f'<details><summary>{q}</summary><div class="ans"><p>{a}</p></div></details>' for q, a in items)

# ---------------------------------------------------------------- SERVICES
def services():
    full = [
        ('install', 'Commercial trash compactor installation', 'Compactors, balers and shredders installed, or removed, whatever the make or model.', 'alta-install.webp', 'A telehandler moving equipment across a building site'),
        ('training', 'Trash compactor training', 'Your staff learn to run the compactor safely and correctly.', None, None),
        ('maintenance', 'Preventive maintenance and cleaning programs', 'Scheduled maintenance and cleaning that keeps compactors working between repairs.', 'compactor-hopper.webp', 'A compactor hopper and power unit in a trash room'),
        ('repairs', 'Industrial trash compactor repair', 'Electrical, hydraulic and mechanical repairs, 24/7 and on site, from fully-equipped service trucks. Vertical and horizontal balers, stationary and self-contained compactors, mini compactors, shredders, roll-off containers, cart tippers and specialty containers.', 'self-contained-compactor.webp', 'A self-contained compactor with its rear door open for service'),
        ('inspections', 'Chute inspections', 'Structural integrity, fire safety, cleanliness and function, checked once a year.', None, None),
        ('door-repairs', 'Chute door repairs', 'Intake doors repaired so they close and latch.', 'chute-door-repair.webp', 'A technician opening a stainless chute door'),
        ('cleaning', 'Trash chute cleaning', 'State-of-the-art steam cleaning. We don\'t just spray and go.', None, None),
        ('rental', 'Rental and sales', 'Self-contained, stationary, apartment and front-load compactors, trash chutes, cart tippers and specialty equipment. Rentals include repairs and maintenance.', 'delivery-22-carts.webp', 'A flatbed truck loaded with recycling carts'),
        ('power-knot', 'Power Knot LFC biodigester solutions', 'Supply, install and service of the Power Knot LFC, as exclusive distributor in Oregon and Washington.', 'power-knot-lfc.webp', 'A stainless steel Power Knot LFC digester in a commercial kitchen'),
    ]
    blocks = ''
    for i, (sid, t, d, img, alt) in enumerate(full):
        media = fig(img, alt, ratio='4/3') if img else plate(t.split(' (')[0], 'CARE service', [('Where', 'Oregon and Washington'), ('By', 'Factory-trained technicians')])
        rev = ' rev' if i % 2 else ''
        left = f'<div><h3 class="rl" style="font-size:clamp(1.6rem,2.8vw,2.4rem)">{t}</h3><p class="lede" style="margin-top:16px" data-rise>{d}</p></div>'
        blocks += f'<div id="{sid}" class="split{rev}" style="align-items:center;padding:56px 0;border-top:1px solid var(--line)">{left if not rev else media}{media if not rev else left}</div>'
    odor = f"""<div class="split"><div><div class="kicker-line"></div><h2 class="rl">Odor control</h2>
      <p class="lede" style="margin-top:18px" data-rise>Bektra odor-neutralizing products for trash rooms, chutes, compactors, back rooms, restrooms, recycling centers, garbage trucks, sewer treatment plants and transfer stations.</p></div>
      <div><ul class="list-rows" data-rise data-stagger>
        <li><b>VAPOR-TEC</b><span>Air treatment</span></li><li><b>BIO-KEY</b><span>Foam application</span></li><li><b>BIN BALLS</b><span>Granular sprinkle</span></li></ul>
        <p style="margin-top:18px">Used together, they triple treat smelly areas.</p></div></div>"""
    fin = f"""<div class="split"><div><div class="kicker-line"></div><h2 class="rl">Financing</h2></div>
      <div><p class="lede" data-rise>Lease a trash compactor, rent a baler, or lease both. Each plan is set up around your site and budget.</p>
      {ticks(['Lease a trash compactor', 'Rent a baler', 'Lease both together', 'Rentals include repairs and maintenance'])}
      <a class="btn btn-green" href="contact.html#quote">Ask about a plan</a></div></div>"""
    body = phero('Service for every part of the waste room.', 'Installation, training, repairs, maintenance, chute care, odor control and rentals, from one team in Clackamas.', 'Services',
                 'self-contained-compactor.webp', 'A self-contained compactor with its rear door open for service',
                 plate('Service calls', 'CARE field team', [('Onsite repairs', '24/7'), ('Repairs', 'Electrical, hydraulic, mechanical'), ('Makes and models', 'Any'), ('Coverage', 'Oregon and Washington')]))
    body += scene(f'<div class="kicker-line"></div><h2 class="rl" style="max-width:16ch">Everything CARE does on site</h2>{blocks}', '', 'all', seal=False)
    body += scene(odor, 'on-dark', 'odor', seal=True)
    body += scene(fin, 'on-steel', 'financing', seal=False)
    body += cta_band()
    body = body.replace('id="odor"', '')
    body = body.replace('data-scene="odor"', 'data-scene="odor" id="odor"').replace('data-scene="financing"', 'data-scene="financing" id="financing"')
    page('services.html', 'Services | CARE', 'Compactor installation, training, 24/7 repairs, preventive maintenance, chute cleaning and inspections, odor control, rentals and financing in Oregon and Washington.', body)

# ---------------------------------------------------------------- COMPACTORS
def compactors():
    types = [
        ('Industrial compactors', 'For high-volume commercial and industrial waste.', 'compactor-room-dock.webp', 'A green self-contained compactor at a loading dock'),
        ('Apartment and multi-unit compactors', 'Sit at the bottom of the trash chute in residential buildings.', 'terry-project.webp', 'A compactor with two control boxes in a basement trash room'),
        ('Self-contained compactors', 'Sealed units for wet waste, from restaurants and hospitals.', 'self-contained-compactor.webp', 'A self-contained compactor with its rear door open for service'),
        ('Stationary compactors', 'Fixed on site and emptied by roll-off trucks.', 'stationary-compactors.webp', 'Two green stationary compactors on a concrete pad'),
    ]
    rows = ''.join(f'<div class="split{" rev" if i%2 else ""}" style="align-items:center;padding:56px 0;border-top:1px solid var(--line)">' +
                   (lambda L, M: (M + L) if i % 2 else (L + M))(f'<div><h3 class="rl" style="font-size:clamp(1.6rem,2.8vw,2.4rem)">{t}</h3><p class="lede" style="margin-top:16px" data-rise>{d}</p></div>', fig(s, a, ratio='16/10')) + '</div>'
                   for i, (t, d, s, a) in enumerate(types))
    rows += '<div style="padding:40px 0;border-top:1px solid var(--line)"><h3 class="rl" style="font-size:clamp(1.6rem,2.8vw,2.4rem)">Front-load compactors</h3><p class="lede" style="margin-top:16px" data-rise>Also available to rent or buy.</p></div>'
    gal = f'''<div class="head"><div><div class="kicker-line"></div><h2 class="rl">More compactor jobs</h2></div></div>
    <div class="gal">{fig("compactor-hopper.webp","A compactor hopper and power unit in a trash room","Compactor hopper and power unit in a trash room","w8")}{fig("albertsons-dc.webp","A compactor fed from a raised dock with steps and a guard rail","Fed from a raised dock","")}
    {fig("compactor-shop.webp","A white self-contained compactor with a cart tipper","Self-contained compactor with a cart tipper","w6")}{fig("chute-install-loading-dock.webp","A compactor fed by a chute through a building wall","Fed by a chute through the wall","w6")}</div>'''
    safety = f'''<div class="split"><div><div class="kicker-line"></div><h2 class="rl">Safe and quiet</h2></div><div>
      <p class="lede" data-rise>A compactor is no more noisy than a typical vacuum cleaner heard from the same distance.</p>
      <div class="note-box" data-rise style="margin-top:22px">ANSI standards: the pitch-in opening sits above 42 inches, or access is interlocked. Nobody under 18 may operate a compactor. CARE trains your staff on safe use.</div>
      {ticks(['Rentals include repairs and maintenance', 'Preventive maintenance programs', '24/7 onsite repairs', 'New units carry a factory warranty, with the option to extend'])}</div></div>'''
    body = phero('Compactors for every building and every kind of waste.', 'Rent, buy or lease industrial, apartment, self-contained, stationary and front-load compactors. CARE installs them and keeps them running.', 'Equipment / Compactors',
                 'compactor-room-dock.webp', 'A green self-contained compactor at a loading dock',
                 plate('Compactors', 'Rent, buy or lease', [('Types', 'Five'), ('Rentals', 'Repairs included'), ('Repairs', '24/7 on site'), ('Install and removal', 'Any make')]))
    body += scene(f'<div class="kicker-line"></div><h2 class="rl">Types of compactor</h2>{rows}', '', 'types', seal=False)
    body += scene(gal, 'on-steel', 'gallery', seal=False)
    body += scene(safety, '', 'safety')
    body += cta_band('Need a compactor, or a repair?')
    page('compactors.html', 'Trash compactors | CARE', 'Industrial, apartment, self-contained, stationary and front-load compactors to rent, buy or lease in Oregon and Washington, with installation, repairs and maintenance.', body)

# ---------------------------------------------------------------- CHUTES
def chutes():
    body = phero('Chutes that stay clean, safe and shut.', 'Trash, linen and debris chutes, with ADA compliant doors, steam cleaning and annual inspections.', 'Equipment / Chutes',
                 'linen-chute-door.webp', 'An open stainless steel chute intake door on a wall',
                 plate('Chutes', 'Trash, linen, debris', [('Inspections', 'Annual'), ('Cleaning', 'Steam'), ('Doors', 'ADA compliant'), ('New builds', 'Spec and quote with GCs')]))
    kinds = f'''<div class="kicker-line"></div><h2 class="rl">Three kinds of chute</h2>
      <div class="cards3" data-rise data-stagger>
        <div class="cardx"><h3>Trash chutes</h3><p>For residential and commercial buildings.</p></div>
        <div class="cardx"><h3>Linen chutes</h3><p>For hotels and hospitals.</p></div>
        <div class="cardx"><h3>Debris chutes</h3><p>For construction sites.</p></div></div>'''
    doors = f'''<div class="split" style="align-items:center"><div><div class="kicker-line"></div><h2 class="rl">Doors that need no electrician</h2>
      <p class="lede" style="margin-top:18px" data-rise>Optional pneumatic and plug-and-play electric interlocking doors. They are fully ADA compliant, and plug-and-play doors go in without an electrician.</p>
      <p data-rise>When a door sticks or will not latch, CARE repairs it.</p></div>
      {fig("chute-door-repair.webp","A technician opening a stainless chute door","A chute door repair", ratio="1")}</div>'''
    care = f'''<div class="split"><div class="sticky-col"><div class="kicker-line"></div><h2 class="rl">Cleaning and inspections</h2></div><div>
      <ul class="list-rows" data-rise data-stagger>
        <li><b>Steam cleaning</b><span>State-of-the-art steam cleaning. We don't just spray and go.</span></li>
        <li><b>Annual inspection</b><span>Structural integrity, fire safety, cleanliness and function.</span></li>
        <li><b>Door repairs</b><span>Intake and discharge doors repaired so they close and latch.</span></li>
        <li><b>Odor control</b><span>Bektra products for chutes and trash rooms.</span></li></ul>
      <p style="margin-top:24px"><a class="textlink" href="services.html#odor">About odor control</a></p></div></div>'''
    newb = f'''<div class="split rev" style="align-items:center">{fig("chute-install-loading-dock.webp","A compactor fed by a chute through a building wall","The chute feeds the compactor directly", ratio="16/10")}
      <div><div class="kicker-line"></div><h2 class="rl">Planning a new building?</h2><p class="lede" style="margin-top:18px" data-rise>CARE works with general contractors to spec and quote chute systems, then matches the compactor that sits underneath.</p>
      <a class="btn btn-light" href="contact.html#quote">Talk to CARE about a project</a></div></div>'''
    body += scene(kinds, 'on-steel', 'kinds', seal=False)
    body += scene(doors, '', 'doors')
    body += scene(care, 'on-light', 'care', seal=False)
    body += scene(newb, 'on-dark', 'new-build')
    body += cta_band('Book a chute cleaning or inspection.')
    page('chutes.html', 'Trash, linen and debris chutes | CARE', 'Trash, linen and debris chutes with ADA compliant doors, steam cleaning, annual inspections and door repairs across Oregon and Washington.', body)

# ---------------------------------------------------------------- BALERS
def balers():
    body = phero('Balers to rent, buy or lease.', 'Vertical, horizontal and two-ram balers, installed and repaired by CARE.', 'Equipment / Balers', None, '',
                 plate('Balers', 'Rent, buy or lease', [('Types', 'Vertical, horizontal, two-ram'), ('Rentals', 'Repairs included'), ('Repairs', '24/7 on site'), ('Install and removal', 'Any make')]))
    kinds = f'''<div class="kicker-line"></div><h2 class="rl">Three baler types</h2>
      <div class="cards3" data-rise data-stagger>
        <div class="cardx"><h3>Vertical balers</h3><p>Sold, rented, installed and repaired.</p></div>
        <div class="cardx"><h3>Horizontal balers</h3><p>Sold, rented, installed and repaired.</p></div>
        <div class="cardx"><h3>Two-ram balers</h3><p>Sold, installed and serviced.</p></div></div>'''
    serv = f'''<div class="split"><div><div class="kicker-line"></div><h2 class="rl">One team for the whole life of the baler</h2></div><div>
      {ticks(['Rent a baler, with repairs and maintenance included', 'Lease a baler together with a compactor', 'Installation and removal of any make or model', '24/7 onsite repairs from fully-equipped service trucks', 'New balers carry a factory warranty, with the option to extend'])}
      <a class="btn btn-green" href="services.html#financing">Financing options</a></div></div>'''
    body += scene(kinds, 'on-steel', 'kinds', seal=False)
    body += scene(serv, '', 'service')
    body += cta_band('Ask about a baler.')
    page('balers.html', 'Balers | CARE', 'Vertical, horizontal and two-ram balers to rent, buy or lease in Oregon and Washington, with installation and 24/7 onsite repairs.', body)

# ---------------------------------------------------------------- POWER KNOT
def power_knot():
    body = phero('The Power Knot LFC digests food waste on site.', 'CARE is the exclusive Power Knot distributor in Oregon and Washington.', 'Equipment / Power Knot',
                 'power-knot-lfc.webp', 'A stainless steel Power Knot LFC digester in a commercial kitchen',
                 plate('Power Knot LFC', 'Food waste biodigester', [('Digests food waste', 'Within 24 hours'), ('Volume reduction', 'Up to 90%'), ('Warranty', 'Three years'), ('Typical payback', 'Within two years')]))
    how = f'''<div class="split" style="align-items:center"><div><div class="kicker-line"></div><h2 class="rl">How it works</h2>
      <p class="lede" style="margin-top:18px" data-rise>The LFC is a fully enclosed aerobic digester. Food waste goes in, and within 24 hours it becomes grey water that flows to normal drainage. It runs 24/7.</p>
      {ticks(['Stainless steel build', 'Touchscreen controls', 'Remote diagnostics and cloud connectivity', 'Plug-and-play installation', 'Multiple sizes'])}</div>
      {fig("video-lfc50.webp","A person holding a container of food scraps beside a stainless kitchen counter","From CARE's film of commissioning a Power Knot LFC 50", ratio="16/9")}</div>'''
    brand = f'''<div class="split"><div><div class="kicker-line"></div><h2 class="rl">About Power Knot</h2></div><div>
      <ul class="list-rows" data-rise data-stagger>
        <li><b>Founded</b><span>2009, in Silicon Valley</span></li>
        <li><b>LFC introduced</b><span>2011</span></li>
        <li><b>Current generation</b><span>LFC-IX, the ninth generation</span></li>
        <li><b>CARE coverage</b><span>Exclusive in Oregon and Washington. Also services Utah, New York, New Jersey and Pennsylvania.</span></li></ul></div></div>'''
    body += scene(how, '', 'how')
    body += scene(brand, 'on-dark', 'brand')
    body += cta_band('See if an LFC fits your kitchen.')
    page('power-knot.html', 'Power Knot LFC biodigester | CARE', 'CARE is the exclusive Power Knot LFC distributor in Oregon and Washington. The LFC digests food waste within 24 hours with up to 90% volume reduction.', body)

# ---------------------------------------------------------------- ABOUT
def about():
    body = phero('In the Northwest since 1977.', 'Compaction And Recycling Equipment, Inc. is based in Clackamas, Oregon, and serves all of Oregon and Washington.', 'About',
                 'compactor-shop.webp', 'A white self-contained compactor with a cart tipper',
                 plate('CARE', 'Clackamas, Oregon', [('Founded', '1977'), ('Experience', 'Over 40 years'), ('Licensed and insured', 'Oregon and Washington'), ('Technicians', 'Factory-trained')]))
    story = f'''<div class="statement"><p class="lw">CARE has looked after commercial waste equipment in the Pacific Northwest since 1977. The same team sells, rents, installs, repairs and maintains it, so one call covers the whole life of a compactor, baler or chute.</p></div>'''
    vals = f'''<div class="kicker-line"></div><h2 class="rl">What you can count on</h2>
      <div class="cards3" data-rise data-stagger>
        <div class="cardx"><h3>Factory-trained technicians</h3><p>Electrical, hydraulic and mechanical repairs done right the first time.</p></div>
        <div class="cardx"><h3>Fully-equipped trucks</h3><p>24/7 onsite repairs, with the parts and tools on board.</p></div>
        <div class="cardx"><h3>A real guarantee</h3><p>CARE stands behind its team, service and products. New products carry a factory warranty you can extend.</p></div></div>'''
    gal = f'''<div class="gal">{fig("alta-install.webp","A telehandler moving equipment across a building site","Equipment moving on a building site","w6")}{fig("delivery-22-carts.webp","A flatbed truck loaded with recycling carts","A delivery of carts","w6")}</div>'''
    body += scene(story, '', 'story')
    body += scene(vals + gal, 'on-steel', 'values', seal=False)
    body += cta_band()
    page('about.html', 'About CARE | Since 1977', 'Compaction And Recycling Equipment, Inc. (CARE), Clackamas, Oregon. Serving the Great Northwest since 1977, licensed and insured in Oregon and Washington.', body)

# ---------------------------------------------------------------- FAQ
def faq():
    body = phero('Questions, answered.', "What property managers and facility teams ask CARE most often.", 'FAQ', None, '', '', acts=False)
    body += scene(f'<div class="split"><div class="sticky-col"><div class="kicker-line"></div><h2 class="rl">Frequently asked</h2><p class="lede" style="margin-top:18px">Something not covered here? Call 503-594-6900.</p></div><div class="faq">{faq_items(FAQ)}</div></div>', '', 'faq', seal=False)
    body += cta_band()
    page('faq.html', 'FAQ | CARE', 'Answers about compactor noise, ANSI safety, chute inspections, rentals, financing, warranties and service area from CARE.', body)

# ---------------------------------------------------------------- CONTACT
def contact():
    body = phero('Talk to CARE.', 'Call for a repair, or send a request and CARE will call you back.', 'Contact', None, '', '', acts=False)
    cb = '''<form class="form" id="callback" data-mail data-subject="Callback request from the website" aria-label="Request a callback">
      <h3 style="margin-bottom:18px">Request a callback</h3>
      <div class="row"><label>Name<input name="Name" autocomplete="given-name" required></label><label>Surname<input name="Surname" autocomplete="family-name"></label></div>
      <label>Email<input type="email" name="Email" autocomplete="email" required></label>
      <label>Message<textarea name="Message"></textarea></label>
      <button class="btn btn-green" type="submit">Request a callback</button>
      <p class="status" role="status" aria-live="polite"></p>
      <p class="note">Sending opens your email app with these details filled in, addressed to info@waste-equipment.com.</p></form>'''
    lines = f'''<div class="quote-grid"><div class="on-light"><div class="kicker-line"></div><h2 class="rl">Reach the team</h2>
      <ul class="contact-lines">
        <li><small>Main line</small><a href="tel:+15035946900">+1 503 594 6900</a></li>
        <li><small>Toll free</small><a href="tel:+18005781405">+1 800 578 1405</a></li>
        <li><small>Email</small><a href="mailto:info@waste-equipment.com">info@waste-equipment.com</a></li>
        <li><small>Street address</small><b>12250 SE Capps Rd., Clackamas, OR 97015</b></li>
        <li><small>Mailing address</small><b>PO Box 1991, Clackamas, OR 97015</b></li></ul>
      <p style="margin-top:24px">Serving all of Oregon and Washington. 24/7 onsite repairs.</p></div>{cb}</div>'''
    body += scene(lines, '', 'contact', seal=False)
    body += scene(f'<div class="quote-grid"><div><div class="kicker-line"></div><h2 class="rl">Request a quote</h2><p class="lede" style="margin-top:18px">For rentals, sales, leases, installations, maintenance plans and Power Knot.</p></div>{quote_form("quote")}</div>', 'on-dark', 'quote-form', rain=True)
    page('contact.html', 'Contact CARE | 503-594-6900', 'Call CARE on 503-594-6900 or 800-578-1405, email info@waste-equipment.com, or visit 12250 SE Capps Rd., Clackamas, OR 97015.', body)

if __name__ == '__main__':
    for fn in (home, services, compactors, chutes, balers, power_knot, about, faq, contact):
        fn()
    print('built', len([f for f in os.listdir(OUT) if f.endswith('.html')]), 'pages')
