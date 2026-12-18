#!/usr/bin/env python3
"""Build the service and service-area pages for chagrinvalleycornerstone.com.

Content lives in content.py. Run from the repo root:
    python3 _build/build_pages.py
Each page is written to /<slug>/index.html so GitHub Pages serves it at /<slug>/.
Folders starting with "_" are not published by GitHub Pages (Jekyll), so this script stays private.
"""
import html
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from content import AREAS, AREA_HUB, SERVICES  # noqa: E402

SITE = "https://chagrinvalleycornerstone.com"
BIZ_ID = SITE + "/#business"
GOOGLE_MAPS = "https://maps.google.com/?cid=884905663314224149"
GOOGLE_REVIEW = "https://g.page/r/CRVkkykD0UcMEBM/review"
PHONE_DISPLAY = "(440) 840-3322"
PHONE_TEL = "+14408403322"
EMAIL = "chagrinvalleycornerstone@gmail.com"
WEB3FORMS_KEY = "29521fc2-4ebd-4953-b639-0bccf4937f5a"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

e = html.escape


def ld(obj):
    return '<script type="application/ld+json">\n' + json.dumps(obj, indent=2, ensure_ascii=False) + "\n</script>"


def nav():
    return f"""<nav class="site-nav" aria-label="Main">
  <div class="container nav-inner">
    <a href="/" class="nav-logo">
      <img src="/cvc-logo.png" alt="" width="40" height="40" />
      <span><span class="wordmark">Chagrin Valley Cornerstone</span><span class="sub">General Contractor · Chagrin Falls, OH</span></span>
    </a>
    <ul class="nav-links">
      <li><a href="/services/">Services</a></li>
      <li><a href="/service-areas/">Service Areas</a></li>
      <li><a href="/our-work/">Our Work</a></li>
      <li><a href="/reviews/">Reviews</a></li>
      <li><a href="/about/">About</a></li>
    </ul>
    <a href="tel:{PHONE_TEL}" class="nav-cta">Call {PHONE_DISPLAY}</a>
  </div>
</nav>"""


def footer():
    svc = "\n".join(f'          <li><a href="/{s["slug"]}/">{e(s["short"])}</a></li>' for s in SERVICES)
    areas = "\n".join(f'          <li><a href="/{a["slug"]}/">{e(a["name"])}</a></li>' for a in AREAS)
    return f"""<footer class="site-footer">
  <div class="container">
    <div class="footer-top">
      <div class="brand">
        <img src="/cvc-logo.png" alt="" width="48" height="48" />
        <div class="wordmark">Chagrin Valley Cornerstone</div>
        <p>General contractor with a licensed architect on staff. Based in Chagrin Falls, OH 44022 and serving the Chagrin Valley since 2013.</p>
        <p style="margin-top:0.8rem">58 Philomethian St<br>Chagrin Falls, OH 44022<br><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a><br><a href="{GOOGLE_MAPS}" target="_blank" rel="noopener">Find us on Google &rarr;</a><br><a href="{GOOGLE_REVIEW}" target="_blank" rel="noopener">Leave a review &rarr;</a></p>
        <div class="social-links"><a href="https://www.facebook.com/profile.php?id=61597692963173" target="_blank" rel="noopener" aria-label="Chagrin Valley Cornerstone on Facebook"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="currentColor"><path d="M24 12.07C24 5.41 18.63 0 12 0S0 5.41 0 12.07C0 18.1 4.39 23.1 10.13 24v-8.44H7.08v-3.49h3.05V9.41c0-3.02 1.79-4.69 4.53-4.69 1.31 0 2.68.24 2.68.24v2.97h-1.51c-1.49 0-1.96.93-1.96 1.88v2.26h3.33l-.53 3.49h-2.8V24C19.61 23.1 24 18.1 24 12.07z"/></svg></a><a href="https://www.instagram.com/chagrinvalleycornerstone/" target="_blank" rel="noopener" aria-label="Chagrin Valley Cornerstone on Instagram"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="currentColor"><path d="M12 2.16c3.2 0 3.58.01 4.85.07 1.17.05 1.8.25 2.23.41.56.22.96.48 1.38.9.42.42.68.82.9 1.38.16.42.36 1.06.41 2.23.06 1.27.07 1.65.07 4.85s-.01 3.58-.07 4.85c-.05 1.17-.25 1.8-.41 2.23-.22.56-.48.96-.9 1.38-.42.42-.82.68-1.38.9-.42.16-1.06.36-2.23.41-1.27.06-1.65.07-4.85.07s-3.58-.01-4.85-.07c-1.17-.05-1.8-.25-2.23-.41a3.7 3.7 0 0 1-1.38-.9 3.7 3.7 0 0 1-.9-1.38c-.16-.42-.36-1.06-.41-2.23C2.17 15.58 2.16 15.2 2.16 12s.01-3.58.07-4.85c.05-1.17.25-1.8.41-2.23.22-.56.48-.96.9-1.38.42-.42.82-.68 1.38-.9.42-.16 1.06-.36 2.23-.41C8.42 2.17 8.8 2.16 12 2.16zM12 0C8.74 0 8.33.01 7.05.07 5.78.13 4.9.33 4.14.63a5.86 5.86 0 0 0-2.13 1.38A5.86 5.86 0 0 0 .63 4.14C.33 4.9.13 5.78.07 7.05.01 8.33 0 8.74 0 12s.01 3.67.07 4.95c.06 1.27.26 2.15.56 2.91.31.79.72 1.46 1.38 2.13a5.86 5.86 0 0 0 2.13 1.38c.76.3 1.64.5 2.91.56C8.33 23.99 8.74 24 12 24s3.67-.01 4.95-.07c1.27-.06 2.15-.26 2.91-.56a5.86 5.86 0 0 0 2.13-1.38 5.86 5.86 0 0 0 1.38-2.13c.3-.76.5-1.64.56-2.91.06-1.28.07-1.69.07-4.95s-.01-3.67-.07-4.95c-.06-1.27-.26-2.15-.56-2.91a5.86 5.86 0 0 0-1.38-2.13A5.86 5.86 0 0 0 19.86.63C19.1.33 18.22.13 16.95.07 15.67.01 15.26 0 12 0zm0 5.84a6.16 6.16 0 1 0 0 12.32 6.16 6.16 0 0 0 0-12.32zM12 16a4 4 0 1 1 0-8 4 4 0 0 1 0 8zm6.4-11.85a1.44 1.44 0 1 0 0 2.88 1.44 1.44 0 0 0 0-2.88z"/></svg></a><a href="https://www.houzz.com/pro/will-leonetti/chagrin-valley-cornerstone" target="_blank" rel="noopener" aria-label="Chagrin Valley Cornerstone on Houzz"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="currentColor"><path d="M6.4 0v24h7.2v-7.2h4.8V24h7.2V9.6L10.8 5.4V0z" transform="translate(-3.2 0)"/></svg></a><a href="https://nextdoor.com/page/chagrin-valley-cornerstone-chagrin-falls-oh" target="_blank" rel="noopener" aria-label="Chagrin Valley Cornerstone on Nextdoor"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="currentColor"><path d="M12 2 1 11h3v11h6v-7h4v7h6V11h3z"/></svg></a></div>
      </div>
      <div>
        <h4>Services</h4>
        <ul>
{svc}
        </ul>
      </div>
      <div>
        <h4>Service Areas</h4>
        <ul>
          <li><a href="/">Chagrin Falls</a></li>
{areas}
        </ul>
      </div>
      <div>
        <h4>Company</h4>
        <ul>
          <li><a href="/about/">About Us</a></li>
          <li><a href="/services/">All Services</a></li>
          <li><a href="/our-work/">Our Work</a></li>
          <li><a href="/reviews/">Reviews</a></li>
          <li><a href="/#process">Our Process</a></li>
          <li><a href="/#contact">Contact</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <p>© 2026 Chagrin Valley Cornerstone LLC. All rights reserved.</p>
      <span>Mon–Fri 7am–6pm · Sat 8am–2pm by appointment</span>
    </div>
  </div>
</footer>"""


def quote_section(page_label, heading_html, intro):
    options = "\n".join(f"              <option>{e(s['short'])}</option>" for s in SERVICES)
    return f"""<section class="quote" id="quote">
  <div class="container quote-grid">
    <div>
      <span class="tag">Free Estimate</span>
      <h2>{heading_html}</h2>
      <p>{e(intro)}</p>
      <p>Will, the owner, reviews every request himself and calls you back, usually the same day.</p>
      <ul class="contact-list">
        <li>Call: <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
        <li>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></li>
      </ul>
    </div>
    <form class="lead-form" action="https://api.web3forms.com/submit" method="POST" onsubmit="return sendLeadForm(event, this)">
      <input type="hidden" name="subject" value="New Quote Request — {e(page_label)} (Chagrin Valley Cornerstone)">
      <input type="hidden" name="access_key" value="{WEB3FORMS_KEY}">
      <input type="hidden" name="from_name" value="Chagrin Valley Cornerstone Website">
      <input type="hidden" name="source" value="{e(page_label)} page form">
      <input type="checkbox" name="botcheck" style="display:none" tabindex="-1" autocomplete="off" aria-hidden="true">
      <label>Full name<input type="text" name="name" autocomplete="name" required></label>
      <div class="row">
        <label>Phone<input type="tel" name="phone" autocomplete="tel" required></label>
        <label>Email<input type="email" name="email" autocomplete="email"></label>
      </div>
      <div class="row">
        <label>Project
          <select name="project" required>
            <option value="" disabled selected>Choose one</option>
{options}
            <option>Something else</option>
          </select>
        </label>
        <label>Town<input type="text" name="town" placeholder="e.g. Solon"></label>
      </div>
      <label>Tell us about your project<textarea name="message" placeholder="What you want to build or change, and your timeline"></textarea></label>
      <button type="submit">Get My Free Estimate</button>
      <p class="note">No obligation · Free, no-pressure estimates</p>
    </form>
  </div>
</section>"""


def faq_section(faqs, heading):
    items = "\n".join(
        f"""    <details>
      <summary><h3>{e(q)}</h3></summary>
      <p>{a}</p>
    </details>""" for q, a in faqs
    )
    return f"""<section class="faq">
  <div class="narrow">
    <h2>{e(heading)}</h2>
{items}
  </div>
</section>"""


def faq_schema(faqs):
    import re
    return {
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}}
            for q, a in faqs
        ],
    }


def breadcrumb_schema(crumbs):
    return {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": name, "item": SITE + url}
            for i, (name, url) in enumerate(crumbs)
        ],
    }


def breadcrumbs_html(crumbs):
    parts = []
    for i, (name, url) in enumerate(crumbs):
        if i == len(crumbs) - 1:
            parts.append(f'<span aria-current="page">{e(name)}</span>')
        else:
            parts.append(f'<a href="{url}">{e(name)}</a>')
    return '<nav class="breadcrumbs" aria-label="Breadcrumb">' + '<span aria-hidden="true">›</span>'.join(parts) + "</nav>"


def sidebar(current_slug):
    def item(slug, label):
        cur = ' aria-current="page"' if slug == current_slug else ""
        return f'        <li><a href="/{slug}/"{cur}>{e(label)}</a></li>'

    svc = "\n".join(item(s["slug"], s["short"]) for s in SERVICES)
    areas = "\n".join(item(a["slug"], a["name"]) for a in AREAS)
    return f"""<aside class="sidebar">
    <div class="side-card side-call">
      <h3>Talk to Will</h3>
      <p>Free, no-pressure estimates. The owner answers and calls back personally.</p>
      <a class="btn btn-gold" href="tel:{PHONE_TEL}">Call {PHONE_DISPLAY}</a>
    </div>
    <div class="side-card">
      <h3>Our Services</h3>
      <ul>
{svc}
      </ul>
    </div>
    <div class="side-card">
      <h3>Where We Work</h3>
      <ul>
        <li><a href="/">Chagrin Falls</a></li>
{areas}
      </ul>
    </div>
  </aside>"""


def page(*, slug, title, description, h1_html, tag, lede, crumbs, photo, photo_alt,
         body_html, faqs, faq_heading, related_heading, related_links, quote_label,
         quote_heading_html, quote_intro, schema_main, wide=False):
    canonical = f"{SITE}/{slug}/"
    graph = [schema_main, breadcrumb_schema(crumbs)]
    if faqs:
        graph.append(faq_schema(faqs))
    schema = {"@context": "https://schema.org", "@graph": graph}

    photo_html = ""
    if photo:
        photo_html = f"""      <div class="hero-photo"><img src="/assets/img/{photo}" alt="{e(photo_alt)}" width="1200" height="900" fetchpriority="high"></div>"""

    related = "\n".join(
        f'      <li><a href="{url}">{e(name)}<small>{e(sub)}</small></a></li>' for name, url, sub in related_links
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{e(title)}</title>
<meta name="description" content="{e(description)}" />
<meta name="theme-color" content="#101220" />
<link rel="canonical" href="{canonical}" />
<link rel="icon" href="/favicon.ico" sizes="any" />
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png" />
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png" />
<link rel="manifest" href="/site.webmanifest" />
<meta property="og:type" content="website" />
<meta property="og:title" content="{e(title)}" />
<meta property="og:description" content="{e(description)}" />
<meta property="og:url" content="{canonical}" />
<meta property="og:image" content="{SITE}/assets/img/{photo or 'second-story-addition-after.jpg'}" />
<meta property="og:site_name" content="Chagrin Valley Cornerstone" />
<meta property="og:locale" content="en_US" />
<meta name="twitter:card" content="summary_large_image" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@400;500;600;700&family=Barlow:ital,wght@0,400;0,500;0,600;0,700;1,400&display=swap" rel="stylesheet" />
<link rel="stylesheet" href="/assets/site.css" />
{ld(schema)}
<!-- Google Analytics (GA4) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-S3YTGW64PJ"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'G-S3YTGW64PJ');
  document.addEventListener('click', function (e) {{
    var a = e.target.closest && e.target.closest('a[href^="tel:"], a[href^="mailto:"]');
    if (!a) return;
    var isTel = a.getAttribute('href').indexOf('tel:') === 0;
    gtag('event', isTel ? 'phone_click' : 'email_click', {{ link_url: a.getAttribute('href'), page_path: location.pathname }});
  }});
</script>
</head>
<body>
{nav()}

<header class="page-hero">
  <div class="container hero-grid">
    <div>
      {breadcrumbs_html(crumbs)}
      <span class="tag">{e(tag)}</span>
      <h1>{h1_html}</h1>
      <p class="lede">{e(lede)}</p>
      <div class="hero-ctas">
        <a class="btn btn-gold" href="#quote">Get a Free Estimate</a>
        <a class="btn btn-ghost" href="tel:{PHONE_TEL}">Call {PHONE_DISPLAY}</a>
      </div>
    </div>
{photo_html}
  </div>
</header>

<div class="trust-strip">
  <ul class="container">
    <li>Licensed architect on staff</li>
    <li>Locally owned since 2013</li>
    <li>No rotating subcontractors</li>
    <li>Free, no-pressure estimates</li>
  </ul>
</div>

<main>
<section class="content">
  <div class="container {'layout-wide' if wide else 'layout'}">
    <article class="prose">
{body_html}
    </article>
  {'' if wide else sidebar(slug)}
  </div>
</section>

{faq_section(faqs, faq_heading) if faqs else ""}

<section class="related">
  <div class="container">
    <h2>{e(related_heading)}</h2>
    <ul class="link-grid">
{related}
    </ul>
  </div>
</section>

{quote_section(quote_label, quote_heading_html, quote_intro)}
</main>

{footer()}
<script src="/assets/site.js" defer></script>
</body>
</html>
"""


def write(slug, content):
    out_dir = os.path.join(ROOT, slug)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", slug + "/index.html")


def build_service(s):
    crumbs = [("Home", "/"), ("Services", "/services/"), (s["short"], f"/{s['slug']}/")]
    schema_main = {
        "@type": "Service",
        "@id": f"{SITE}/{s['slug']}/#service",
        "name": s["service_name"],
        "serviceType": s["service_name"],
        "description": s["description"],
        "url": f"{SITE}/{s['slug']}/",
        "provider": {"@id": BIZ_ID},
        "areaServed": [{"@type": "Place", "name": n + ", OH"} for n in ["Chagrin Falls"] + [a["name"] for a in AREAS]],
    }
    related = [(a["name"], f"/{a['slug']}/", f"{s['short']} in {a['name']}") for a in AREAS]
    write(s["slug"], page(
        slug=s["slug"], title=s["title"], description=s["description"], h1_html=s["h1_html"],
        tag=s["tag"], lede=s["lede"], crumbs=crumbs, photo=s.get("photo"), photo_alt=s.get("photo_alt", ""),
        body_html=s["body"], faqs=s["faqs"], faq_heading=f"{s['short']}: Common Questions",
        related_heading=f"{s['short']} Across the Chagrin Valley", related_links=related,
        quote_label=s["short"],
        quote_heading_html=f"Plan Your <span class=\"accent\">{e(s['short'])}</span>",
        quote_intro=s["quote_intro"], schema_main=schema_main,
    ))


def build_area(a):
    crumbs = [("Home", "/"), ("Service Areas", "/service-areas/"), (a["name"], f"/{a['slug']}/")]
    schema_main = {
        "@type": "WebPage",
        "@id": f"{SITE}/{a['slug']}/#webpage",
        "name": a["title"],
        "description": a["description"],
        "url": f"{SITE}/{a['slug']}/",
        "about": {"@id": BIZ_ID},
        "spatialCoverage": {"@type": "Place", "name": f"{a['name']}, OH"},
    }
    related = [(s["short"], f"/{s['slug']}/", f"Serving {a['name']} homeowners") for s in SERVICES]
    write(a["slug"], page(
        slug=a["slug"], title=a["title"], description=a["description"], h1_html=a["h1_html"],
        tag=a["tag"], lede=a["lede"], crumbs=crumbs, photo=a.get("photo"), photo_alt=a.get("photo_alt", ""),
        body_html=a["body"], faqs=a["faqs"], faq_heading=f"Working With Us in {a['name']}",
        related_heading=f"Services for {a['name']} Homeowners", related_links=related,
        quote_label=a["name"],
        quote_heading_html=f"Start Your <span class=\"accent\">{e(a['name'])}</span> Project",
        quote_intro=a["quote_intro"], schema_main=schema_main,
    ))


def build_hub():
    h = AREA_HUB
    crumbs = [("Home", "/"), ("Service Areas", "/service-areas/")]
    schema_main = {
        "@type": "WebPage",
        "@id": f"{SITE}/service-areas/#webpage",
        "name": h["title"],
        "description": h["description"],
        "url": f"{SITE}/service-areas/",
        "about": {"@id": BIZ_ID},
    }
    related = [("Chagrin Falls", "/", "Our home base")] + [
        (a["name"], f"/{a['slug']}/", a["county"]) for a in AREAS
    ]
    write("service-areas", page(
        slug="service-areas", title=h["title"], description=h["description"], h1_html=h["h1_html"],
        tag=h["tag"], lede=h["lede"], crumbs=crumbs, photo=h.get("photo"), photo_alt=h.get("photo_alt", ""),
        body_html=h["body"], faqs=h["faqs"], faq_heading="Service Area Questions",
        related_heading="Choose Your Community", related_links=related,
        quote_label="Service Areas",
        quote_heading_html="Not Sure If We <span class=\"accent\">Cover You?</span>",
        quote_intro=h["quote_intro"], schema_main=schema_main,
    ))


import datetime
LASTMOD = datetime.date.today().isoformat()


def build_sitemap():
    urls = ["/", "/about/", "/services/", "/our-work/", "/reviews/", "/service-areas/"] + [f"/{s['slug']}/" for s in SERVICES] + [f"/{a['slug']}/" for a in AREAS]
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        lines.append(f"  <url>\n    <loc>{SITE}{u}</loc>\n    <lastmod>{LASTMOD}</lastmod>\n  </url>")
    lines.append("</urlset>\n")
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print("wrote sitemap.xml with", len(urls), "URLs")


if __name__ == "__main__":
    for s in SERVICES:
        build_service(s)
    for a in AREAS:
        build_area(a)
    build_hub()
    import extra_pages
    extra_pages.build_all(sys.modules[__name__])
    build_sitemap()
