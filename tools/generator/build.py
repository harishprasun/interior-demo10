"""Generates every page of the Kalpa Interiors site. Usage: python3 build.py <output-dir>"""
import os, json, shutil
from core import *
from content2 import TEAM, CAREERS, PROJECTS, BLOG, TESTIMONIALS

HOME_FAQ = [('How much does a 3BHK interior cost in ' + B['city'] + '?', 'It depends on scope and materials. A typical 3BHK with modular kitchen, wardrobes, TV unit and false ceiling usually starts in the ₹6–9 lakh range. We share an itemised quote after a site visit.'),
            ('How long does a full home interior take?', 'Most 2BHK and 3BHK projects take 45–75 working days after design sign-off, including factory production and installation.'),
            ('Do you provide 3D designs before work starts?', 'Yes. You approve 3D views of key spaces before production, so there are no surprises.'),
            ('Is there a warranty on modular furniture?', 'Yes. Warranty terms depend on the materials and hardware chosen and are written into your quote.'),
            ('Do you work on rented or under-construction homes?', 'Yes. For rented homes we suggest movable, low-impact solutions. For new builds we coordinate with your builder timeline.'),
            ('How do payments work?', 'Payments are milestone-based: booking, design sign-off, production and handover. Each stage is listed in your agreement.')]


def words(text, base=0.2):
    return ''.join(f'<span class="w"><span style="animation-delay:{base + i * 0.08:.2f}s">{w}</span></span> ' for i, w in enumerate(text.split()))


def team_cards(root, pid, n=4):
    out = ''
    for i, (slug, name, role, bio, _) in enumerate(TEAM[:n]):
        out += (f'<article class="team-card reveal"><a class="tc-photo" href="{L(root, "team/" + slug)}" aria-label="Profile: {esc(role)}"><span class="tc-mono" data-e-img="{pid}.team{i}.photo">{initials(role)}</span></a>'
                f'<div class="tc-body"><h3 data-e="{pid}.team{i}.name">{esc(name)}</h3><p data-e="{pid}.team{i}.role">{esc(role)}</p>'
                f'<div class="tc-social social">{social()}</div></div></article>')
    return out


def testi_cards(root, pid, n=6, video=True):
    out = ''
    for i, (nm, meta, q) in enumerate(TESTIMONIALS[:n]):
        out += (f'<article class="t-card"><span class="sample-flag">Sample review</span><svg class="t-quote" viewBox="0 0 40 30" aria-hidden="true"><path d="M0 30V17C0 7 6 1 16 0v6c-5 1-8 5-8 10h8v14zm24 0V17c0-10 6-16 16-17v6c-5 1-8 5-8 10h8v14z" fill="currentColor"/></svg>'
                f'<blockquote data-e="{pid}.t{i}.q">{esc(q)}</blockquote><div class="who"><span class="avatar" data-e-img="{pid}.t{i}.photo">{initials(nm)}</span>'
                f'<div><strong data-e="{pid}.t{i}.name">{esc(nm)}</strong><span data-e="{pid}.t{i}.meta">{esc(meta)}</span></div></div></article>')
    if video:
        out += (f'<article class="t-card t-video-card"><span class="sample-flag">Sample video</span><div class="t-video reel" data-yt="{B["youtube_reel"]}" data-e-link="{pid}.tvideo">{pic("living-neutral-round", root, alt="Video testimonial cover")}'
                f'<button class="reel-play" type="button" aria-label="Play video testimonial">{icon("play", "icon")}</button></div><div class="who"><span class="avatar">VT</span><div><strong data-e="{pid}.tv.name">Video testimonial</strong><span data-e="{pid}.tv.meta">Add a client video from the dashboard</span></div></div></article>')
    return out


def blog_cards(root, n=3, pid='blog'):
    out = ''
    for i, (slug, title, tag, img, intro, _) in enumerate(BLOG[:n]):
        out += (f'<article class="post-card reveal"><a class="pc-img" href="{L(root, "blog/" + slug)}" tabindex="-1" aria-hidden="true">{pic(img, root, alt="")}<span class="pc-tag">{esc(tag)}</span></a>'
                f'<div class="pc-body"><p class="pc-meta">{icon("cal")}<span>Studio journal</span><span class="dot"></span><span>{esc(tag)}</span></p><h3><a href="{L(root, "blog/" + slug)}">{esc(title)}</a></h3>'
                f'<p>{esc(intro)}</p><a class="link-arrow" href="{L(root, "blog/" + slug)}" aria-label="Read: {esc(title)}">Read article {icon("arrow")}</a></div></article>')
    return out


def project_cards(root, pid, n=6):
    out = ''
    for i, (slug, title, cat, loc, scope, hero, *_r) in enumerate(PROJECTS[:n]):
        out += (f'<article class="proj-card reveal"><a href="{L(root, "projects/" + slug)}">{pic(hero, root, ekey=f"{pid}.proj{i}.img")}'
                f'<span class="pj-num">{i + 1:02d}</span><span class="pj-body"><span class="pj-cat">{esc(cat)}</span><strong data-e="{pid}.proj{i}.t">{esc(title)}</strong>'
                f'<span class="pj-loc">{icon("pin")}{esc(loc)}, <span data-bind="city">{esc(B["city"])}</span></span><span class="pj-go">View project {icon("arrow")}</span></span></a></article>')
    return out


PRICES = [('Essential', '1 BHK', '3.5', 'Modular kitchen (straight or L-shape)|2 wardrobes with lofts|TV unit|Basic false ceiling in living', False),
          ('Signature', '2 BHK', '5.9', 'Modular kitchen with tall unit|3 wardrobes and lofts|TV unit and crockery unit|False ceiling with cove lights|Pooja unit', True),
          ('Luxe', '3 BHK', '8.9', 'Premium kitchen with island option|Walk-in or sliding wardrobes|Feature walls and panelling|Full false ceiling and lighting plan|Pooja, crockery and foyer units', False)]


def price_cards(root, pid):
    out = ''
    for n, (t, b, a, items, feat) in enumerate(PRICES):
        lis = ''.join(f'<li>{icon("check")}<span>{esc(x)}</span></li>' for x in items.split('|'))
        out += (f'<article class="price{" featured" if feat else ""} reveal">{"<span class=ribbon>Most chosen</span>" if feat else ""}<span class="tier" data-e="{pid}.p{n}.tier">{t}</span>'
                f'{E("h3", f"{pid}.p{n}.b", b)}<p class="amt"><small>from </small>₹<span data-e="{pid}.p{n}.amt">{a}</span> L<small> onwards</small></p><ul data-e-list="{pid}.p{n}.list">{lis}</ul>'
                f'{btn(L(root, "consultation"), "Get my estimate", "primary" if feat else "outline")}</article>')
    return out


# ======================= HOME =======================
def home_body(root):
    pid = 'home'
    slides = [('living-coffered', 'living-coffered', 'Transform your space into timeless beauty', 'View our work', 'projects'),
              ('kitchen-marble-island', 'kitchen-marble-island', 'Kitchens designed for the way India cooks', 'Explore kitchens', 'home-interior/modular-kitchen-design'),
              ('office-lounge-ceiling', 'office-lounge-ceiling', 'Workspaces that people enjoy coming to', 'See office interiors', 'office-interior')]
    sl = ''
    for i, (img, _, title, cta_l, link) in enumerate(slides):
        sl += (f'<div class="slide{" is-active" if i == 0 else ""}" data-slide="{i}" aria-roledescription="slide" aria-label="{i + 1} of 3"{"" if i == 0 else " aria-hidden=true"}>'
               f'<div class="slide-media"{" data-hero-media" if i == 0 else ""}>{pic(img, root, alt="" if i else IMG[img]["alt"], ekey=f"home.hero.s{i}.img", priority=(i == 0))}</div>'
               f'<div class="wrap slide-inner"><span class="hero-eyebrow" data-e="home.hero.s{i}.eb">Interior design studio · <span data-bind="city">{esc(B["city"])}</span></span>'
               f'<{"h1" if i == 0 else "p"} class="hero-title split-words" data-e="home.hero.s{i}.title">{words(title)}</{"h1" if i == 0 else "p"}>'
               f'{btn(L(root, link), cta_l, "primary", f"home.hero.s{i}.cta")}</div></div>')
    dots = ''.join(f'<button type="button" class="h-dot{" on" if i == 0 else ""}" data-go="{i}" aria-label="Show slide {i + 1}"><span>{i + 1:02d}</span></button>' for i in range(3))
    badge = ('<div class="hero-badge" aria-hidden="true"><svg viewBox="0 0 120 120"><defs><path id="circ" d="M60 60m-46 0a46 46 0 1192 0a46 46 0 11-92 0"/></defs>'
             '<text><textPath href="#circ">HOME · OFFICE · COMMERCIAL · INTERIORS · </textPath></text></svg><span class="hb-core">' + icon('spark') + '</span></div>')

    # ---- about intro ----
    about = f'''<section class="section about-sec" data-section="home.about"><div class="wrap about-grid">
<div class="about-media reveal"><div class="am-arch">{pic('living-wood-panel', root, ekey='home.about.img1')}</div><div class="am-small">{pic('pooja-brass-lamp', root, ekey='home.about.img2')}</div>
<div class="am-stamp"><strong data-e="home.about.stamp.v">3D</strong><span data-e="home.about.stamp.l">designs before production</span></div><span class="am-lines" aria-hidden="true"></span></div>
<div class="about-copy">{eyebrow('home.about.eyebrow', 'About our studio')}{E('h2', 'home.about.title', 'We design interiors that feel personal, practical and lasting', 'reveal-text')}
{E('p', 'home.about.p1', 'From a single modular kitchen to a full office floor, we plan every space around how you live and work, then build it with the same care we put into the drawings.', 'lead')}
{E('p', 'home.about.p2', 'Designers, carpenters, electricians and painters work under one plan, so what you approve in 3D is what you see on handover day.')}
<ul class="tick-list"><li>{icon('check')}<span data-e="home.about.l0">Itemised, transparent quotes</span></li><li>{icon('check')}<span data-e="home.about.l1">Factory-finished modular units</span></li><li>{icon('check')}<span data-e="home.about.l2">One accountable project manager</span></li><li>{icon('check')}<span data-e="home.about.l3">Written timeline and milestones</span></li></ul>
<div class="about-foot">{btn(L(root, 'about'), 'More about us', 'dark')}<div class="sig"><span class="sig-name" data-bind="owner">{esc(B['owner'])}</span><span class="sig-role">Principal Designer</span></div>
<a class="about-call" data-link="tel" href="{tel()}"><span class="ac-ic">{icon('phone')}</span><span><small>Call for a consultation</small><strong data-bind="phone">{esc(B['phone'])}</strong></span></a></div></div></div></section>'''

    trust = f'''<section class="trust" data-section="home.trust" aria-label="Highlights"><div class="wrap trust-row">
<p class="trust-lead" data-e="home.trust.lead">What every client gets</p>
<div class="trust-items">{''.join(f'<div class="trust-item"><strong data-stat="stat_{n + 1}_value" data-e="home.trust.{n}.v">{v}</strong><span data-stat="stat_{n + 1}_label" data-e="home.trust.{n}.l">{l}</span></div>' for n, (v, l) in enumerate([('Free', 'Design consultation'), ('3D', 'Views before production'), ('45', 'Day 2BHK delivery*'), ('100%', 'Itemised quotes')]))}</div>
<div class="materials" aria-label="Materials we specify"><div class="mat-track">{''.join(f'<span>{icon("spark")}{m}</span>' for m in ['BWP plywood', 'Soft-close hardware', 'Quartz counters', 'Acrylic shutters', 'Gypsum ceilings', 'LED cove lighting', 'Veneer panelling', 'Toughened glass'] * 2)}</div></div></div></section>'''

    # ---- services: solutions for every corner ----
    svc = ''
    for i, (g, n, ic, items, _) in enumerate(GROUPS):
        img = ['living-wood-tv-wall', 'office-glass-corridor', 'cafe-seating'][i]
        svc += (f'<article class="svc-card reveal"><a href="{L(root, g)}"><div class="svc-img">{pic(img, root, ekey=f"home.svc{i}.img")}</div><span class="svc-num">0{i + 1}</span>'
                f'<div class="svc-body"><span class="svc-ic">{icon(ic)}</span><h3 data-e="home.svc{i}.t">{esc(n)}</h3><p data-e="home.svc{i}.d">{esc(GROUP_BLURB[g])}</p>'
                f'<span class="svc-meta">{len(items)} services</span><span class="link-arrow">Learn more {icon("arrow")}</span></div></a></article>')
    services = f'''<section class="section pattern-deco" data-section="home.services"><div class="wrap">
<div class="head-row">{sec_head('home', 'services', 'Our services', 'Solutions for every corner of your space')}{btn(L(root, 'services'), 'View all services', 'outline')}</div>
<div class="svc-grid">{svc}</div></div></section>'''

    # ---- why us with progress bars ----
    bars = [('Design & 3D approval', 20), ('Factory production', 45), ('Installation & finishing', 35)]
    bh = ''.join(f'<div class="bar-row"><div class="bar-top"><span data-e="home.why.b{i}.l">{l}</span><span class="bar-val"><span data-e="home.why.b{i}.v">{v}</span>%</span></div><div class="bar"><span style="--v:{v}%"></span></div></div>' for i, (l, v) in enumerate(bars))
    whyus = f'''<section class="section dark why-sec" data-section="home.whyus"><div class="wrap why-grid">
<div class="why-media reveal"><div class="wm-a">{pic('kitchen-oak-island', root, ekey='home.whyus.img1')}</div><div class="wm-b">{pic('bed-glass-suite', root, ekey='home.whyus.img2')}</div><span class="wm-frame" aria-hidden="true"></span></div>
<div>{sec_head('home', 'whyus', 'Why us', 'Where the time goes in a typical 60-day home project', 'We share a written schedule on day one. This is how a typical full-home project is split, so you always know what stage you are in.', light=True)}
<div class="bars">{bh}</div><p class="note-light" data-e="home.whyus.note">Typical split for a 2BHK or 3BHK. Your schedule is written into your agreement.</p></div></div></section>'''

    feats = [('cube', 'Fast, planned delivery', 'Modular units are produced in parallel with site work to save weeks.'),
             ('ruler', 'Precise execution', 'Laser measurements and shop drawings for a clean, gap-free fit.'),
             ('plan', 'Finely planned', 'Every socket, light and shelf is placed on drawings before work starts.'),
             ('style', 'Design that lasts', 'Timeless palettes and durable materials chosen for Indian conditions.')]
    fh = ''.join(f'<article class="feat reveal"><span class="feat-ic">{icon(i)}</span><span class="feat-n">0{n + 1}</span><h3 data-e="home.feat{n}.t">{t}</h3><p data-e="home.feat{n}.d">{d}</p></article>' for n, (i, t, d) in enumerate(feats))
    features = f'''<section class="section" data-section="home.features"><div class="wrap">
{sec_head('home', 'features', 'Why choose us', 'A behind-the-scenes look at how we work', center=True)}<div class="feat-grid">{fh}</div></div></section>'''

    # ---- portfolio preview ----
    port_keys = ['kitchen-oak-island', 'pooja-mandap', 'wardrobe-walkin', 'living-wood-tv-wall', 'kitchen-blue-wood', 'pooja-brass-lamp', 'bed-glass-suite', 'kitchen-marble-island', 'wardrobe-tall-unit', 'bed-luxe-rug']
    tabs = [('all', 'All'), ('kitchen', 'Modular Kitchen'), ('pooja', 'Pooja Shelves'), ('wardrobe', 'Wardrobe'), ('living', 'Living'), ('bedroom', 'Bedroom')]
    tabh = ''.join(f'<button class="tab" type="button" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{n}</button>' for k, n in tabs)
    portfolio = f'''<section class="section sand" data-section="home.portfolio" id="portfolio"><div class="wrap">
{sec_head('home', 'portfolio', 'Selected work', 'A curated look at recent spaces', center=True)}
<div class="tabs" role="group" aria-label="Filter portfolio">{tabh}</div>{gallery_grid(root, port_keys, 'home.portfolio')}
<p class="center-cta">{btn(L(root, 'portfolio'), 'See the full portfolio', 'outline')}</p></div></section>'''

    steps = [('measure', 'Strategy & planning', 'We visit, measure and understand how you live, your style and your budget.'),
             ('cube', 'Concept design', 'Layouts, materials and realistic 3D views, refined with you until it feels right.'),
             ('factory', 'Production', 'Modular units are made in a controlled factory for a precise, durable finish.'),
             ('key', 'Install & handover', 'Our team installs, cleans and walks you through every detail at handover.')]
    sth = ''.join(f'<article class="step reveal"><span class="step-n">0{n + 1}</span><span class="step-ic">{icon(i)}</span><h3 data-e="home.step{n}.t">{t}</h3><p data-e="home.step{n}.d">{d}</p></article>' for n, (i, t, d) in enumerate(steps))
    process = f'''<section class="section" data-section="home.process"><div class="wrap">
<div class="head-row">{sec_head('home', 'process', 'Work process', 'Four clear steps from idea to handover')}{btn(L(root, 'process'), 'Our process in detail', 'outline')}</div>
<div class="steps">{sth}</div></div></section>'''

    projects = f'''<section class="section dark pattern-grid" data-section="home.projects"><div class="wrap">
<div class="head-row">{sec_head('home', 'projects', 'Our projects', 'Design made real: our latest projects', light=True)}{btn(L(root, 'projects'), 'All projects', 'outline-light')}</div>
<div class="proj-grid">{project_cards(root, 'home')}</div><p class="note-light" style="margin-top:18px">Demo showcase using licensed stock photos. Replace with your completed projects from the dashboard.</p></div></section>'''

    reel = f'''<section class="reel-sec" data-section="home.reel"><div class="wrap">
<div class="reel-card reveal"><div class="reel" data-yt="{B['youtube_reel']}" data-e-link="home.reel.video">{pic('living-panoramic', root, alt='Showreel cover: panoramic living room', ekey='home.reel.poster')}<button class="reel-play" type="button" aria-label="Play showreel video">{icon('play', 'icon')}<span class="ring"></span></button></div>
<div class="reel-copy">{eyebrow('home.reel.eyebrow', 'Signature showreel', True)}{E('h2', 'home.reel.title', 'Ready to start a new project with <span data-bind="name">' + esc(B['name']) + '</span>?', 'reveal-text')}{btn(L(root, 'contact'), 'Contact us', 'primary')}<span class="reel-note">Demo video · replace it from the dashboard</span></div></div></div></section>'''

    testimonials = f'''<section class="section" data-section="home.testimonials"><div class="wrap">
<div class="head-row">{sec_head('home', 'testimonials', 'Testimonials', 'Check what our clients are talking about')}<div class="t-nav"><button type="button" class="t-prev" aria-label="Previous testimonials">‹</button><button type="button" class="t-next" aria-label="Next testimonials">›</button></div></div>
<p class="notice" data-sample-note>These are sample testimonials for the demo. Replace them with real client reviews from the dashboard.</p>
<div class="t-track" tabindex="0" aria-label="Testimonials, scroll sideways">{testi_cards(root, 'home', 3)}</div></div></section>'''

    team = f'''<section class="section sand" data-section="home.team"><div class="wrap">
<div class="head-row">{sec_head('home', 'team', 'Our team', 'Meet the people behind your project')}{btn(L(root, 'team'), 'View the team', 'outline')}</div>
<div class="team-grid">{team_cards(root, 'home')}</div><p class="notice" style="margin-top:20px">Team names and photos are placeholders. Add your own from the dashboard.</p></div></section>'''

    counters = f'''<section class="counters" data-section="home.counters"><div class="wrap cnt-row">
{''.join(f'<div class="cnt"><strong><span class="count" data-to="{v}" data-e="home.cnt{n}.v">{v}</span><sup>{s}</sup></strong><span data-e="home.cnt{n}.l">{l}</span></div>' for n, (v, s, l) in enumerate([(40, '+', 'Interior services'), (3, '', 'Design studios: home, office, commercial'), (8, '', 'Step process, start to handover'), (1, '', 'Accountable project manager')]))}</div></section>'''

    pricing = f'''<section class="section" data-section="home.pricing"><div class="wrap">
{sec_head('home', 'pricing', 'Packages', 'Indicative starting prices', 'Every home is different. These starting points help you plan; your final quote is itemised after a site visit.', center=True)}
<div class="price-grid">{price_cards(root, 'home')}</div><p class="price-note" data-e="home.pricing.note">Prices are indicative, exclusive of civil work, appliances and GST, and depend on size, materials and finishes.</p></div></section>'''

    appoint = f'''<section class="appoint" data-section="home.appoint"><div class="wrap appoint-row reveal">
<div class="ap-thumb">{pic('kitchen-white-island', root, alt='', ekey='home.appoint.img')}</div>
<div class="ap-copy">{E('h2', 'home.appoint.title', 'Ready to make an impression with your space?')}{E('p', 'home.appoint.text', 'Book a free consultation at your home, office or our studio.')}</div>
<div class="ap-actions">{btn(L(root, 'consultation'), 'Start project', 'dark')}<a class="ap-phone" data-link="tel" href="{tel()}">{icon('phone')}<span data-bind="phone">{esc(B['phone'])}</span></a></div></div></section>'''

    faq = f'''<section class="section" data-section="home.faq"><div class="wrap faq-grid">
<div class="faq-side">{sec_head('home', 'faq', 'FAQ', 'Questions about your interior project')}<div class="faq-img reveal">{pic('living-mirror-arch', root, ekey='home.faq.img')}</div></div>
<div>{faq_html('home', HOME_FAQ)}<p style="margin-top:22px"><a class="link-arrow" href="{L(root, 'faq')}">More questions answered {icon('arrow')}</a></p></div></div></section>'''

    blog = f'''<section class="section sand" data-section="home.blog"><div class="wrap">
<div class="head-row">{sec_head('home', 'blog', 'From our journal', 'Sharing what we learn on every project')}{btn(L(root, 'blog'), 'View all articles', 'outline')}</div>
<div class="post-grid">{blog_cards(root)}</div></div></section>'''

    areas = ''.join(f'<li>{esc(a)}</li>' for a in B['areas'])
    insta = ['living-macrame', 'kitchen-pendant-sink', 'pooja-lamp-tiers', 'bed-boho-plants', 'dining-plants', 'bath-freestanding']
    ins = ''.join(f'<a href="#" data-link="instagram" target="_blank" rel="noopener" class="ig-item shield" aria-label="Open our Instagram">{pic(k, root, ekey=f"home.ig{i}")}<span class="ig-ov">{icon("ig")}</span></a>' for i, k in enumerate(insta))
    area_sec = f'''<section class="section pattern-deco" data-section="home.areas"><div class="wrap areas-grid">
<div>{eyebrow('home.areas.eyebrow', 'Service areas')}{E('h2', 'home.areas.title', 'Interiors across <span data-bind="city">' + esc(B['city']) + '</span>', 'reveal-text')}{E('p', 'home.areas.text', 'We work across the city and nearby towns. Not listed? Message us; we travel for larger projects.', 'lead')}</div>
<ul class="chips" data-bind-list="areas">{areas}</ul></div></section>
<section class="section ig-sec" data-section="home.instagram"><div class="wrap">{sec_head('home', 'ig', 'Follow along', 'Fresh from site, every week', center=True)}<div class="insta">{ins}</div></div></section>'''

    contact = f'''<section class="section dark contact-sec" data-section="home.contact" id="enquiry"><div class="wrap contact-grid">
<div class="form-card">{eyebrow('home.contact.eyebrow', 'Book a consultation')}{E('h2', 'home.contact.title', 'Tell us about your space')}{contact_form(root, 'home')}</div>
<div class="contact-side">{E('h3', 'home.contact.side', 'Prefer to talk?')}{contact_list()}{map_block()}</div></div></section>'''

    return f'''<section class="hero" data-section="home.hero" aria-roledescription="carousel" aria-label="Featured interiors">
<div class="slides" data-slider>{sl}</div>
<svg class="hero-geo" viewBox="0 0 600 600" aria-hidden="true"><g fill="none" stroke="currentColor"><path d="M300 20a280 280 0 01280 280v280H20V300A280 280 0 01300 20z"/><path d="M300 90a210 210 0 01210 210v280H90V300A210 210 0 01300 90z"/><path d="M300 160a140 140 0 01140 140v280H160V300a140 140 0 01140-140z"/></g></svg>
{badge}<div class="hero-ui"><div class="wrap hero-ui-row"><div class="h-dots" role="group" aria-label="Choose slide">{dots}</div><div class="h-arrows"><button type="button" class="h-prev" aria-label="Previous slide">{icon('arrow')}</button><button type="button" class="h-next" aria-label="Next slide">{icon('arrow')}</button></div></div><span class="h-progress"><span></span></span></div>
<a class="scroll-cue" href="#after-hero" aria-label="Scroll to content"><span></span></a></section>
<div id="after-hero"></div>
{trust}{about}{services}{whyus}{features}{portfolio}{process}{projects}{reel}{testimonials}{team}{counters}{pricing}{appoint}{faq}{blog}{area_sec}{contact}'''


def build():
    reg('home', '', 'Home', 'Main')
    page('home', '', 'Home', f'{B["name"]} designs modular kitchens, wardrobes, home, office and commercial interiors in {B["city"]}, Tamil Nadu. Book a free design consultation.', home_body, faqs=HOME_FAQ, og_img='living-coffered', body_cls='is-home')

    # ---------- ABOUT ----------
    def about(root):
        pid = 'about'
        vals = [('home', 'People first', 'We design around routines, rituals and the way your family uses each room.'), ('shield', 'Honest materials', 'We specify what goes into your space and write it into the quote.'), ('clock', 'Respect for time', 'Clear milestones, regular updates and on-site supervision.'), ('compass', 'Rooted in place', 'Designs that suit the climate, light and culture of Tamil Nadu.')]
        v = ''.join(f'<article class="feat reveal"><span class="feat-ic">{icon(i)}</span><span class="feat-n">0{n + 1}</span><h3 data-e="about.v{n}.t">{t}</h3><p data-e="about.v{n}.d">{d}</p></article>' for n, (i, t, d) in enumerate(vals))
        return page_hero(root, pid, [('About Us', 'about')], 'About us', 'A hands-on studio for homes, offices and commercial spaces.', 'living-neutral-round') + f'''
<section class="section" data-section="about.story"><div class="wrap about-grid"><div class="about-media reveal"><div class="am-arch">{pic('kitchen-oak-island', root, ekey='about.story.img')}</div><div class="am-small">{pic('living-plants-reading', root, ekey='about.story.img2')}</div><span class="am-lines" aria-hidden="true"></span></div>
<div class="about-copy">{eyebrow('about.story.eyebrow', 'Our story')}{E('h2', 'about.story.title', 'A studio built on listening', 'reveal-text')}{E('p', 'about.story.p1', '<span data-bind="name">' + esc(B['name']) + '</span> is an interior design and execution studio based in <span data-bind="city">' + esc(B['city']) + '</span>. We bring designers, carpenters, electricians and painters together under one plan, so that what you approve in 3D is what you get on site.', 'lead')}{E('p', 'about.story.p2', 'Edit this paragraph from the dashboard to share your founding story, your team and what makes your studio different. Avoid claims you cannot support, such as awards or years in business, unless they are true.')}
<div class="about-foot"><div class="sig"><span class="sig-name" data-bind="owner">{esc(B['owner'])}</span><span class="sig-role">Principal Designer</span></div></div></div></div></section>
<section class="section sand" data-section="about.values"><div class="wrap">{sec_head(pid, 'values', 'What we value', 'Principles behind every project', center=True)}<div class="feat-grid">{v}</div></div></section>
<section class="section" data-section="about.team"><div class="wrap"><div class="head-row">{sec_head(pid, 'team', 'Our team', 'The people you will work with')}{btn(L(root, 'team'), 'Meet the team', 'outline')}</div><div class="team-grid">{team_cards(root, pid)}</div></div></section>
<section class="section dark" data-section="about.process"><div class="wrap">{sec_head(pid, 'process', 'How we work', 'From first visit to final handover', 'Our eight-step process keeps every decision visible and every rupee accounted for.', light=True)}<p>{btn(L(root, 'process'), 'See our process', 'primary')}</p></div></section>''' + cta(root, pid)
    reg('about', 'about', 'About Us', 'Main')
    page('about', 'about', 'About Us', f'Learn about {B["name"]}, an interior design and execution studio in {B["city"]} for homes, offices and commercial spaces.', about, crumbs=[('About Us', 'about')], hub='about-menu')

    # ---------- TEAM ----------
    def team(root):
        pid = 'team'
        return page_hero(root, pid, [('Our Team', 'team')], 'Our team', 'Designers, planners and site experts working as one team.', 'office-meeting-team') + f'''
<section class="section" data-section="team.list"><div class="wrap"><p class="notice" style="margin-bottom:24px">Team names and photos are placeholders for the demo. Replace them with your team from the dashboard.</p><div class="team-grid">{team_cards(root, pid)}</div></div></section>''' + cta(root, pid)
    reg('team', 'team', 'Our Team', 'Main')
    page('team', 'team', 'Our Team', f'Meet the design and project team at {B["name"]}, {B["city"]}: principal designer, project manager, interior architect and 3D visualiser.', team, crumbs=[('Our Team', 'team')], og_img='office-meeting-team', hub='about-menu')
    for i, (slug, name, role, bio, skills) in enumerate(TEAM):
        def td(root, i=i, slug=slug, name=name, role=role, bio=bio, skills=skills):
            pid = 'team.' + slug
            sk = ''.join(f'<li>{icon("check")}<span data-e="{pid}.sk{j}">{esc(s)}</span></li>' for j, s in enumerate(skills))
            others = ''.join(f'<li><a href="{L(root, "team/" + s2)}">{icon("user")}{esc(r2)}</a></li>' for s2, n2, r2, *_x in TEAM if s2 != slug)
            return page_hero(root, pid, [('Our Team', 'team'), (role, 'team/' + slug)], role, 'Team profile', 'office-meeting-team') + f'''
<section class="section" data-section="{pid}.profile"><div class="wrap profile-grid"><div class="profile-photo reveal"><span class="tc-mono big" data-e-img="{pid}.photo">{initials(role)}</span></div>
<div>{eyebrow(pid + '.eb', esc(role))}{E('h2', pid + '.name', esc(name))}{E('p', pid + '.bio', esc(bio) + ' Add a fuller biography, qualifications and favourite projects from the dashboard.', 'lead')}
<h3 class="h-sm">Focus areas</h3><ul class="tick-list">{sk}</ul><div class="social" style="margin-top:20px">{social()}</div></div></div></section>
<section class="section sand" data-section="{pid}.more"><div class="wrap"><h2 class="h-md">More of the team</h2><ul class="related">{others}</ul></div></section>''' + cta(root, pid)
        reg('team/' + slug, 'team/' + slug, role, 'Team')
        page('team/' + slug, 'team/' + slug, f'{role} – Team', f'{role} at {B["name"]}, {B["city"]}. {bio}', td, crumbs=[('Our Team', 'team'), (role, 'team/' + slug)], og_img='office-meeting-team', hub='about-menu')

    # ---------- CAREERS ----------
    def careers(root):
        pid = 'careers'
        rows = ''.join(f'<article class="job reveal"><div><span class="job-type">{esc(t)}</span><h3><a href="{L(root, "careers/" + s)}">{esc(n)}</a></h3><p>{esc(sm)}</p></div><div class="job-meta"><span>{icon("brief")}{esc(exp)}</span><span>{icon("pin")}<span data-bind="city">{esc(B["city"])}</span></span>{btn(L(root, "careers/" + s), "View role", "outline")}</div></article>' for s, n, t, exp, sm, *_x in CAREERS)
        return page_hero(root, pid, [('Careers', 'careers')], 'Careers', 'Join a studio that cares about craft, clients and each other.', 'office-imac-desk') + f'''
<section class="section" data-section="careers.list"><div class="wrap">{sec_head(pid, 'list', 'Open roles', 'Current openings')}<div class="jobs">{rows}</div>
<p class="notice" style="margin-top:22px">Sample openings for the demo. Edit or hide this section from the dashboard.</p></div></section>''' + cta(root, pid)
    reg('careers', 'careers', 'Careers', 'Main')
    page('careers', 'careers', 'Careers', f'Careers at {B["name"]}, {B["city"]}: interior designer, site supervisor and 3D visualiser roles.', careers, crumbs=[('Careers', 'careers')], og_img='office-imac-desk', hub='about-menu')
    for slug, name, typ, exp, summ, resp, req in CAREERS:
        def cd(root, slug=slug, name=name, typ=typ, exp=exp, summ=summ, resp=resp, req=req):
            pid = 'careers.' + slug
            r1 = ''.join(f'<li>{icon("check")}<span data-e="{pid}.r{i}">{esc(x)}</span></li>' for i, x in enumerate(resp))
            r2 = ''.join(f'<li>{icon("check")}<span data-e="{pid}.q{i}">{esc(x)}</span></li>' for i, x in enumerate(req))
            return page_hero(root, pid, [('Careers', 'careers'), (name, 'careers/' + slug)], name, f'{typ} · {exp} experience', 'office-imac-desk') + f'''
<section class="section" data-section="{pid}.body"><div class="wrap detail-grid"><div class="prose">{E('p', pid + '.summary', esc(summ), 'lead')}<h2>What you will do</h2><ul class="tick-list">{r1}</ul><h2>What we look for</h2><ul class="tick-list">{r2}</ul></div>
<aside class="side-card"><h3>Apply for this role</h3><p>Send your CV and portfolio by email or WhatsApp with the role name in the subject.</p><a class="btn btn-primary btn-block" data-link="mailto" href="mailto:{B['email']}"><span>Email your CV</span>{icon('mail', 'icon')}</a>{wa_btn('Ask on WhatsApp')}<dl class="facts"><dt>Type</dt><dd>{esc(typ)}</dd><dt>Experience</dt><dd>{esc(exp)}</dd><dt>Location</dt><dd data-bind="city">{esc(B['city'])}</dd></dl></aside></div></section>'''
        reg('careers/' + slug, 'careers/' + slug, name, 'Careers')
        page('careers/' + slug, 'careers/' + slug, f'{name} – Careers', f'{name} job at {B["name"]}, {B["city"]}: {summ}'[:158], cd, crumbs=[('Careers', 'careers'), (name, 'careers/' + slug)], og_img='office-imac-desk', hub='about-menu')

    # ---------- SERVICES overview ----------
    def services(root):
        pid = 'services'
        out = ''
        for g, gname, gicon, items, feat in GROUPS:
            li = ''.join(f'<li><a href="{L(root, g + "/" + s[0])}"><span class="ic">{icon(s[2])}</span><span>{esc(s[1])}</span>{icon("arrow", "icon go")}</a></li>' for s in items)
            out += f'<div class="svc-block reveal"><a class="svc-block-head" href="{L(root, g)}">{pic(GROUP_IMG[g], root, alt="")}<span><span class="eyebrow light">{len(items)} services</span><strong>{esc(gname)}</strong></span></a><ul class="svc-list">{li}</ul></div>'
        return page_hero(root, pid, [('Services', 'services')], 'Our services', 'Forty services across home, office and commercial interiors.', 'kitchen-marble-island') + f'<section class="section" data-section="services.list"><div class="wrap"><h2 class="sr-only">All services</h2><div class="svc-blocks">{out}</div></div></section>' + cta(root, pid)
    reg('services', 'services', 'All Services', 'Main')
    page('services', 'services', 'Interior Design Services', f'All interior services by {B["name"]} in {B["city"]}: 14 home, 13 office and 13 commercial interior services.', services, crumbs=[('Services', 'services')], og_img='kitchen-marble-island', hub='projects-menu')

    # ---------- SERVICE HUBS + DETAIL ----------
    for gi, (g, gname, gicon, items, feat) in enumerate(GROUPS):
        ctx = None if g == 'home-interior' else (OFFICE_CTX if g == 'office-interior' else COM_CTX)

        def hub(root, g=g, gname=gname, items=items, gi=gi):
            pid = g
            cards = ''
            for i, s in enumerate(items):
                k = pick(s[3], 1, i + gi)[0]
                cards += (f'<article class="svc-card small reveal"><a href="{L(root, g + "/" + s[0])}"><div class="svc-img">{pic(k, root)}</div><span class="svc-num">{i + 1:02d}</span>'
                          f'<div class="svc-body"><span class="svc-ic">{icon(s[2])}</span><h3>{esc(s[1])}</h3><p>{esc(s[4])}</p><span class="link-arrow">View service {icon("arrow")}</span></div></a></article>')
            intro = {'home-interior': 'Complete home interiors, room by room or all at once: kitchens, wardrobes, living, bedrooms, bathrooms and the services that tie them together.',
                     'office-interior': 'Workspaces that help teams focus and collaborate, delivered turnkey: glazing, ceilings, flooring, lighting, HVAC, security and AV.',
                     'commercial-interior': 'Showrooms, cafés, clinics, gyms and retail spaces designed to welcome customers and stand up to daily use.'}[g]
            return page_hero(root, pid, [(gname, g)], gname + ' in ' + B['city'], intro, GROUP_IMG[g]) + f'<section class="section" data-section="{pid}.list"><div class="wrap">{sec_head(pid, "list", "Services", "Everything under one roof", center=True)}<div class="svc-grid three">{cards}</div></div></section>' + cta(root, pid)
        reg(g, g, gname, gname)
        page(g, g, f'{gname} Services in {B["city"]}', {'home-interior': f'Home interior design in {B["city"]}: modular kitchens, wardrobes, TV units, living rooms, bedrooms, bathrooms, painting and more.', 'office-interior': f'Office interior fit-outs in {B["city"]}: glazing, false ceilings, flooring, CCTV, access control, HVAC, partitions, lighting and AV.', 'commercial-interior': f'Commercial interiors in {B["city"]} for showrooms, cafés, clinics and retail: ceilings, flooring, glazing, lighting, security and fire safety.'}[g], hub, crumbs=[(gname, g)], og_img=GROUP_IMG[g], hub=g)
        for si, s in enumerate(items):
            slug, name, ic, cats, short, intro, incl = s[:7]
            if ctx is None:
                faqs = s[7]
            else:
                faqs = [(f'What does {name} include for {ctx["where"].split(",")[0]}?', f'Our {name} scope covers ' + ', '.join(x.lower() for x in incl[:3]) + ', and more, tailored to your site.')] + ctx['faqs'][:2]
            path = g + '/' + slug
            imgs = pick(cats, 6, si * 2 + gi)

            def detail(root, g=g, gname=gname, slug=slug, name=name, ic=ic, short=short, intro=intro, incl=incl, faqs=faqs, imgs=imgs, items=items, ctx=ctx, si=si):
                pid = f'{g}.{slug}'
                ctxline = '' if ctx is None else f'<p data-e="{pid}.ctx">For {ctx["where"]}, we plan {name} work around how {ctx["who"]} use the space, working hours, safety rules and building guidelines, so the result looks premium and performs every day.</p>'
                inc = ''.join(f'<li><span class="inc-n">{i + 1:02d}</span><span data-e="{pid}.inc{i}">{esc(x)}</span></li>' for i, x in enumerate(incl))
                side = ''.join(f'<li{" class=on" if x[0] == slug else ""}><a href="{L(root, g + "/" + x[0])}"{" aria-current=page" if x[0] == slug else ""}>{esc(x[1])}{icon("arrow")}</a></li>' for x in items)
                proc = [('Site visit', 'Measurements, photos and a conversation about needs and budget.'), ('Design & quote', 'Drawings, material options and an itemised quote.'), ('Execution', 'Scheduled work with a site supervisor and regular updates.'), ('Handover', 'Quality checks, cleaning and a walkthrough.')]
                pr = ''.join(f'<article class="step"><span class="step-n">0{i + 1}</span>{E("h3", f"{pid}.s{i}.t", t)}{E("p", f"{pid}.s{i}.d", d)}</article>' for i, (t, d) in enumerate(proc))
                gal = imgs[2:6] if len(set(imgs[2:6])) > 1 else imgs
                title = name + (' for ' + ('Offices' if g == 'office-interior' else 'Commercial Spaces') if ctx else '')
                return page_hero(root, pid, [(gname, g), (name, g + '/' + slug)], title, short, imgs[0]) + f'''
<section class="section" data-section="{pid}.intro"><div class="wrap detail-grid"><div>
<div class="detail-img reveal">{pic(imgs[1], root, ekey=pid + '.intro.img')}</div>
{eyebrow(pid + '.intro.eyebrow', gname)}{E('h2', pid + '.intro.title', 'About our ' + esc(name) + ' service', 'reveal-text')}{E('p', pid + '.intro.p', esc(intro), 'lead')}{ctxline}
<h3 class="h-sm">What is included</h3><ul class="inc-grid">{inc}</ul>
<h3 class="h-sm">{esc(name)} ideas</h3>{gallery_grid(root, gal, pid, caps=False, layout='four')}
<h3 class="h-sm">How the work happens</h3><div class="steps compact">{pr}</div>
<h3 class="h-sm">{esc(name)}: common questions</h3>{faq_html(pid, faqs)}</div>
<aside class="sidebar"><div class="side-card"><h3>{esc(gname)}</h3><ul class="side-links">{side}</ul></div>
<div class="side-card dark"><span class="eyebrow light">Need help?</span><h3>Talk to a designer</h3><p>Free consultation and an itemised estimate for {esc(name.lower())}.</p><a class="btn btn-primary btn-block" href="{L(root, 'consultation')}"><span>Get a quote</span>{icon('arrow', 'icon')}</a><a class="side-phone" data-link="tel" href="{tel()}">{icon('phone')}<span data-bind="phone">{esc(B['phone'])}</span></a></div></aside></div></section>''' + cta(root, pid)
            reg(f'{g}/{slug}', path, name, gname)
            desc = f'{name} {"for homes" if ctx is None else ("for offices" if g == "office-interior" else "for shops, showrooms and clinics")} in {B["city"]} by {B["name"]}. {short}'
            page(f'{g}/{slug}', path, f'{name} {"" if ctx is None else ("– Office " if g == "office-interior" else "– Commercial ")}in {B["city"]}'.replace('  ', ' '), desc[:158], detail, crumbs=[(gname, g), (name, path)], faqs=faqs, og_img=imgs[0], hub=g)

    # ---------- PROJECTS ----------
    def proj(root):
        pid = 'projects'
        tabs = ''.join(f'<button class="tab" type="button" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{n}</button>' for k, n in [('all', 'All'), ('home', 'Home'), ('office', 'Office'), ('commercial', 'Commercial')])
        cards = project_cards(root, pid).replace('<article class="proj-card reveal">', '<article class="proj-card reveal g-filter">')
        cats = ['home', 'home', 'home', 'office', 'commercial', 'commercial']
        for c in cats:
            cards = cards.replace('<article class="proj-card reveal g-filter">', f'<article class="proj-card reveal" data-cat="{c}">', 1)
        return page_hero(root, pid, [('Projects', 'projects')], 'Our projects', 'A showcase of the spaces we design and build.', 'office-cafe-floor') + f'<section class="section" data-section="projects.list"><div class="wrap"><h2 class="sr-only">Project showcase</h2><p class="notice" style="margin-bottom:24px">Demo showcase: photos are licensed stock images. Replace them with your completed projects from the dashboard.</p><div class="tabs" role="group" aria-label="Filter projects">{tabs}</div><div class="proj-grid" data-filter-grid>{cards}</div></div></section>' + cta(root, pid)
    reg('projects', 'projects', 'Projects', 'Main')
    page('projects', 'projects', 'Projects', f'Explore home, office and commercial interior projects by {B["name"]} across {B["city"]}.', proj, crumbs=[('Projects', 'projects')], og_img='office-cafe-floor', hub='projects-menu')
    for pi, (slug, title, cat, loc, scope, hero, gal, brief, high) in enumerate(PROJECTS):
        def pd(root, pi=pi, slug=slug, title=title, cat=cat, loc=loc, scope=scope, hero=hero, gal=gal, brief=brief, high=high):
            pid = 'projects.' + slug
            hl = ''.join(f'<li>{icon("check")}<span data-e="{pid}.h{i}">{esc(x)}</span></li>' for i, x in enumerate(high))
            nxt = PROJECTS[(pi + 1) % len(PROJECTS)]
            return page_hero(root, pid, [('Projects', 'projects'), (title, 'projects/' + slug)], title, f'{cat} · {loc}', hero) + f'''
<section class="section" data-section="{pid}.body"><div class="wrap detail-grid"><div>
<div class="detail-img reveal">{pic(gal[1], root, ekey=pid + '.img')}</div>{eyebrow(pid + '.eb', 'The brief')}{E('h2', pid + '.title', 'Designing for the way this ' + ('family' if cat == 'Home Interior' else 'team') + ' lives and works')}{E('p', pid + '.brief', esc(brief), 'lead')}
<h3 class="h-sm">Highlights</h3><ul class="tick-list">{hl}</ul><h3 class="h-sm">Project gallery</h3>{gallery_grid(root, gal, pid)}
<p class="notice" style="margin-top:20px">Demo project using licensed stock photos.</p></div>
<aside class="sidebar"><div class="side-card"><h3>Project details</h3><dl class="facts"><dt>Category</dt><dd>{esc(cat)}</dd><dt>Location</dt><dd>{esc(loc)}, <span data-bind="city">{esc(B['city'])}</span></dd><dt>Scope</dt><dd>{esc(scope)}</dd><dt>Status</dt><dd>Demo showcase</dd></dl></div>
<div class="side-card dark"><span class="eyebrow light">Like this?</span><h3>Plan a similar space</h3><a class="btn btn-primary btn-block" href="{L(root, 'consultation')}"><span>Book a consultation</span>{icon('arrow', 'icon')}</a></div>
<a class="next-proj" href="{L(root, 'projects/' + nxt[0])}"><small>Next project</small><strong>{esc(nxt[1])}</strong>{icon('arrow')}</a></aside></div></section>''' + cta(root, pid)
        reg('projects/' + slug, 'projects/' + slug, title, 'Projects')
        page('projects/' + slug, 'projects/' + slug, f'{title} – Project', f'{title}: {cat.lower()} project in {loc}, {B["city"]} by {B["name"]}. {brief}'[:158], pd, crumbs=[('Projects', 'projects'), (title, 'projects/' + slug)], og_img=hero, hub='projects-menu')

    # ---------- GALLERY ----------
    def gal(root):
        pid = 'gallery'
        keys = [k for k, _, _, _, _ in CATALOG]
        tabs = [('all', 'All'), ('kitchen', 'Kitchens'), ('living', 'Living'), ('bedroom', 'Bedrooms'), ('pooja', 'Pooja'), ('wardrobe', 'Wardrobes'), ('bathroom', 'Bathrooms'), ('office', 'Office'), ('commercial', 'Commercial'), ('outdoor', 'Exteriors')]
        tabh = ''.join(f'<button class="tab" type="button" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{n}</button>' for k, n in tabs)
        return page_hero(root, pid, [('Gallery', 'gallery')], 'Gallery', 'Browse ideas by room and space type. Tap any photo to view it larger.', 'living-double-height') + f'<section class="section" data-section="gallery.grid"><div class="wrap"><h2 class="sr-only">Photo gallery</h2><div class="tabs" role="group" aria-label="Filter gallery">{tabh}</div>{gallery_grid(root, keys, "gallery")}</div></section>' + cta(root, pid)
    reg('gallery', 'gallery', 'Gallery', 'Main')
    page('gallery', 'gallery', 'Interior Design Gallery', f'Interior design gallery: kitchens, living rooms, bedrooms, pooja units, offices and commercial spaces by {B["name"]}.', gal, crumbs=[('Gallery', 'gallery')], og_img='living-double-height')

    # ---------- PORTFOLIO ----------
    def port(root):
        pid = 'portfolio'
        cards = ''.join(f'<article class="proj-card reveal"><a href="{L(root, "portfolio/" + s)}">{pic(by_cat(*c)[0], root)}<span class="pj-num">{i + 1:02d}</span><span class="pj-body"><span class="pj-cat">{len(by_cat(*c))} photos</span><strong>{esc(n)}</strong><span class="pj-go">Open collection {icon("arrow")}</span></span></a></article>' for i, (s, n, c) in enumerate(PORTFOLIO))
        return page_hero(root, pid, [('Portfolio', 'portfolio')], 'Portfolio', 'Curated collections by category.', 'kitchen-marble-island') + f'<section class="section" data-section="portfolio.list"><div class="wrap"><h2 class="sr-only">Portfolio collections</h2><div class="proj-grid">{cards}</div></div></section>' + cta(root, pid)
    reg('portfolio', 'portfolio', 'Portfolio', 'Portfolio')
    page('portfolio', 'portfolio', 'Portfolio', f'Portfolio of modular kitchens, pooja shelves, wardrobes, living spaces, bedrooms and offices by {B["name"]}.', port, crumbs=[('Portfolio', 'portfolio')], og_img='kitchen-marble-island', hub='projects-menu')
    for s, n, c in PORTFOLIO:
        def pc(root, s=s, n=n, c=c):
            pid = 'portfolio.' + s
            keys = by_cat(*c)
            note = '' if s != 'wardrobes' else '<p class="notice" style="margin-bottom:20px">This collection includes bedroom photos where wardrobes are part of the room design.</p>'
            return page_hero(root, pid, [('Portfolio', 'portfolio'), (n, 'portfolio/' + s)], n, f'{n} designs and ideas. Tap any photo to view it larger.', keys[0]) + f'<section class="section" data-section="{pid}.grid"><div class="wrap"><h2 class="sr-only">{esc(n)} photos</h2>{note}{gallery_grid(root, keys, pid)}</div></section>' + cta(root, pid)
        reg('portfolio/' + s, 'portfolio/' + s, n, 'Portfolio')
        page('portfolio/' + s, 'portfolio/' + s, f'{n} Portfolio', f'{n} portfolio by {B["name"]}, {B["city"]}: design ideas with materials and finishes suited to Indian homes and businesses.', pc, crumbs=[('Portfolio', 'portfolio'), (n, 'portfolio/' + s)], og_img=by_cat(*c)[0], hub='projects-menu')

    # ---------- PROCESS ----------
    def process(root):
        pid = 'process'
        st = [('measure', 'Discovery & site visit', 'We visit, measure, photograph and discuss how you use the space, your style and your budget.'), ('plan', 'Space planning', '2D layouts with furniture, storage and circulation. We refine until the plan works.'), ('cube', '3D design & materials', 'Realistic 3D views with laminates, colours, hardware and lighting. You approve before production.'), ('rupee', 'Itemised quote & agreement', 'A clear quote with brands, sizes and milestones, signed before work begins.'), ('factory', 'Production', 'Modular units are cut, edge-banded and assembled in a factory while site work continues.'), ('tools', 'Site preparation', 'Electrical, plumbing, false ceiling and civil changes are completed and checked.'), ('key', 'Installation', 'Units are installed, aligned and finished by our own team under a site supervisor.'), ('shield', 'Handover & care', 'Deep cleaning, a final walkthrough, warranty documents and care instructions.')]
        cards = ''.join(f'<article class="step reveal"><span class="step-n">0{n + 1}</span><span class="step-ic">{icon(i)}</span>{E("h3", f"process.s{n}.t", t)}{E("p", f"process.s{n}.d", d)}</article>' for n, (i, t, d) in enumerate(st))
        return page_hero(root, pid, [('Our Process', 'process')], 'Our process', 'Eight steps, one accountable team, no surprises.', 'kitchen-grey-counter') + f'<section class="section" data-section="process.steps"><div class="wrap"><h2 class="sr-only">Process steps</h2><div class="steps eight">{cards}</div></div></section>' + cta(root, pid)
    reg('process', 'process', 'Our Process', 'Main')
    page('process', 'process', 'Our Design Process', f'How {B["name"]} delivers interiors: site visit, space planning, 3D design, itemised quote, factory production, installation and handover.', process, crumbs=[('Our Process', 'process')], og_img='kitchen-grey-counter', hub='about-menu')

    # ---------- TESTIMONIALS ----------
    def testi(root):
        pid = 'testimonials'
        return page_hero(root, pid, [('Testimonials', 'testimonials')], 'Client testimonials', 'Words from the people we have designed for.', 'living-art-windows') + f'<section class="section" data-section="testimonials.list"><div class="wrap"><h2 class="sr-only">Reviews</h2><p class="notice" style="margin-bottom:24px">All testimonials shown are clearly marked samples for this demo. Replace them with genuine client reviews and photos (with permission) from the dashboard.</p><div class="t-grid">{testi_cards(root, pid, 6)}</div></div></section>' + cta(root, pid)
    reg('testimonials', 'testimonials', 'Testimonials', 'Main')
    page('testimonials', 'testimonials', 'Testimonials', f'Client testimonials for {B["name"]} home, office and commercial interior projects.', testi, crumbs=[('Testimonials', 'testimonials')], og_img='living-art-windows', hub='about-menu')

    # ---------- FAQ ----------
    ALLFAQ = HOME_FAQ + [('Do you offer EMI or staged payments?', 'Payments are milestone-based. Ask us about any financing options available at the time of booking.'), ('Can I supply my own materials?', 'Yes, though warranty may then cover workmanship only. We will explain the trade-offs.'), ('Do you handle civil changes?', 'Yes, minor civil work like wall openings, tiling and plumbing is coordinated by our team.'), ('What happens after handover?', 'You receive care instructions and warranty documents. Contact us any time for service.')]
    def faqp(root):
        return page_hero(root, 'faq', [('FAQ', 'faq')], 'Frequently asked questions', 'Straight answers about cost, time, materials and process.', 'living-mirror-arch') + f'<section class="section" data-section="faq.list"><div class="wrap faq-grid"><div class="faq-side">{sec_head("faq", "list", "Still unsure?", "Ask us anything")}<p>Call or WhatsApp us and a designer will answer.</p>{wa_btn()}</div>{faq_html("faq", ALLFAQ)}</div></section>' + cta(root, 'faq')
    reg('faq', 'faq', 'FAQ', 'Main')
    page('faq', 'faq', 'Interior Design FAQ', f'Answers about interior design costs, timelines, materials, warranty and payments with {B["name"]} in {B["city"]}.', faqp, crumbs=[('FAQ', 'faq')], faqs=ALLFAQ, og_img='living-mirror-arch', hub='about-menu')

    # ---------- PRICING ----------
    def pricing(root):
        rows = [('Modular kitchen (L-shape, 10 ft)', '₹1.6L onwards'), ('Wardrobe with loft (per sq ft)', '₹1,450 onwards'), ('TV unit with panelling', '₹45,000 onwards'), ('False ceiling, gypsum (per sq ft)', '₹95 onwards'), ('Interior painting (per sq ft)', '₹18 onwards'), ('Pooja unit', '₹38,000 onwards')]
        t = ''.join(f'<li><span data-e="pricing.r{i}.n">{n}</span><strong data-e="pricing.r{i}.v">{v}</strong></li>' for i, (n, v) in enumerate(rows))
        return page_hero(root, 'pricing', [('Pricing', 'pricing')], 'Pricing & packages', 'Indicative starting prices to help you plan.', 'living-grey-tv') + f'''<section class="section" data-section="pricing.packages"><div class="wrap">{sec_head('pricing', 'packages', 'Packages', 'Full-home packages', center=True)}<div class="price-grid">{price_cards(root, 'pricing')}</div></div></section>
<section class="section sand" data-section="pricing.table"><div class="wrap">{sec_head('pricing', 'table', 'Individual items', 'Starting prices by item')}<ul class="rate-list">{t}</ul><p class="price-note">Indicative prices for planning only. Final pricing depends on size, materials, hardware and site conditions, and is shared as an itemised quote. GST extra.</p></div></section>''' + cta(root, 'pricing')
    reg('pricing', 'pricing', 'Pricing', 'Main')
    page('pricing', 'pricing', 'Interior Design Pricing', f'Indicative interior design prices in {B["city"]}: full-home packages, modular kitchens, wardrobes, TV units, false ceilings, painting and pooja units.', pricing, crumbs=[('Pricing', 'pricing')], og_img='living-grey-tv', hub='about-menu')

    # ---------- BLOG ----------
    def blog(root):
        return page_hero(root, 'blog', [('Blog', 'blog')], 'Studio journal', 'Practical ideas from our design and site teams.', 'study-green') + f'<section class="section" data-section="blog.list"><div class="wrap"><h2 class="sr-only">Articles</h2><div class="post-grid">{blog_cards(root, 6)}</div></div></section>' + cta(root, 'blog')
    reg('blog', 'blog', 'Blog', 'Blog')
    page('blog', 'blog', 'Interior Design Blog', f'Interior design ideas and guides from {B["name"]}: kitchens, pooja units, wardrobes, ceilings, walls and office fit-outs.', blog, crumbs=[('Blog', 'blog')], og_img='study-green', hub='about-menu')
    for bi, (slug, title, tag, img, intro, secs) in enumerate(BLOG):
        def bd(root, bi=bi, slug=slug, title=title, tag=tag, img=img, intro=intro, secs=secs):
            pid = 'blog.' + slug
            body = ''.join(f'<h2 data-e="{pid}.h{i}">{esc(h)}</h2><p data-e="{pid}.p{i}">{esc(p)}</p>' for i, (h, p) in enumerate(secs))
            others = ''.join(f'<li><a href="{L(root, "blog/" + b[0])}">{esc(b[1])}</a></li>' for b in BLOG if b[0] != slug)
            return page_hero(root, pid, [('Blog', 'blog'), (title, 'blog/' + slug)], title, f'{tag} · Studio journal', img) + f'''
<section class="section" data-section="{pid}.body"><div class="wrap detail-grid"><article class="prose">{E('p', pid + '.intro', esc(intro), 'lead')}<div class="detail-img">{pic(img, root, ekey=pid + '.img')}</div>{body}
<p class="byline">Written by the design team at <span data-bind="name">{esc(B['name'])}</span>. Questions? <a data-link="wa" href="https://wa.me/{B['whatsapp']}" target="_blank" rel="noopener">Ask us on WhatsApp</a>.</p></article>
<aside class="sidebar"><div class="side-card"><h3>More articles</h3><ul class="side-links">{others}</ul></div><div class="side-card dark"><span class="eyebrow light">Planning a project?</span><h3>Get expert advice</h3><a class="btn btn-primary btn-block" href="{L(root, 'consultation')}"><span>Book a consultation</span>{icon('arrow', 'icon')}</a></div></aside></div></section>'''
        art = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": title, "description": intro, "image": SITE_URL + f"assets/images/{img}-d.webp", "author": {"@type": "Organization", "name": B['name']}, "mainEntityOfPage": SITE_URL + 'blog/' + slug + '/'}
        reg('blog/' + slug, 'blog/' + slug, title, 'Blog')
        page('blog/' + slug, 'blog/' + slug, title, intro[:158], bd, crumbs=[('Blog', 'blog'), (title, 'blog/' + slug)], og_img=img, extra_ld=art, hub='about-menu')

    # ---------- CONTACT ----------
    def contact(root):
        return page_hero(root, 'contact', [('Contact Us', 'contact')], 'Contact us', 'Call, WhatsApp, email or send an enquiry. We usually reply within a working day.', 'office-bright-lobby') + f'''<section class="section" data-section="contact.main" id="enquiry"><div class="wrap contact-grid light">
<div class="form-card">{eyebrow('contact.form.eyebrow', 'Send an enquiry')}{E('h2', 'contact.form.title', 'Tell us about your space')}{contact_form(root, 'contact')}</div>
<div class="contact-side">{E('h2', 'contact.side.title', 'Visit or call', 'h-md')}{contact_list()}<div class="social">{social()}</div></div></div></section>
<section class="section sand map-sec" data-section="contact.map"><div class="wrap">{sec_head('contact', 'map', 'Find us', 'Our studio on the map')}{map_block()}</div></section>'''
    reg('contact', 'contact', 'Contact Us', 'Main')
    page('contact', 'contact', 'Contact Us', f'Contact {B["name"]} in {B["city"]}: call, WhatsApp, email, enquiry form and studio location on Google Maps.', contact, crumbs=[('Contact Us', 'contact')], og_img='office-bright-lobby', hub='contact-menu')

    # ---------- CONSULTATION ----------
    def consult(root):
        perks = [('cal', 'Pick a convenient date', 'Home, office or studio visits, Monday to Saturday.'), ('ruler', 'Measurements included', 'We measure the space and note site conditions.'), ('rupee', 'Itemised estimate', 'You receive a clear, itemised estimate after the visit.')]
        ph = ''.join(f'<li><span class="ic">{icon(i)}</span><div><strong>{t}</strong><p>{d}</p></div></li>' for i, t, d in perks)
        return page_hero(root, 'consultation', [('Book Consultation', 'consultation')], 'Book a consultation', 'Tell us about your project and choose a visit date.', 'kitchen-white-island') + f'''<section class="section" data-section="consultation.form"><div class="wrap contact-grid light">
<div class="form-card">{eyebrow('consultation.eyebrow', 'Get a quote')}{E('h2', 'consultation.title', 'Request a free consultation')}{contact_form(root, 'consult', full=True)}</div>
<div class="contact-side"><h2 class="h-md">What happens next</h2><ul class="c-list perks">{ph}</ul>{contact_list()}</div></div></section>'''
    reg('consultation', 'consultation', 'Book Consultation', 'Main')
    page('consultation', 'consultation', 'Book a Free Consultation', f'Book a free interior design consultation with {B["name"]} in {B["city"]}. Choose a visit date and send your project details on WhatsApp.', consult, crumbs=[('Book Consultation', 'consultation')], og_img='kitchen-white-island', hub='contact-menu')

    # ---------- SEARCH ----------
    def search(root):
        return page_hero(root, 'search', [('Search', 'search')], 'Search', 'Find services, projects, articles and pages.', 'living-studio-loft') + f'''<section class="section" data-section="search.main"><div class="wrap narrow"><form class="search-form" data-search role="search"><label class="sr-only" for="q">Search the website</label><input id="q" name="q" type="search" placeholder="Try “kitchen”, “false ceiling” or “office”" maxlength="60" autocomplete="off"><button class="btn btn-primary" type="submit"><span>Search</span>{icon('search', 'icon')}</button></form>
<p class="search-count" role="status" aria-live="polite"></p><ol class="search-results"></ol></div></section>'''
    reg('search', 'search', 'Search', 'Main')
    page('search', 'search', 'Search', f'Search the {B["name"]} website for interior services, projects, articles and policies.', search, crumbs=[('Search', 'search')], og_img='living-studio-loft', noindex=True)

    # ---------- COMING SOON ----------
    def soon(root):
        return f'''<section class="soon" data-section="coming-soon.main"><div class="soon-media">{pic('living-double-height', root, alt='', ekey='coming-soon.img', priority=True)}</div><div class="wrap soon-inner">{eyebrow('coming-soon.eyebrow', 'Something new', True)}{E('h1', 'coming-soon.title', 'Our new design studio is coming soon', 'split-words')}{E('p', 'coming-soon.text', 'We are preparing a new experience centre with full-size kitchen and wardrobe displays. Leave your number and we will invite you to the opening.', 'lead')}
<div class="countdown" data-countdown="2027-03-01T10:00:00+05:30" aria-label="Countdown"><div><strong data-cd="d">00</strong><span>Days</span></div><div><strong data-cd="h">00</strong><span>Hours</span></div><div><strong data-cd="m">00</strong><span>Minutes</span></div><div><strong data-cd="s">00</strong><span>Seconds</span></div></div>
<div class="actions">{wa_btn('Notify me on WhatsApp')}{btn(L(root, ''), 'Back to home', 'outline-light')}</div></div></section>'''
    reg('coming-soon', 'coming-soon', 'Coming Soon', 'Main')
    page('coming-soon', 'coming-soon', 'Coming Soon', f'{B["name"]} is opening a new design experience centre in {B["city"]}. Get notified on WhatsApp.', soon, og_img='living-double-height')

    # ---------- LEGAL ----------
    from legal import LEGAL
    for slug, title, desc, sections in LEGAL:
        def lp(root, slug=slug, title=title, sections=sections):
            body = ''.join(f'<h2 data-e="{slug}.h{i}">{esc(h)}</h2>' + ''.join(f'<p data-e="{slug}.p{i}_{j}">{p}</p>' for j, p in enumerate(ps)) for i, (h, ps) in enumerate(sections))
            toc = ''.join(f'<li><span>{i + 1:02d}</span>{esc(h)}</li>' for i, (h, ps) in enumerate(sections))
            return page_hero(root, slug, [(title, slug)], title, 'Last updated: [DATE]. Please review this template with a legal professional before publishing.', 'study-green') + f'<section class="section" data-section="{slug}.body"><div class="wrap detail-grid"><div class="prose">{body}</div><aside class="sidebar"><div class="side-card"><h3>On this page</h3><ol class="toc">{toc}</ol></div></aside></div></section>'
        reg(slug, slug, title, 'Legal')
        page(slug, slug, title, desc, lp, crumbs=[(title, slug)], og_img='study-green', hub='contact-menu')

    # ---------- SITEMAP ----------
    def smap(root):
        groups = {}
        for p in PAGES:
            groups.setdefault(p['group'], []).append(p)
        groups.setdefault('Legal', []).append(dict(id='sitemap', path='sitemap', title='Sitemap', group='Legal'))
        cols = ''.join(f'<div class="sm-col"><h2>{esc(g)}</h2><ul>' + ''.join(f'<li data-page="{p["id"]}"><a href="{L(root, p["path"])}">{esc(p["title"])}</a></li>' for p in ps) + '</ul></div>' for g, ps in groups.items())
        return page_hero(root, 'sitemap', [('Sitemap', 'sitemap')], 'Sitemap', 'Every page on this website.', 'living-open-plan') + f'<section class="section" data-section="sitemap.list"><div class="wrap sitemap-cols">{cols}</div></section>'
    page('sitemap', 'sitemap', 'Sitemap', f'Sitemap of {B["name"]}: all home, office and commercial interior service pages, portfolio, projects, blog and policies.', smap, crumbs=[('Sitemap', 'sitemap')], og_img='living-open-plan', hub='contact-menu')
    reg('sitemap', 'sitemap', 'Sitemap', 'Legal')

    # ---------- 404 ----------
    def nf(root):
        return f'<section class="nf"><div class="wrap nf-inner"><p class="nf-code" aria-hidden="true">404</p><h1>Page not found</h1><p class="lead">The page you are looking for has moved or does not exist.</p><div class="actions">{btn(L(root, ""), "Back to home", "primary")}{btn(L(root, "sitemap"), "View sitemap", "outline")}{btn(L(root, "search"), "Search", "outline")}</div></div></section>'
    page('404', '__404tmp', 'Page not found', 'This page could not be found.', nf, noindex=True)
    s = open(OUT + '/__404tmp/index.html').read().replace('data-root="../"', 'data-root="" data-404="1"').replace('="../', '="')
    open(OUT + '/404.html', 'w').write(s)
    shutil.rmtree(OUT + '/__404tmp')

    # ---------- data files ----------
    os.makedirs(OUT + '/data', exist_ok=True)
    json.dump(PAGES, open(OUT + '/data/pages.json', 'w'), indent=1, ensure_ascii=False)
    svc = [dict(group=g, slug=s[0], name=s[1], icon=s[2], summary=s[4], description=s[5], includes=s[6], url=f'{g}/{s[0]}/') for g, _, _, items, _ in GROUPS for s in items]
    json.dump(svc, open(OUT + '/data/services.json', 'w'), indent=1, ensure_ascii=False)
    urls = ''.join(f'<url><loc>{SITE_URL}{p["path"] + "/" if p["path"] else ""}</loc><changefreq>monthly</changefreq><priority>{"1.0" if p["path"] == "" else "0.7"}</priority></url>\n' for p in PAGES if p['id'] not in ('search', 'coming-soon'))
    open(OUT + '/sitemap.xml', 'w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    open(OUT + '/robots.txt', 'w').write(f'User-agent: *\nAllow: /\nDisallow: /admin/\nDisallow: /data/\nDisallow: /tools/\nDisallow: /worker/\n\n# Ask AI crawlers and site copiers not to collect content\nUser-agent: GPTBot\nDisallow: /\nUser-agent: ChatGPT-User\nDisallow: /\nUser-agent: CCBot\nDisallow: /\nUser-agent: Google-Extended\nDisallow: /\nUser-agent: anthropic-ai\nDisallow: /\nUser-agent: ClaudeBot\nDisallow: /\nUser-agent: Bytespider\nDisallow: /\nUser-agent: PerplexityBot\nDisallow: /\nUser-agent: HTTrack\nDisallow: /\nUser-agent: WebCopier\nDisallow: /\nUser-agent: Wget\nDisallow: /\n\nSitemap: {SITE_URL}sitemap.xml\n')
    open(OUT + '/.nojekyll', 'w').write('')
    print('pages', len(PAGES))


build()
