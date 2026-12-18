"""About, Services, Reviews and Our Work pages.

Called from build_pages.py. Every fact here must be confirmed: no invented
projects, prices, review text or claims. Photos are Will's real job photos only.
"""
import html

e = html.escape

GOOGLE_MAPS = "https://maps.google.com/?cid=884905663314224149"
GOOGLE_REVIEW = "https://g.page/r/CRVkkykD0UcMEBM/review"


def fig(src, alt, caption, w, h, cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<figure{c}><img src="/assets/img/{src}" alt="{e(alt)}" loading="lazy" decoding="async" '
            f'width="{w}" height="{h}"><figcaption>{e(caption)}</figcaption></figure>')


# ── ABOUT ────────────────────────────────────────────────────────────────
ABOUT = {
    "slug": "about",
    "title": "About Us | Chagrin Valley Cornerstone, Chagrin Falls",
    "description": "Meet Will Leonetti and Chagrin Valley Cornerstone, a locally owned Chagrin Falls general contractor since 2013 with a licensed architect on staff.",
    "tag": "About Us",
    "h1_html": 'Meet the Team Behind <span class="accent">Cornerstone</span>',
    "lede": "A locally owned general contractor in Chagrin Falls since 2013. One owner, one in-house crew and a licensed architect on staff.",
    "photo": "will-leonetti-owner.jpg",
    "photo_alt": "Will Leonetti, owner of Chagrin Valley Cornerstone, with the company truck in Chagrin Falls",
    "body": f"""
<h2>Who We Are</h2>
<p>Chagrin Valley Cornerstone is a general contractor based at 58 Philomethian St in Chagrin Falls, Ohio. Will Leonetti founded the company in 2013 with a simple idea: every home deserves careful work, clear communication and results that last.</p>
<p>Since then we have built additions, remodeled kitchens and bathrooms, finished basements and built new homes across the Chagrin Valley, from Chagrin Falls and Solon to Bainbridge, Pepper Pike, Moreland Hills, Orange, Aurora and Gates Mills.</p>

{fig("will-truck-trailer-office.jpg", "Will Leonetti with the Chagrin Valley Cornerstone truck and trailer outside the office on Philomethian St", "Will with the company truck and trailer outside our Chagrin Falls office.", 1400, 1054)}

<h2>Meet Will Leonetti, Owner</h2>
<p>Will meets you for the estimate and is your point of contact throughout the project. He answers calls and texts himself. When you call <a href="tel:+14408403322">(440) 840-3322</a>, you reach Will, not a call center.</p>
<p>Clients notice. In their Google reviews they describe Will as "great to work with" and "always easy to reach", and they call the communication "excellent from start to finish". <a href="/reviews/">Read our reviews</a>.</p>

<h2>How We Work</h2>
<ul>
  <li><strong>A licensed architect on staff.</strong> Your project is designed and built by one team. Drawings, permits and design questions are handled in-house, so nothing waits on an outside firm. <a href="/design-build/">How design-build works</a>.</li>
  <li><strong>Our own crew, start to finish.</strong> We don't rely on rotating subcontractors. The same team that starts your project finishes it.</li>
  <li><strong>Permits handled for you.</strong> We prepare the drawings and work with your local building department.</li>
  <li><strong>Honest, no-pressure estimates.</strong> Will comes out, looks at the space and tells you plainly what it will take.</li>
  <li><strong>Respect for your home.</strong> Building or remodeling is a big investment. We treat it with professionalism, discretion and care for the people who live there.</li>
</ul>

<h2>The Facts</h2>
<table class="facts">
  <tr><th>Founded</th><td>2013, in Chagrin Falls, Ohio</td></tr>
  <tr><th>Owner</th><td>Will Leonetti</td></tr>
  <tr><th>Office</th><td><a href="{GOOGLE_MAPS}" target="_blank" rel="noopener">58 Philomethian St, Chagrin Falls, OH 44022</a></td></tr>
  <tr><th>License</th><td>Licensed and insured, Ohio contractor #OH-28471</td></tr>
  <tr><th>Design</th><td>Licensed architect on staff</td></tr>
  <tr><th>Google rating</th><td>5.0 stars (<a href="/reviews/">see reviews</a>)</td></tr>
  <tr><th>Service area</th><td><a href="/service-areas/">Chagrin Falls and 7 nearby communities</a></td></tr>
</table>

{fig("office-truck-trailer.jpg", "Chagrin Valley Cornerstone office building on Philomethian St in Chagrin Falls with the company truck and trailer", "Our office at 58 Philomethian St, Chagrin Falls.", 1400, 1054)}

<h2>What We Build</h2>
<p>We handle <a href="/home-additions/">home additions</a>, <a href="/design-build/">design-build projects</a>, <a href="/kitchen-remodeling/">kitchens</a>, <a href="/bathroom-remodeling/">bathrooms</a>, <a href="/basement-finishing/">basements</a>, <a href="/new-home-construction/">custom new homes</a>, <a href="/decks-outdoor-living/">decks</a> and <a href="/roofing-siding-windows/">roofing, siding and windows</a>, plus repairs like water damage, drywall and flooring. See <a href="/services/">all services</a> or browse <a href="/our-work/">our work</a>.</p>
""",
    "faqs": [
        ("Who owns Chagrin Valley Cornerstone?",
         "Will Leonetti founded Chagrin Valley Cornerstone in 2013. He meets every client for the estimate and is the point of contact throughout the project."),
        ("Where is Chagrin Valley Cornerstone located?",
         "Our office is at 58 Philomethian St, Chagrin Falls, OH 44022. We work throughout the Chagrin Valley, including Solon, Pepper Pike, Moreland Hills, Bainbridge, Orange, Aurora and Gates Mills."),
        ("How long has Chagrin Valley Cornerstone been in business?",
         "Since 2013, more than 12 years serving Chagrin Valley homeowners."),
        ("Are you licensed and insured?",
         "Yes. Chagrin Valley Cornerstone is licensed and insured, Ohio contractor #OH-28471."),
    ],
    "quote_intro": "Tell us about your home and what you'd like to change. Will reviews every request himself.",
}


# ── SERVICES HUB ─────────────────────────────────────────────────────────
OTHER_WORK = [
    ("Tile work", "Showers, floors, backsplashes and tub surrounds."),
    ("Drywall and framing", "New walls, openings and repairs, framed and finished by our crew."),
    ("Flooring", "Installation and replacement as part of a remodel or on its own."),
    ("Water damage repair", "Tear-out, rebuild and finishing after leaks and pipe failures."),
    ("Interior carpentry", "Stair openings, custom staircases and railings, trim and built-ins."),
]

SERVICES_HUB = {
    "slug": "services",
    "title": "Services | Chagrin Valley Cornerstone, Chagrin Falls OH",
    "description": "Home additions, design-build, kitchen and bathroom remodeling, basements, custom homes, decks, roofing, siding and windows in Chagrin Falls, OH.",
    "tag": "Our Services",
    "h1_html": 'Everything Your Home Needs, <span class="accent">One Team</span>',
    "lede": "From a bathroom remodel to a full second-story addition, our in-house crew and licensed architect handle the whole project.",
    "photo": "crew-framing-second-story.jpg",
    "photo_alt": "Chagrin Valley Cornerstone crew framing a second-story addition",
    "faqs": [
        ("What services does Chagrin Valley Cornerstone offer?",
         "Home additions, design-build, kitchen remodeling, bathroom remodeling, basement finishing, custom new homes, decks and outdoor living, and roofing, siding and window replacement. We also do tile work, drywall and framing, flooring, interior carpentry and water damage repair."),
        ("Do you take on small projects?",
         "Yes. Alongside additions and new homes, we handle bathroom remodels and repairs such as water damage, drywall and flooring. Call Will at (440) 840-3322 to talk through your project."),
        ("Do you need an architect for my project?",
         "Bigger changes like additions, new homes and layout changes usually need drawings for the permit. Our licensed architect is on staff, so you don't have to hire one separately."),
    ],
    "quote_intro": "Not sure which service fits your project? Describe it and Will will call you back.",
}


# ── REVIEWS ──────────────────────────────────────────────────────────────
# Verbatim Google reviews only. Truncated or owner/family reviews are left out.
REVIEWS = [
    ("Samantha M.", "Absolutely fantastic! Will was great to work with and was always easy to reach. His bathroom team did an amazing job with three full bathrooms in my home. I will be using them again myself and highly recommend them to others!", "Bathroom remodeling"),
    ("Chris A.", "Great experience overall. The pricing was fair, the crew was friendly and professional, and communication was excellent from start to finish. The bathrooms turned out exactly how we wanted—would definitely recommend!", "Bathroom remodeling"),
    ("K. Smith", "Will and his team were fantastic to work with on our recent home repairs. Unfortunately, we experienced significant water damage from a leaking pipe, and what started as a stressful situation turned into a great experience.", "Water damage repair"),
    ("Lou M.", "Will and his crew were excellent and easy to work with throughout our project. My wife and I highly recommend them!", "Home project"),
]

REVIEWS_PAGE = {
    "slug": "reviews",
    "title": "Reviews | Chagrin Valley Cornerstone, 5.0 on Google",
    "description": "Read real Google reviews of Chagrin Valley Cornerstone, a 5.0-star general contractor in Chagrin Falls, OH. Bathrooms, repairs, additions and more.",
    "tag": "Client Reviews",
    "h1_html": 'What Our Clients <span class="accent">Say</span>',
    "lede": "5.0 stars on Google. Real reviews from homeowners we've worked with, in their own words.",
    "photo": "bath-after.jpg",
    "photo_alt": "Finished bathroom remodel with marble-slab shower and floating oak vanity",
    "faqs": [
        ("Where can I read all of your reviews?",
         "All of our reviews are on our Google Business Profile. This page shows several of them word for word."),
        ("I worked with you. How do I leave a review?",
         "Thank you! You can leave a Google review using our review link. It takes about a minute and helps other homeowners find us."),
    ],
    "quote_intro": "Ready to become our next five-star project? Tell us what you have in mind.",
}


# ── OUR WORK ─────────────────────────────────────────────────────────────
WORK_GROUPS = [
    ("Second-Story Addition",
     "We turned a single-story home into a two-story home: tore off the old roof, framed a new second floor, set new roof trusses, wrapped the house and finished it with new siding. Designed and built by our own team.",
     "/home-additions/", "More about home additions",
     [("second-story-addition-before.jpg", "Single-story home before the addition, with the Chagrin Valley Cornerstone yard sign", "Before: the original single-story home.", 1200, 904),
      ("roof-tear-off-second-story.jpg", "Old roof removed to make way for a second story", "The old roof comes off.", 1200, 904),
      ("roof-trusses-delivered.jpg", "Roof trusses delivered to the job site for the second-story addition", "Roof trusses delivered.", 1600, 1205),
      ("crew-framing-second-story.jpg", "Crew framing the walls of the new second story", "Our crew framing the second floor.", 1600, 1205),
      ("second-floor-framing.jpg", "Second-floor walls and roof framing in progress", "Second-floor framing.", 1200, 904),
      ("house-wrap-second-story.jpg", "House wrap installed on the new second story", "House wrap on the new second story.", 1200, 904),
      ("second-story-addition-after.jpg", "Finished two-story home with new blue siding after the addition", "After: the finished two-story home.", 1200, 904)]),
    ("Stairs and Interior Carpentry",
     "New stair openings framed by our crew and finished with custom staircases and railings.",
     "/design-build/", "How design-build works",
     [("stair-opening-framing.jpg", "Framing a new stair opening between floors", "Framing the new stair opening.", 1200, 1594),
      ("custom-staircase-railing.jpg", "Finished staircase with painted newel posts and black iron balusters", "The finished custom staircase and railing.", 1200, 904)]),
    ("Bathroom Remodels",
     "Full bathroom remodels by our in-house team, from waterproofing and tile to glass and vanities.",
     "/bathroom-remodeling/", "More about bathroom remodeling",
     [("bath-before.jpg", "Shower walls framed and waterproofed with membrane before tile", "Before tile: shower walls waterproofed.", 1200, 1594),
      ("shower-tile-install.jpg", "Tile being installed in a shower", "Shower tile going in.", 1200, 904),
      ("bath-after.jpg", "Finished bathroom with marble-slab shower, frameless glass and floating oak vanity", "Finished: marble-slab shower and floating vanity.", 1200, 1594),
      ("bathroom-remodel.jpg", "Bathroom remodel with herringbone marble tile shower and custom vanity", "Herringbone marble shower and custom vanity.", 1200, 1594)]),
]

WORK_PAGE = {
    "slug": "our-work",
    "title": "Our Work | Chagrin Valley Cornerstone Project Photos",
    "description": "Real project photos from Chagrin Valley Cornerstone: a second-story addition from start to finish, custom stairs and bathroom remodels in the Chagrin Valley.",
    "tag": "Our Work",
    "h1_html": 'Real Projects, <span class="accent">Real Photos</span>',
    "lede": "Every photo on this page is from our own job sites, taken by our team. No stock photos.",
    "photo": "second-story-addition-after.jpg",
    "photo_alt": "Finished two-story home after a second-story addition by Chagrin Valley Cornerstone",
    "faqs": [
        ("Are these photos of your own projects?",
         "Yes. Every photo on this page was taken on our own job sites by our team."),
        ("Can I see more of your work?",
         "More photos are on our Google Business Profile. Will is also happy to talk through similar projects when he comes out for your estimate."),
    ],
    "quote_intro": "Like what you see? Tell us about your project and Will will call you back.",
}


def build_all(bp):
    """bp = the build_pages module (page, write, SITE, BIZ_ID, SERVICES, AREAS)."""
    SITE, BIZ_ID, SERVICES = bp.SITE, bp.BIZ_ID, bp.SERVICES

    def go(p, body, schema_main, related_heading, related, wide=False):
        slug = p["slug"]
        crumbs = [("Home", "/"), (p["tag"] if slug != "services" else "Services", f"/{slug}/")]
        bp.write(slug, bp.page(
            slug=slug, title=p["title"], description=p["description"], h1_html=p["h1_html"],
            tag=p["tag"], lede=p["lede"], crumbs=crumbs, photo=p["photo"], photo_alt=p["photo_alt"],
            body_html=body, faqs=p["faqs"], faq_heading="Common Questions",
            related_heading=related_heading, related_links=related,
            quote_label=p["tag"], quote_heading_html='Get a <span class="accent">Free Estimate</span>',
            quote_intro=p["quote_intro"], schema_main=schema_main, wide=wide,
        ))

    svc_links = [(s["short"], f"/{s['slug']}/", "Learn more") for s in SERVICES]

    # About
    person = {"@type": "Person", "@id": f"{SITE}/about/#will", "name": "William Leonetti",
              "alternateName": "Will Leonetti", "jobTitle": "Owner", "worksFor": {"@id": BIZ_ID},
              "image": f"{SITE}/assets/img/will-leonetti-owner.jpg"}
    go(ABOUT, ABOUT["body"],
       {"@type": "AboutPage", "@id": f"{SITE}/about/#webpage", "name": ABOUT["title"],
        "url": f"{SITE}/about/", "description": ABOUT["description"], "about": {"@id": BIZ_ID},
        "mainEntity": person},
       "What We Build", svc_links)

    # Services hub
    cards = "\n".join(
        f'''  <a class="svc-card" href="/{s['slug']}/">
    <h3>{e(s['short'])}</h3>
    <p>{e(s['description'])}</p>
    <span>Learn more &rarr;</span>
  </a>''' for s in SERVICES)
    other = "\n".join(f"  <li><strong>{e(n)}.</strong> {e(d)}</li>" for n, d in OTHER_WORK)
    body = f"""
<h2>Our Core Services</h2>
<p>Chagrin Valley Cornerstone is a full-service general contractor. Because our licensed architect and our crew work as one team, we can take a project from the first sketch through permits and construction to the final walkthrough.</p>
<div class="svc-grid">
{cards}
</div>

<h2>Other Work We Do</h2>
<ul>
{other}
</ul>

<h2>Every Project Includes</h2>
<ul>
  <li>A free, no-pressure estimate from Will, the owner</li>
  <li>Design and drawings by our in-house licensed architect when the project needs them</li>
  <li>Permits handled with your local building department</li>
  <li>Our own crew from start to finish, not rotating subcontractors</li>
  <li>Clear communication, with Will reachable by phone or text throughout</li>
</ul>
<p>See the results on <a href="/our-work/">our work</a> page, or read what clients say on our <a href="/reviews/">reviews</a> page.</p>
"""
    catalog = {"@type": "OfferCatalog", "name": "Chagrin Valley Cornerstone services",
               "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["service_name"],
                                    "url": f"{SITE}/{s['slug']}/", "provider": {"@id": BIZ_ID}}} for s in SERVICES]
               + [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": n, "provider": {"@id": BIZ_ID}}} for n, _ in OTHER_WORK]}
    go(SERVICES_HUB, body,
       {"@type": "CollectionPage", "@id": f"{SITE}/services/#webpage", "name": SERVICES_HUB["title"],
        "url": f"{SITE}/services/", "description": SERVICES_HUB["description"], "about": {"@id": BIZ_ID},
        "mainEntity": catalog},
       "Where We Work",
       [("Chagrin Falls", "/", "Our home base")] + [(a["name"], f"/{a['slug']}/", "Service area") for a in bp.AREAS],
       wide=True)

    # Reviews
    rv = "\n".join(f'''  <blockquote class="review-card">
    <div class="stars" aria-label="5 out of 5 stars">★★★★★</div>
    <p>{e(t)}</p>
    <footer><strong>{e(n)}</strong><span>Google review · {e(topic)}</span></footer>
  </blockquote>''' for n, t, topic in REVIEWS)
    body = f"""
<div class="rating-box">
  <div class="rating-num">5.0</div>
  <div><div class="stars" aria-label="5 out of 5 stars">★★★★★</div><p>Average rating on Google</p></div>
  <div class="rating-links"><a class="btn btn-gold" href="{GOOGLE_MAPS}" target="_blank" rel="noopener">Read all reviews on Google</a></div>
</div>

<h2>In Their Own Words</h2>
<p>These are real Google reviews from our clients, shown word for word.</p>
<div class="review-grid">
{rv}
</div>

<h2>What Clients Mention Most</h2>
<ul>
  <li><strong>Communication.</strong> "Always easy to reach" and "excellent from start to finish."</li>
  <li><strong>Fair pricing.</strong> Clients describe the pricing as fair.</li>
  <li><strong>The crew.</strong> "Friendly and professional."</li>
  <li><strong>Turning stress around.</strong> Even an emergency water-damage repair "turned into a great experience."</li>
</ul>

<h2>Worked With Us?</h2>
<p>We'd be grateful for your review. It takes about a minute and helps other Chagrin Valley homeowners find a contractor they can trust.</p>
<p><a class="btn btn-gold" href="{GOOGLE_REVIEW}" target="_blank" rel="noopener">Leave a Google Review</a></p>
"""
    go(REVIEWS_PAGE, body,
       {"@type": "WebPage", "@id": f"{SITE}/reviews/#webpage", "name": REVIEWS_PAGE["title"],
        "url": f"{SITE}/reviews/", "description": REVIEWS_PAGE["description"], "about": {"@id": BIZ_ID}},
       "Services Our Clients Reviewed",
       [("Bathroom Remodeling", "/bathroom-remodeling/", "Learn more"),
        ("Home Additions", "/home-additions/", "Learn more"),
        ("Our Work", "/our-work/", "Project photos"),
        ("About Us", "/about/", "Meet Will")],
       wide=True)

    # Our Work
    parts, images = [], []
    for title, text, link, link_label, photos in WORK_GROUPS:
        figs = "\n".join(fig(src, alt, cap, w, h) for src, alt, cap, w, h in photos)
        parts.append(f"""<h2>{e(title)}</h2>
<p>{e(text)} <a href="{link}">{e(link_label)} &rarr;</a></p>
<div class="gallery">
{figs}
</div>""")
        images += [{"@type": "ImageObject", "contentUrl": f"{SITE}/assets/img/{src}", "caption": cap,
                    "creator": {"@id": BIZ_ID}} for src, alt, cap, w, h in photos]
    body = "\n\n".join(parts) + """

<h2>Have a Project Like These?</h2>
<p>Every project starts with a free, no-pressure estimate from Will. <a href="#quote">Request yours below</a> or call <a href="tel:+14408403322">(440) 840-3322</a>.</p>
"""
    go(WORK_PAGE, body,
       {"@type": "ImageGallery", "@id": f"{SITE}/our-work/#webpage", "name": WORK_PAGE["title"],
        "url": f"{SITE}/our-work/", "description": WORK_PAGE["description"], "about": {"@id": BIZ_ID},
        "image": images},
       "Explore Our Services", svc_links, wide=True)


EXTRA_SLUGS = ["about", "services", "reviews", "our-work"]
