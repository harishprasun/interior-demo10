"""Shared building blocks for the Kalpa Interiors static site generator."""
import json, os, html, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from catalog import CATALOG
from content import HOME, WORKS, OFFICE_CTX, COM_CTX, PORTFOLIO
from icons import icon

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
SITE_URL = 'https://YOUR-GITHUB-USERNAME.github.io/YOUR-REPO/'
B = dict(name='Kalpa Interiors', tagline='Considered interiors for modern Indian living', city='Coimbatore', state='Tamil Nadu',
         phone='+91 90000 00000', whatsapp='919000000000', email='hello@example.com', hours='Mon–Sat, 9:30 AM – 7:00 PM',
         owner='[Founder / Principal Designer]',
         address='[Your street address], RS Puram, Coimbatore, Tamil Nadu 641002',
         areas=['RS Puram', 'Race Course', 'Saibaba Colony', 'Peelamedu', 'Saravanampatti', 'Vadavalli', 'Singanallur', 'Gandhipuram', 'Kovaipudur', 'Thudiyalur'],
         youtube_reel='3vsHNdE2LH0')
esc = html.escape
IMG = {k: dict(alt=a, cats=c) for k, _, _, a, c in CATALOG}
PAGES = []


def by_cat(*cats):
    return [k for k, _, _, a, c in CATALOG if set(c) & set(cats)]


def pick(cats, n, off=0):
    L_ = by_cat(*cats) or by_cat('living')
    return [L_[(off + i) % len(L_)] for i in range(n)]


def reg(pid, path, title, group):
    PAGES.append(dict(id=pid, path=path, title=title, group=group))


def L(root, path):
    return root + ('index.html' if path == '' else path + '/index.html')


def pic(key, root, alt=None, ekey=None, cls='', priority=False):
    """Art-directed picture: 1600x1000 laptop, 1024x768 tablet, 720x900 mobile."""
    a = esc(alt if alt is not None else IMG[key]['alt'])
    ek = f' data-e-img="{ekey}"' if ekey else ''
    fp = ' fetchpriority="high"' if priority else ''
    c = f' class="{cls}"' if cls else ''
    return (f'<picture{ek}{c}><source media="(min-width:1024px)" srcset="{root}assets/images/{key}-d.webp" width="1600" height="1000">'
            f'<source media="(min-width:600px)" srcset="{root}assets/images/{key}-t.webp" width="1024" height="768">'
            f'<img src="{root}assets/images/{key}-m.webp" width="720" height="900" alt="{a}" loading="eager" decoding="async"{fp}></picture>')


def E(tag, key, text, cls='', attrs=''):
    c = f' class="{cls}"' if cls else ''
    return f'<{tag} data-e="{key}"{c}{attrs}>{text}</{tag}>'


def eyebrow(key, text, light=False):
    return f'<span class="eyebrow{" light" if light else ""}" data-e="{key}">{text}</span>'


def sec_head(pid, name, eb, title, text=None, center=False, light=False, tag='h2'):
    t = E('p', f'{pid}.{name}.text', text, 'lead') if text else ''
    return (f'<div class="sec-head{" center" if center else ""}">{eyebrow(f"{pid}.{name}.eyebrow", eb, light)}'
            f'{E(tag, f"{pid}.{name}.title", title, "reveal-text")}{t}</div>')


def btn(href, label, kind='primary', ekey=None, extra=''):
    ek = f' data-e-link="{ekey}"' if ekey else ''
    lab = f'<span data-e="{ekey}.label">{label}</span>' if ekey else f'<span>{label}</span>'
    return f'<a class="btn btn-{kind}" href="{href}"{ek}{extra}>{lab}{icon("arrow", "icon")}</a>'


def wa_btn(label='Chat on WhatsApp', kind='wa'):
    return f'<a class="btn btn-{kind}" data-link="wa" href="https://wa.me/{B["whatsapp"]}" target="_blank" rel="noopener">{icon("wa", "icon")}<span>{label}</span></a>'


def tel():
    return 'tel:' + B['phone'].replace(' ', '')


# ---------------- navigation ----------------
GROUPS = [('home-interior', 'Home Interior', 'home', HOME, 'living-wood-tv-wall'),
          ('office-interior', 'Office Interior', 'office', WORKS, 'office-glass-corridor'),
          ('commercial-interior', 'Commercial Interior', 'store', WORKS, 'cafe-seating')]
GROUP_IMG = {'home-interior': 'living-coffered', 'office-interior': 'office-open-floor', 'commercial-interior': 'shop-apparel'}
GROUP_BLURB = {'home-interior': 'Kitchens, wardrobes, living rooms, bedrooms and the services that tie a home together.',
               'office-interior': 'Workspaces planned for focus and collaboration, delivered turnkey.',
               'commercial-interior': 'Showrooms, cafés, clinics and retail built to welcome customers.'}
ABOUT_MENU = [('about', 'about', 'About Us', 'user'), ('team', 'team', 'Our Team', 'user'), ('careers', 'careers', 'Careers', 'brief'),
              ('process', 'process', 'Our Process', 'layers'), ('pricing', 'pricing', 'Pricing', 'rupee'),
              ('testimonials', 'testimonials', 'Testimonials', 'quote'), ('faq', 'faq', 'FAQ', 'compass'), ('blog', 'blog', 'Blog', 'plan')]
WORK_MENU = [('projects', 'projects', 'All Projects', 'cube'), ('portfolio', 'portfolio', 'Portfolio', 'style'), ('services', 'services', 'All Services', 'spark')]
CONTACT_MENU = [('contact', 'contact', 'Contact Us', 'phone'), ('consultation', 'consultation', 'Book Consultation', 'cal'),
                ('privacy-policy', 'privacy-policy', 'Privacy Policy', 'shield'), ('terms-and-conditions', 'terms-and-conditions', 'Terms & Conditions', 'plan'),
                ('sitemap', 'sitemap', 'Sitemap', 'network')]


def brand(root, cls='brand'):
    return (f'<a class="{cls}" href="{L(root, "")}" aria-label="Home">'
            '<svg class="brand-mark" viewBox="0 0 44 44" aria-hidden="true"><rect x="1.5" y="1.5" width="41" height="41" fill="none" stroke="currentColor" stroke-width="1.5"/>'
            '<path d="M10 40V22a12 12 0 0124 0v18" fill="none" stroke="var(--c-accent)" stroke-width="1.8"/><path d="M16 40V23a6 6 0 0112 0v17" fill="none" stroke="currentColor" stroke-width="1.2"/><circle cx="22" cy="10" r="2" fill="var(--c-accent)"/></svg>'
            f'<span class="brand-text"><span class="brand-name" data-bind="name">{esc(B["name"])}</span><span class="brand-tag" data-bind="city_tag">Interior Studio · {esc(B["city"])}</span></span></a>')


def drop(root, pid, label, items, cur):
    lis = ''.join(f'<li data-page="{p}"><a href="{L(root, path)}"{" aria-current=page" if cur == p else ""}>{icon(i)}{esc(n)}</a></li>' for p, path, n, i in items)
    return (f'<li class="has-drop" data-page="{pid}"><button class="top" type="button" aria-expanded="false" aria-controls="drop-{pid}">{label}{icon("chev", "icon chev")}</button>'
            f'<ul class="drop" id="drop-{pid}">{lis}</ul></li>')


def mega(root, gid, gname, gicon, items, feat):
    lis = ''.join(f'<li data-page="{gid}/{s[0]}"><a href="{L(root, gid + "/" + s[0])}"><span class="ic">{icon(s[2])}</span><span>{esc(s[1])}</span></a></li>' for s in items)
    return (f'<li class="has-mega" data-page="{gid}"><button class="top" type="button" aria-expanded="false" aria-controls="mega-{gid}">{esc(gname)}{icon("chev", "icon chev")}</button>'
            f'<div class="mega" id="mega-{gid}"><div class="mega-inner"><a class="mega-feature" href="{L(root, gid)}">'
            f'<img src="{root}assets/images/{feat}-t.webp" width="1024" height="768" alt="" loading="eager"><span class="mf-body"><span class="mf-eb">{len(items)} services</span>'
            f'<strong>{esc(gname)}</strong><span class="mf-text">{esc(GROUP_BLURB[gid])}</span><span class="mf-link">View all {icon("arrow")}</span></span></a>'
            f'<div class="mega-links"><p class="mega-h">{icon(gicon)}{esc(gname)} services</p><ul>{lis}</ul></div></div></div></li>')


def header(root, cur):
    def top(pid, path, name):
        ac = ' aria-current="page"' if cur == pid else ''
        return f'<li data-page="{pid}"><a class="top" href="{L(root, path)}"{ac}>{name}</a></li>'
    nav = (top('home', '', 'Home') + drop(root, 'about-menu', 'About', ABOUT_MENU, cur)
           + ''.join(mega(root, *g) for g in GROUPS)
           + drop(root, 'projects-menu', 'Projects', WORK_MENU, cur)
           + top('gallery', 'gallery', 'Gallery') + drop(root, 'contact-menu', 'Contact', CONTACT_MENU, cur))
    # mobile drawer
    def m_link(pid, path, name, ic):
        return f'<li data-page="{pid}"><a class="m-link" href="{L(root, path)}">{icon(ic)}<span>{name}</span></a></li>'
    def m_acc(pid, label, ic, rows):
        return (f'<li data-page="{pid}"><button class="m-acc" type="button" aria-expanded="false" aria-controls="m-{pid}">{icon(ic)}<span>{label}</span>{icon("chev", "icon chev")}</button>'
                f'<div class="m-sub" id="m-{pid}"><ul>{rows}</ul></div></li>')
    def rows(items):
        return ''.join(f'<li data-page="{p}"><a href="{L(root, path)}">{esc(n)}</a></li>' for p, path, n, i in items)
    dr = m_link('home', '', 'Home', 'home') + m_acc('about-menu', 'About', 'user', rows(ABOUT_MENU))
    for g, n, i, it, f in GROUPS:
        sub = f'<li data-page="{g}"><a href="{L(root, g)}"><strong>All {esc(n)}</strong></a></li>' + ''.join(
            f'<li data-page="{g}/{s[0]}"><a href="{L(root, g + "/" + s[0])}">{esc(s[1])}</a></li>' for s in it)
        dr += m_acc(g, esc(n), i, sub)
    dr += m_acc('projects-menu', 'Projects', 'cube', rows(WORK_MENU)) + m_link('gallery', 'gallery', 'Gallery', 'style') + m_acc('contact-menu', 'Contact', 'phone', rows(CONTACT_MENU))
    soc = social()
    return f'''<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap tb-row"><div class="tb-left"><a data-link="tel" href="{tel()}">{icon('phone')}<span data-bind="phone">{esc(B['phone'])}</span></a><a data-link="mailto" href="mailto:{B['email']}">{icon('mail')}<span data-bind="email">{esc(B['email'])}</span></a><span class="tb-hours">{icon('clock')}<span data-bind="hours">{esc(B['hours'])}</span></span></div>
<div class="tb-right"><div class="social">{soc}</div><a class="tb-quote" href="{L(root, 'consultation')}">Get a Quote {icon('arrow')}</a></div></div></div>
<header class="site-header" id="top"><div class="wrap nav-row">{brand(root)}
<nav class="primary-nav" aria-label="Main"><ul>{nav}</ul></nav>
<div class="nav-actions"><a class="icon-btn" href="{L(root, 'search')}" aria-label="Search the website">{icon('search')}</a><a class="btn btn-primary btn-sm nav-quote" href="{L(root, 'consultation')}"><span>Get a Quote</span>{icon('arrow', 'icon')}</a>
<button class="burger" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="drawer"><span></span><span></span><span></span></button></div></div></header>
<div class="drawer" id="drawer" aria-hidden="true"><div class="drawer-backdrop" data-close></div><div class="drawer-panel" role="dialog" aria-modal="true" aria-label="Menu">
<div class="drawer-head">{brand(root)}<button class="drawer-close" type="button" aria-label="Close menu" data-close><span></span><span></span></button></div>
<nav class="drawer-body" aria-label="Mobile"><ul>{dr}</ul></nav>
<div class="drawer-foot"><a class="btn btn-outline-light" data-link="tel" href="{tel()}">{icon('phone', 'icon')}<span>Call</span></a><a class="btn btn-wa" data-link="wa" href="https://wa.me/{B['whatsapp']}" target="_blank" rel="noopener">{icon('wa', 'icon')}<span>WhatsApp</span></a><div class="social">{soc}</div></div></div></div>'''


def social():
    return ''.join(f'<a data-link="{k}" href="#" target="_blank" rel="noopener" aria-label="{n}">{icon(i)}</a>' for k, n, i in
                   [('facebook', 'Facebook', 'fb'), ('instagram', 'Instagram', 'ig'), ('youtube', 'YouTube', 'yt'), ('pinterest', 'Pinterest', 'pin2'), ('linkedin', 'LinkedIn', 'li')])


def footer(root):
    svc = ''.join(f'<li><a href="{L(root, g)}">{esc(n)}</a></li>' for g, n, _, _, _ in GROUPS) + \
        ''.join(f'<li><a href="{L(root, p)}">{n}</a></li>' for p, n in [('services', 'All Services'), ('portfolio', 'Portfolio'), ('pricing', 'Pricing'), ('process', 'Our Process')])
    quick = ''.join(f'<li data-page="{p}"><a href="{L(root, p if p != "home" else "")}">{n}</a></li>' for p, n in
                    [('about', 'About Us'), ('team', 'Our Team'), ('projects', 'Projects'), ('gallery', 'Gallery'), ('blog', 'Blog'), ('careers', 'Careers'), ('testimonials', 'Testimonials'), ('faq', 'FAQ'), ('contact', 'Contact Us')])
    legal = ''.join(f'<li><a href="{L(root, p)}">{n}</a></li>' for p, n in
                    [('privacy-policy', 'Privacy Policy'), ('terms-and-conditions', 'Terms &amp; Conditions'), ('cookie-policy', 'Cookie Policy'), ('disclaimer', 'Disclaimer'), ('refund-and-return-policy', 'Refund &amp; Return Policy'), ('sitemap', 'Sitemap')])
    return f'''<footer class="site-footer">
<div class="f-news"><div class="wrap f-news-row"><div><span class="eyebrow light">Stay inspired</span><h2 class="f-news-title">Ideas for your home, once a month</h2></div>
<form class="f-news-form" data-news-form novalidate><label class="sr-only" for="news-email">Email address</label><input id="news-email" name="email" type="email" autocomplete="email" placeholder="Your email address" required maxlength="120"><button class="btn btn-dark" type="submit"><span>Subscribe</span>{icon('send', 'icon')}</button><p class="form-msg" role="status" aria-live="polite"></p></form></div></div>
<div class="wrap f-grid">
<div class="f-about">{brand(root, 'brand brand-light')}<p data-bind="tagline">{esc(B['tagline'])}</p><p class="f-small">Home, office and commercial interiors across <span data-bind="city">{esc(B['city'])}</span> and nearby areas.</p><div class="social">{social()}</div></div>
<div><h3>Explore</h3><ul>{quick}</ul></div>
<div><h3>Services</h3><ul>{svc}</ul></div>
<div><h3>Studio</h3><ul class="f-info"><li>{icon('pin')}<span data-bind="address">{esc(B['address'])}</span></li><li>{icon('phone')}<a data-link="tel" href="{tel()}" data-bind="phone">{esc(B['phone'])}</a></li><li>{icon('mail')}<a data-link="mailto" href="mailto:{B['email']}" data-bind="email">{esc(B['email'])}</a></li><li>{icon('clock')}<span data-bind="hours">{esc(B['hours'])}</span></li></ul></div>
</div>
<div class="f-bottom"><div class="wrap f-bottom-row"><p>© <span data-bind="year">2026</span> <span data-bind="name">{esc(B['name'])}</span>. All rights reserved.</p><ul>{legal}</ul></div></div></footer>
<div class="action-bar" role="region" aria-label="Quick contact"><a class="ab-call" data-link="tel" href="{tel()}">{icon('phone')}<span>Call</span></a><a class="ab-wa" data-link="wa" href="https://wa.me/{B['whatsapp']}" target="_blank" rel="noopener">{icon('wa')}<span>WhatsApp</span></a><a class="ab-book" href="{L(root, 'consultation')}">{icon('cal')}<span>Book Visit</span></a></div>
<a class="to-top" href="#top" aria-label="Back to top">{icon('up')}</a>
<div class="lightbox" id="lightbox" role="dialog" aria-modal="true" aria-label="Image viewer"><button class="lb-btn lb-close" type="button" aria-label="Close">×</button><button class="lb-btn lb-prev" type="button" aria-label="Previous image">‹</button><figure><img alt="" src="{root}assets/images/kitchen-white-island-m.webp" width="720" height="900"><figcaption></figcaption></figure><button class="lb-btn lb-next" type="button" aria-label="Next image">›</button></div>'''


CSP = ("default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' https://fonts.gstatic.com; "
       "img-src 'self' data: blob: https://i.ytimg.com; media-src 'self' blob:; frame-src https://www.youtube-nocookie.com https://www.google.com https://player.vimeo.com; "
       "connect-src 'self' https://api.github.com https://*.workers.dev https://formspree.io; base-uri 'self'; form-action 'self' https://formspree.io; object-src 'none'")


def business_ld():
    return {"@context": "https://schema.org", "@type": ["LocalBusiness", "ProfessionalService"], "@id": SITE_URL + "#business", "name": B['name'], "description": B['tagline'],
            "url": SITE_URL, "telephone": B['phone'], "email": B['email'], "image": SITE_URL + "assets/images/living-coffered-d.webp",
            "address": {"@type": "PostalAddress", "streetAddress": B['address'], "addressLocality": B['city'], "addressRegion": B['state'], "addressCountry": "IN"},
            "areaServed": [{"@type": "Place", "name": a + ", " + B['city']} for a in B['areas']], "priceRange": "₹₹",
            "openingHours": "Mo-Sa 09:30-19:00", "knowsAbout": ["Home interior design", "Modular kitchens", "Office interiors", "Commercial interiors"]}


FONT_HREF = 'https://fonts.googleapis.com/css2?family=Teko:wght@300;400;500;600&amp;family=Poppins:wght@300;400;500;600&amp;display=swap'


def page(pid, path, title, desc, body, crumbs=None, faqs=None, og_img='living-coffered', hub=None, extra_ld=None, noindex=False, body_cls=''):
    depth = 0 if path == '' else path.count('/') + 1
    root = '../' * depth
    canon = SITE_URL + (path + '/' if path else '')
    lds = [business_ld()] if pid in ('home', 'contact', 'about') else []
    if crumbs:
        items = [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE_URL}]
        for i, (n, p) in enumerate(crumbs):
            items.append({"@type": "ListItem", "position": i + 2, "name": n, "item": SITE_URL + (p + '/' if p else '')})
        lds.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items})
    if faqs:
        lds.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]})
    if extra_ld:
        lds.append(extra_ld)
    ld = ''.join(f'<script type="application/ld+json"{" id=\"ld-business\"" if i == 0 and pid in ("home", "contact", "about") else ""}>{json.dumps(x, ensure_ascii=False)}</script>' for i, x in enumerate(lds))
    full_title = f'{title} | {B["name"]}' if pid != 'home' else f'{B["name"]} | Interior Designers in {B["city"]}'
    robots = 'noindex,nofollow' if noindex else 'index,follow,max-image-preview:large'
    h = f'''<!DOCTYPE html>
<html lang="en-IN" class="lock-pending" data-root="{root}" data-page="{pid}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{esc(full_title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canon}">
<meta name="theme-color" content="#161512">
<meta property="og:type" content="website"><meta property="og:site_name" content="{esc(B['name'])}"><meta property="og:title" content="{esc(full_title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{SITE_URL}assets/images/{og_img}-d.webp"><meta property="og:locale" content="en_IN">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(full_title)}"><meta name="twitter:description" content="{esc(desc)}"><meta name="twitter:image" content="{SITE_URL}assets/images/{og_img}-d.webp">
<link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONT_HREF}" id="font-link">
<link rel="stylesheet" href="{root}assets/css/styles.css">
<link rel="stylesheet" href="{root}assets/css/responsive.css">
<noscript><style>html.lock-pending body{{visibility:visible}}</style></noscript>
{ld}
<script src="{root}assets/js/site-config.js"></script>
<script src="{root}assets/js/protect.js"></script>
<script src="{root}assets/js/xlsx-lite.js" defer></script>
<script src="{root}assets/js/tenant.js" defer></script>
<script src="{root}assets/js/navigation.js" defer></script>
<script src="{root}assets/js/gallery.js" defer></script>
<script src="{root}assets/js/effects.js" defer></script>
<script src="{root}assets/js/main.js" defer></script>
</head>
<body class="{body_cls}">
{header(root, pid if not hub else hub)}
<main id="main">
{body(root)}
</main>
{footer(root)}
</body>
</html>'''
    d = os.path.join(OUT, path)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(h)
    return root


def crumbs_html(root, crumbs):
    li = f'<li><a href="{L(root, "")}">Home</a></li>'
    for i, (n, p) in enumerate(crumbs):
        li += f'<li aria-current="page">{esc(n)}</li>' if i == len(crumbs) - 1 else f'<li><a href="{L(root, p)}">{esc(n)}</a></li>'
    return f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{li}</ol></nav>'


def page_hero(root, pid, crumbs, title, sub, img='living-coffered'):
    return (f'<section class="page-hero" data-section="{pid}.hero"><div class="ph-media">{pic(img, root, alt="", ekey=pid + ".hero.img", priority=True)}</div>'
            '<svg class="ph-geo" viewBox="0 0 400 400" aria-hidden="true"><g fill="none" stroke="currentColor"><circle cx="200" cy="200" r="190"/><circle cx="200" cy="200" r="140"/><path d="M200 10v380M10 200h380M66 66l268 268M334 66L66 334"/></g></svg>'
            f'<div class="wrap ph-inner">{E("h1", pid + ".hero.title", esc(title), "split-words")}{E("p", pid + ".hero.sub", esc(sub), "lead fade-up")}{crumbs_html(root, crumbs)}</div></section>')


def gallery_grid(root, keys, pid, caps=True, layout='mosaic'):
    out = ''
    for i, k in enumerate(keys):
        out += (f'<button class="g-item shield" type="button" data-full="{root}assets/images/{k}-d.webp" data-cat="{" ".join(IMG[k]["cats"])}" aria-label="View larger: {esc(IMG[k]["alt"])}">'
                f'{pic(k, root, ekey=f"{pid}.g{i}")}' + (f'<span class="cap"><span>{esc(IMG[k]["alt"])}</span>{icon("arrow")}</span>' if caps else '') + '</button>')
    return f'<div class="g-grid {layout}" data-gallery>{out}</div>'


def cta(root, pid, img='living-panoramic'):
    return (f'<section class="cta-band" data-section="{pid}.cta"><div class="cta-media">{pic(img, root, alt="", ekey=pid + ".cta.img")}</div><div class="wrap cta-inner reveal">'
            f'{eyebrow(pid + ".cta.eyebrow", "Start your project", True)}{E("h2", pid + ".cta.title", "Ready to design a space you will love coming home to?", "reveal-text")}'
            f'{E("p", pid + ".cta.text", "Share your floor plan and a few photos. We will suggest a layout, materials and a clear estimate, with no obligation.")}'
            f'<div class="actions">{btn(L(root, "consultation"), "Book a consultation", "primary")}{wa_btn()}</div></div></section>')


def faq_html(pid, faqs):
    items = ''.join(f'<details{" open" if i == 0 else ""}><summary><span class="fq-n">{i + 1:02d}</span><span data-e="{pid}.faq{i}.q">{esc(q)}</span><span class="fq-ic" aria-hidden="true"></span></summary><div class="ans" data-e="{pid}.faq{i}.a">{esc(a)}</div></details>' for i, (q, a) in enumerate(faqs))
    return f'<div class="faq">{items}</div>'


def map_block():
    return f'<div class="map" data-map><div class="map-load"><p>Loading map… <a data-link="maps" href="#" target="_blank" rel="noopener">Open in Google Maps</a></p></div></div>'


ALL_SERVICES = [('home-interior', s[0], s[1]) for s in HOME] + [('office-interior', s[0], s[1]) for s in WORKS] + [('commercial-interior', s[0], s[1]) for s in WORKS]


def contact_form(root, pid, full=False):
    opts = ''
    for g, gname, _, items, _ in GROUPS:
        opts += f'<optgroup label="{esc(gname)}">' + ''.join(f'<option>{esc(s[1])} ({esc(gname)})</option>' for s in items) + '</optgroup>'
    extra = ''
    if full:
        extra = f'''<div class="row"><div class="field"><label for="{pid}-type">Property type</label><select id="{pid}-type" name="property"><option value="">Choose one</option><option>Apartment</option><option>Independent house / villa</option><option>Office</option><option>Shop / showroom</option><option>Clinic / hospital</option><option>Café / restaurant</option><option>Other</option></select></div>
<div class="field"><label for="{pid}-budget">Approximate budget</label><select id="{pid}-budget" name="budget"><option value="">Prefer to discuss</option><option>Under ₹3 lakh</option><option>₹3 – 6 lakh</option><option>₹6 – 10 lakh</option><option>₹10 – 20 lakh</option><option>Above ₹20 lakh</option></select></div></div>'''
    return f'''<form class="form" data-wa-form novalidate>
<div class="row"><div class="field"><label for="{pid}-name">Your name</label><input id="{pid}-name" name="name" autocomplete="name" required maxlength="80"></div>
<div class="field"><label for="{pid}-phone">Phone number</label><input id="{pid}-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" required maxlength="16" pattern="[0-9+ -]{{8,16}}"></div></div>
<div class="row"><div class="field"><label for="{pid}-service">Service needed</label><select id="{pid}-service" name="service"><option value="">Choose a service</option>{opts}</select></div>
<div class="field"><label for="{pid}-date">Preferred visit date</label><input id="{pid}-date" name="date" type="date"></div></div>
{extra}<div class="field"><label for="{pid}-loc">Location / area</label><input id="{pid}-loc" name="location" autocomplete="address-level2" maxlength="80"></div>
<div class="field"><label for="{pid}-msg">Tell us about your project</label><textarea id="{pid}-msg" name="message" maxlength="800" placeholder="e.g. 3BHK, new flat, need kitchen and wardrobes"></textarea></div>
<button class="btn btn-wa btn-block" type="submit">{icon('wa', 'icon')}<span>Send enquiry on WhatsApp</span></button>
<p class="form-note">Your details open in WhatsApp as a message to us. Nothing is stored on this website.</p>
<p class="form-msg" role="status" aria-live="polite"></p></form>'''


def contact_list():
    return f'''<ul class="c-list"><li><span class="ic">{icon('phone')}</span><div><small>Call us</small><a data-link="tel" href="{tel()}" data-bind="phone">{esc(B['phone'])}</a></div></li>
<li><span class="ic">{icon('wa')}</span><div><small>WhatsApp</small><a data-link="wa" href="https://wa.me/{B['whatsapp']}" target="_blank" rel="noopener">Chat with a designer</a></div></li>
<li><span class="ic">{icon('mail')}</span><div><small>Email</small><a data-link="mailto" href="mailto:{B['email']}" data-bind="email">{esc(B['email'])}</a></div></li>
<li><span class="ic">{icon('pin')}</span><div><small>Studio</small><span data-bind="address">{esc(B['address'])}</span> <a class="c-dir" data-link="maps" href="#" target="_blank" rel="noopener">Get directions</a></div></li>
<li><span class="ic">{icon('clock')}</span><div><small>Hours</small><span data-bind="hours">{esc(B['hours'])}</span></div></li></ul>'''


def initials(n):
    ws = [w for w in n.replace('[', '').replace(']', '').replace('&', ' ').split() if w.lower() not in ('name', 'founder', 'and')]
    if ws and ws[0][0].isdigit():
        return ws[0].upper()[:3]
    return ''.join(w[0] for w in ws[:2]).upper()
