# Security & quality checklist

Every check below was run with automated browser tests (headless Chrome via Playwright) on 20 Dec 2026, before delivery. ✅ = passed.

## A. Attacks through the address bar (URL tampering and poisoning)
- ✅ `?c=<script>alert(1)</script>` → refused ("Demo link not valid"); nothing runs.
- ✅ `?c=../../data/customers` (path traversal) → refused.
- ✅ Duplicate or injected parameters (`&c=evil"><svg onload=…>`) → ignored.
- ✅ Unknown customer slug → "Demo not found". The default business is never shown under a fake link.
- ✅ Paused (`active=no`) and expired (`expires_on`) customers → blocked screen.
- ✅ Only lowercase letters, digits and hyphens are accepted as a slug (`^[a-z0-9][a-z0-9-]{1,48}$`).

## B. Cross-site scripting (XSS) and content injection
The site was fed a poisoned Excel row and a poisoned published file. None of these ran:
- ✅ HTML/script in business name, phone, email, areas → shown as plain text.
- ✅ `javascript:` in Facebook / Maps / button links → link removed.
- ✅ CSS injection in colour (`red;}</style><script>…`) → ignored, default colour kept.
- ✅ CSS `@import` injection in font name → ignored.
- ✅ HTML in dashboard text (`<img onerror>`) → shown as text.
- ✅ `javascript:` or external image URLs → ignored (only `media/<slug>/…` and `assets/images/…` are allowed).
- ✅ Search box: `?q="><img src=x onerror=alert(1)>` is shown as plain text and no element is created.
- ✅ No script dialogs fired during any test. No inline scripts are added to pages.
- ✅ Content-Security-Policy on every page: scripts only from the site itself, no `eval`, no plugins, and frames limited to YouTube (privacy mode) and Google Maps.
- ✅ All dynamic text uses `textContent`. `innerHTML` is never used with customer data.

## C. Database and server
- ✅ No database and no server code on the website, so SQL injection does not apply.
- ✅ The publish Worker is the same code as the earlier Aaranya build, where it passed 12 tests (only sample names changed). It wasn't re-deployed in this round:
  - wrong password → 401
  - requests from other websites → 403
  - forged or altered session token → 401
  - customer A publishing to customer B → 403
  - file path outside the customer's own folder → rejected
  - script disguised as an image → rejected (content check)
  - `javascript:` link → rejected
  - image quota exceeded → 402
  - valid publish → commits media, then the site file
  - 5 wrong passwords → locked for 10 minutes
- ✅ The GitHub token lives only in the Worker's encrypted secrets, never in the browser or the repo.

## D. "Changing content in Chrome DevTools"
- ✅ DevTools edits change only that visitor's own screen. The live site can change only through the Worker (password + server checks).
- ✅ A console warning tells visitors that changes are local and not saved.
- ✅ The dashboard can't be used without signing in (hidden until login). Wrong passwords are rejected, and 5 failures cause a lock-out.

## E. Copying and cloning (deterrents)
- ✅ Copy served from another domain (simulated `clone-site.test`) → blank "Unlicensed copy" screen, styles disabled.
- ✅ The host is checked twice (`protect.js` and `tenant.js`), so deleting one script does not unlock a copy. The page stays hidden until the check passes.
- ✅ Site embedded in another site's frame → refuses to render (clickjacking protection).
- ✅ Right-click on images blocked. Ctrl+S (Save As) and Ctrl+U (View Source) blocked. Image drag-to-desktop blocked.
- ✅ Images ignore pointer events and gallery images sit under an invisible shield layer, so "Save image as" never targets the photo. Long-press save is disabled on iPhone (`-webkit-touch-callout`).
- ✅ Uploaded videos hide the download button and picture-in-picture. Showreels stream from YouTube.
- ✅ `robots.txt` asks AI crawlers (GPTBot, ChatGPT-User, CCBot, Google-Extended, ClaudeBot, anthropic-ai, PerplexityBot, Bytespider) and mirroring tools (HTTrack, WebCopier, Wget) not to collect content.
- ⚠️ **Honest limit:** nothing shown in a browser can be made 100% uncopyable. Screenshots, screen recording and reading the files remain possible for a determined person. These measures stop casual saving, mirroring tools and lazy cloning.
- ⚠️ Before sending demos, set `allowFileProtocol: false` in `site-config.js` so saved copies won't open from disk. It is `true` now so you can test by opening `index.html`.

## F. Quality checks (all ✅)
- ✅ 94 HTML files (91 pages + 404 + dashboard + password tool), 18,496 internal links and asset references checked: **0 broken**.
- ✅ **0 horizontal overflow**, no cut-off menu text and no tap targets under 24px in 364 page loads: 26 representative pages (every page type) × 14 widths (320, 360, 375, 390, 393, 414, 430, 768, 820, 1024, 1280, 1366, 1440, 1920 px). The homepage was also checked at 1680 and 2560 px.
- ✅ 0 JavaScript errors across all page loads.
- ✅ Exactly one H1 per page. Unique titles and meta descriptions on every page.
- ✅ Valid JSON-LD (LocalBusiness + ProfessionalService, BreadcrumbList, FAQPage only where FAQs are visible, BlogPosting on articles).
- ✅ All images have alt text, width and height. None use `loading="lazy"`. No IntersectionObserver.
- ✅ No external image domains in the code. All photos are served from `assets/images/`.
- ✅ Mega menu: opens on hover, click and keyboard, sits directly under the header inside the screen, and closes on Escape, outside click and scroll.
- ✅ Mobile drawer: opens, accordions expand, background scroll is locked, the scroll position is restored exactly after closing, it closes on link tap, the close button and Escape, and focus is trapped while open.
- ✅ Multi-tenant: 3 sample customers show their own name, city, colours and fonts. Menu control and section hiding work (the Madurai sample shows 9 pages and no pricing). Paused, unknown and malformed links are blocked.
- ✅ Dashboard: login, click-to-edit text, 3-step undo/redo per section (4 edits → 3 undos available → redo works), 20 section toggles on the homepage, media meters and wrong-size guidance.
- ✅ The site works when `index.html` is opened directly.

## G. Before go-live (your to-do)
- [ ] Deploy the Worker and set `publishEndpoint` (until then, customers can only export packages).
- [ ] Change the sample passwords and give each customer a strong unique password (10+ characters).
- [ ] Set `allowedHosts` to your real host(s) and `allowFileProtocol: false`.
- [ ] Replace placeholder phone numbers, emails, addresses, sample testimonials and indicative prices.
- [ ] Replace `YOUR-GITHUB-USERNAME/YOUR-REPO` in canonical URLs, `sitemap.xml` and `robots.txt`.
- [ ] Have the legal pages reviewed.
