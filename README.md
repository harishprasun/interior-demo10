# Kalpa Interiors – multi-customer interior design website (Intereal-style layout)

A static website for interior design businesses in India, built with plain HTML5, CSS3 and vanilla JavaScript. It runs on GitHub Pages with no build step.

"Kalpa Interiors" is a dummy name, and all contact details are placeholders.

The layout follows the section flow and page set of the Intereal reference template. The code, text, icons and patterns are all new; nothing was copied from the template. The look is deliberately different from the earlier Aaranya build: the reference site's Teko + Poppins fonts and bronze palette, sharp edges, arch-shaped image masks and art-deco line patterns.

## What's inside

| | |
|---|---|
| Pages | 91 content pages + `404.html` + dashboard (`admin/`) |
| Service pages | 14 Home Interior, 13 Office Interior, 13 Commercial Interior (+ 3 hub pages + "All services") |
| Intereal page set | Home, About, Our Team (+4 profiles), Careers (+3 openings), FAQ, Pricing, Testimonials, Coming Soon, 404, Search, Services list + detail, Projects list + 6 project pages, Blog list + 6 articles, Contact, Consultation ("Get a Quote") |
| Other pages | Gallery, Portfolio (+6 categories), Our Process, Privacy, Terms, Cookie, Disclaimer, Refund & Return, Sitemap |
| Photos | 105 free-licensed photos (Unsplash/Pexels), stored in `assets/images/`. Each has 3 crops: `-d` 1600×1000 (laptop), `-t` 1024×768 (tablet), `-m` 720×900 (mobile), served with `<picture>` |
| Customers | `data/customers.xlsx`: one row per customer |
| Dashboard | `admin/index.html`: visual editor, sections, business info, theme, media, menu, publish |
| Publish service | `worker/publish-worker.js`: a free Cloudflare Worker that saves dashboard changes to GitHub |

### Homepage, top to bottom
1. Top bar (phone, email, hours, social, Get a Quote) and sticky header with mega menus
2. Hero slider: 3 full-bleed slides with word-by-word headline animation, one CTA each, rotating badge, progress bar, swipe and keyboard support
3. Trust strip (4 promises) and a scrolling "materials we specify" band
4. About the studio: arch image collage, checklist, signature, call button
5. Services: "Solutions for every corner" (Home / Office / Commercial)
6. Why us: animated progress bars showing how a typical project schedule is split
7. Why choose us: 4 feature tiles
8. Portfolio preview: 10 shots with Kitchen / Pooja / Wardrobe / Living / Bedroom filters and a lightbox
9. Work process (4 steps)
10. Projects (6 cards)
11. Signature showreel (YouTube, loads only when pressed) with CTA
12. Testimonials (sample-marked, with a video testimonial card)
13. Team (placeholders)
14. Counters
15. Pricing (indicative packages)
16. Book-an-appointment band
17. FAQ (with FAQ schema)
18. Blog (latest 3 articles)
19. Service areas and Instagram-style grid
20. Contact form (sends to WhatsApp) and Google Map
21. Footer with newsletter, plus a sticky Call / WhatsApp / Book bar (a floating pill on tablet and laptop)

Every section can be hidden per customer.

```
index.html  about/ team/ careers/ services/ home-interior/ office-interior/ commercial-interior/
projects/ portfolio/ gallery/ process/ pricing/ testimonials/ faq/ blog/ contact/ consultation/
search/ coming-soon/ privacy-policy/ terms-and-conditions/ cookie-policy/ disclaimer/
refund-and-return-policy/ sitemap/ admin/
assets/css/   styles.css, responsive.css, admin.css
assets/js/    site-config.js (central settings), tenant.js, protect.js, navigation.js, effects.js,
              gallery.js, main.js, xlsx-lite.js, editor.js, admin.js
assets/images/ photos (3 sizes each)
data/customers.xlsx       customers sheet (Excel)
data/sites/<slug>.json    each customer's published dashboard changes
data/services.json        all service content
data/image-manifest.json  which photo is used for which service
data/pages.json           page list (dashboard, search and menu control)
worker/                   publish service + setup guide
tools/hash-password.html  creates password hashes for the Excel sheet
tools/generator/          Python scripts that generated the pages (optional, for bulk edits)
sitemap.xml  robots.txt  404.html  .nojekyll  IMAGE-CREDITS.md  SECURITY-CHECKLIST.md
```

## 1. Put it on GitHub Pages

1. Create a repository, for example `interior-sites`, and upload everything in this folder. Keep the folder structure.
2. Go to **Settings → Pages → Source: Deploy from branch → main / root**.
3. Your site will be at `https://<username>.github.io/interior-sites/`. It works inside a repository subfolder because all links are relative.
4. Open `assets/js/site-config.js` and add your host to `allowedHosts`. `*.github.io` is allowed by default. Add your custom domain too if you have one.
5. Replace `https://YOUR-GITHUB-USERNAME.github.io/YOUR-REPO/` in the pages, `sitemap.xml` and `robots.txt` with your real address. A find-and-replace across the folder does it.

## 2. Customers and unique demo links (multi-tenancy)

Each row in `data/customers.xlsx` is one customer. A customer's link is:

```
https://<username>.github.io/interior-sites/?c=<slug>
```

These samples are included:

| Link | Shows |
|---|---|
| `?c=kalpa-demo` (or no `?c`) | Default demo (password `Kalpa@2026`) |
| `?c=nest-studio-r5t1` | Chennai business, sage theme, Cormorant Garamond + Manrope (password `NestStudio@2026`) |
| `?c=mandala-homes-p3w8` | Madurai business, maroon theme, Cinzel + Lato, **only 9 pages in the menu** and pricing hidden (password `Mandala@2026`) |
| `?c=paused-demo-x1` | `active = no` → "Demo paused" screen |
| `?c=anything-else` | "Demo not found" |

Change these sample passwords before you share anything.

The customer's slug carries through every link, so they always see their own name, phone, WhatsApp, email, address, hours, map, social links, colours and fonts. The sheet's **How to use** tab explains each column. Page IDs for `visible_pages` are on the **Pages** tab, and section IDs for `hidden_sections` are on the **Sections** tab.

**Demo menu control:** put `all` in `visible_pages`, or list only the page IDs you want to show (for example 5–10 pages). Dropdowns show only the listed pages and disappear when none of their pages are listed. Customers can also change this from the dashboard's **Menu** tab.

To add a customer: add a row, create their password hash with `tools/hash-password.html` and paste it into `admin_password_sha256`. Upload the sheet to `data/` and commit. Add random characters to slugs (e.g. `sharma-q8t3`) so links can't be guessed.

Opening `index.html` directly from disk shows the default business. Customer switching, search and the dashboard need the site to be served from GitHub Pages or a local server (`python3 -m http.server`).

## 3. Dashboard (for your customers)

Open `https://<username>.github.io/interior-sites/admin/?c=<slug>` and sign in with the customer's slug and password.

* **Edit:** click any heading, paragraph, button, image or video on the live preview, like Elementor. Switch the preview between mobile, tablet and laptop sizes.
* **Pages:** the dropdown opens any of the 91 pages.
* **Sections:** show or hide any section. Each section keeps its last **3 changes**, with undo (↶) and redo (↷).
* **Business:** name, phone, WhatsApp, email, address, areas, hours, map and social links, all validated.
* **Theme:** 6 ready-made palettes, custom colours and 16 Google Fonts, with a live preview.
* **Media:** each image needs a laptop (1600×1000), tablet (1024×768) and mobile (720×900) version. A wrong-sized upload gets a message saying exactly what is wrong, 4 ways to fix it (Squoosh/iLoveIMG, phone crop, Canva) and a **"Fix it for me"** button that crops and resizes in the browser. Videos are checked for shape, resolution, length and size. Meters show **200 images / 30 videos / 1 GB** (set per customer in Excel). The homepage hero accepts an optional silent background video (separate laptop and mobile files).
* **Menu:** choose which pages appear in the menu, footer and sitemap.
* **Publish:** see below.

### Publishing

| Mode | When | How |
|---|---|---|
| **Live publish (recommended)** | Customers publish themselves | Deploy `worker/publish-worker.js` (see `worker/README.md`, free Cloudflare plan) and put its URL in `publishEndpoint` in `site-config.js`. Changes go live in about a minute. |
| **GitHub (owner only)** | You publish for a customer | Publish tab → your GitHub owner, repo and a fine-grained token. The token stays in that browser tab. Never give it to customers. |
| **Download package** | No Worker yet | The customer downloads a `.zip`, and you upload its files to the repo. |

## 4. Enquiry form, newsletter and search

* The enquiry and consultation forms open WhatsApp with the enquiry already typed in. Nothing is stored on the website, and the form doesn't pretend to send email. To also receive enquiries by email, create a free form at formspree.io and put its URL in `formEndpoint` in `site-config.js`.
* The footer newsletter opens the visitor's email app addressed to the business. It posts to Formspree instead if `formEndpoint` is set.
* Search (`search/`) looks through all page titles and service descriptions in the browser. It skips pages hidden from a customer's menu.

## 5. Decisions made where the brief conflicted

* **"Replica of the reference" vs "original, not a template":** the site follows Intereal's structure: top bar, sticky menu with Get a Quote, hero slider, about block with signature, services, why-us bars, features, process, projects, showreel CTA, testimonials, team, counters, appointment band, FAQ, blog, newsletter footer and floating booking widget. It also has Intereal's page set (team, careers, pricing, coming soon, search, blog, consultation). The code, copy, icons and images are original or free-licensed. **Intereal is a paid Envato template. If you also want to use its actual files, check that your Envato licence allows reselling sites built from it to your clients.**
* **Menu:** the brief's own menu (Home, About, Home/Office/Commercial Interior mega menus, Projects, Gallery, Contact with Privacy/Terms/Sitemap) is used. Intereal's "Pages" and "Blog" items live under About and Projects so the bar fits on a 1280px laptop.
* **Fonts and colours:** the same fonts as the reference site, confirmed from its stylesheet: **Teko** (headings) and **Poppins** (body). The bronze accent (#8a6a3a) is a slightly darker version of the reference bronze (#906E49), so white button text meets contrast guidelines. Fonts and colours can be changed per customer.
* **Lazy loading:** the detailed spec says eager-only, so every image uses `loading="eager"`. To keep phones fast, each image has a 720px mobile crop (about 60–120 KB WebP), the first hero slide uses `fetchpriority="high"`, and videos and maps load only when needed. Scroll animations use a scroll listener, not IntersectionObserver.
* **Image sources:** the brief both allows and forbids Unsplash/Pexels, and the "image website" it mentions was never supplied. All photos are free-licensed Unsplash/Pexels images, **downloaded and served from your own repo** (no hotlinking). Credits are in `IMAGE-CREDITS.md`, and the mapping is in `data/image-manifest.json`.
* **No invented facts:** testimonials are marked "Sample review", team members are "[Name]" placeholders with monogram tiles, counters show facts about the website itself (40+ services, 3 studios, 8-step process), and prices are marked "indicative". Replace them before going live.
* **Commercial Interior menu:** uses the 13 items from the brief.
* **ZIP name:** the brief said "petclinic", which looks like a copy-paste slip, so the ZIP is named `kalpa-interiors-static-site.zip`.

## 6. Limits

* **Copy protection is a deterrent, not a guarantee.** Anything a browser can display can be screenshotted or recorded. The site does the following:
  * It blocks right-click, Save As, View Source and DevTools shortcuts, image dragging and iPhone long-press saving. Images can't be targeted directly.
  * It checks the host in two separate scripts and refuses to render on any domain not in `allowedHosts`. Mirrored copies (HTTrack, "Save page") show "Unlicensed copy". Set `allowFileProtocol: false` to also block copies opened from disk.
  * It refuses to render inside another site's frame.
  * Its `robots.txt` asks AI crawlers and mirroring tools to stay away.

  A determined developer can still read the files.
* **Security on a static host:** there is no database, so SQL injection doesn't apply. DevTools changes affect only that visitor's screen. The real protection is server-side: only the Worker can write to the repo, and it checks passwords, file types and quotas. Without the Worker, the Excel password check only protects the preview dashboard, because the sheet is public. Use the Worker before giving dashboards to customers. See `SECURITY-CHECKLIST.md`.
* **Billing** for extra media isn't automated. The dashboard and Worker block uploads beyond each plan. Raise the limits in Excel (and the Worker's TENANTS setting) when a customer pays.
* **GitHub limits:** keep the repo under about 1 GB and single files under 100 MB. For many customers with lots of video, move media to Cloudflare R2.
* The legal pages are templates. Have them reviewed for your business.

## 7. Regenerating pages (optional)

`tools/generator/build.py` rebuilds every HTML page: `python3 tools/generator/build.py .` from this folder. Then run `python3 tools/generator/make_xlsx.py .` to refresh the Pages/Sections tabs in the Excel sheet. This needs Python 3 and `openpyxl`. Warning: `make_xlsx.py` recreates the sample customers sheet, so back up your real `customers.xlsx` first.
