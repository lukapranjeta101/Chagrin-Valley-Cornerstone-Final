"""Page content for service and area pages.

Only state facts that are true for Chagrin Valley Cornerstone. Do not add prices,
project counts, awards or reviews here unless Will has confirmed them.
Body text is HTML. Run build_pages.py after editing.
"""

SERVICES = [
    {
        "slug": "home-additions",
        "short": "Home Additions",
        "service_name": "Home Additions",
        "title": "Home Additions in Chagrin Falls, OH | Chagrin Valley Cornerstone",
        "description": "Home addition contractor in Chagrin Falls, OH with a licensed architect on staff. Second stories, family rooms, primary suites and garages designed and built by one team.",
        "tag": "Home Additions · Chagrin Valley",
        "h1_html": 'Home Additions in <span class="accent">Chagrin Falls, OH</span>',
        "lede": "More room without moving. We design and build additions that look like they were always part of your house, with a licensed architect on our own team from the first sketch to the final trim.",
        "photo": "second-story-addition-after.jpg",
        "photo_alt": "Two-story home after a second-story addition by Chagrin Valley Cornerstone",
        "quote_intro": "Tell us what you need the extra space for. We'll walk the property with you and talk through what's possible before any numbers go on paper.",
        "body": """
<h2>Additions Designed and Built by One Team</h2>
<p>An addition is the most involved project most homeowners ever take on. It has to work structurally, pass zoning and permitting, tie into the existing roof, foundation and mechanicals, and still look like it belongs on the house. Most contractors hand the design to an outside architect and then try to build from drawings they had no say in.</p>
<p>We do it differently. Chagrin Valley Cornerstone has a <strong>licensed architect on staff</strong>, so the person who designs your addition works alongside the crew that builds it. Design questions get answered on site, not weeks later by email, and the plan is shaped by what it will actually take to build.</p>

<figure>
  <img src="/assets/img/second-story-addition-before.jpg" alt="Single-story home before its second-story addition, with the Chagrin Valley Cornerstone yard sign out front" loading="lazy" width="1200" height="904">
  <figcaption>Before: the same house as a single-story home. The finished two-story addition is shown at the top of this page.</figcaption>
</figure>

<h2>Types of Additions We Build</h2>
<ul>
  <li><strong>Second-story additions</strong>: add bedrooms and baths without giving up yard space.</li>
  <li><strong>Family room and great room additions</strong>: open, light-filled living space off the kitchen or back of the house.</li>
  <li><strong>Primary suite additions</strong>: bedroom, walk-in closet and bathroom on the main floor or above.</li>
  <li><strong>Kitchen bump-outs</strong>: a few extra feet that change how the whole kitchen works.</li>
  <li><strong>Garage additions</strong>: attached garages, with or without living space above.</li>
  <li><strong>Sunrooms and four-season rooms</strong>.</li>
</ul>

<div class="callout">
  <h3>Why the in-house architect matters for additions</h3>
  <p>The hardest part of an addition is making the new rooflines, window placement and materials match the original house. Having the designer and builder on the same team means those details are solved before construction starts, not improvised in the field.</p>
</div>

<h2>How an Addition Project Works With Us</h2>
<ol class="steps">
  <li><strong>On-site consultation.</strong> We walk the house and lot with you, talk through how you want to use the space, and flag anything that affects what's possible, like setbacks, septic or slope.</li>
  <li><strong>Design with our architect.</strong> Our architect develops the plan with you, matched to your home's existing style.</li>
  <li><strong>Itemized estimate.</strong> You get a clear, line-by-line quote based on the actual design, not a guess.</li>
  <li><strong>Permits and approvals.</strong> We prepare drawings and handle permits with your local building department.</li>
  <li><strong>Construction.</strong> Our own crew builds it, keeps the site clean, and keeps you updated at every stage.</li>
  <li><strong>Final walkthrough.</strong> We're not done until you're happy with every detail.</li>
</ol>

<h2>Additions Across the Chagrin Valley</h2>
<p>We build additions in Chagrin Falls and the surrounding communities, including <a href="/solon/">Solon</a>, <a href="/pepper-pike/">Pepper Pike</a>, <a href="/moreland-hills/">Moreland Hills</a>, <a href="/bainbridge/">Bainbridge</a>, <a href="/orange/">Orange</a>, <a href="/aurora/">Aurora</a> and <a href="/gates-mills/">Gates Mills</a>. Every community has its own zoning rules and building department, and we work through those for you.</p>
<p>Planning a bigger change? See our <a href="/design-build/">design-build process</a> or, if you're starting from a lot, our <a href="/new-home-construction/">new home construction</a> page.</p>
""",
        "faqs": [
            ("Do I need an architect for a home addition?",
             "Most additions need stamped or professionally prepared drawings for the permit. With us, you don't have to hire one separately: our licensed architect is on staff and designs your addition as part of the project."),
            ("Do you handle permits for additions?",
             "Yes. We prepare the drawings and submit permits to your local building department, then coordinate the required inspections during construction."),
            ("How long does a home addition take?",
             "It depends on size and complexity. Design and permitting usually come first and can take several weeks or more, and construction of a typical room addition often runs a few months. We give you a realistic schedule with your estimate."),
            ("Can you match the addition to my existing house?",
             "Yes. Matching rooflines, siding, trim and windows is a core part of the design work, and it's one of the main reasons we keep the architect and builder on the same team."),
            ("Is it better to add on or move?",
             "If you like your location, lot and schools, an addition is often the better path. We're happy to walk the property and give you an honest opinion about what an addition could do for your home."),
        ],
    },
    {
        "slug": "design-build",
        "short": "Design-Build",
        "service_name": "Design-Build Construction",
        "title": "Design-Build Contractor With an Architect on Staff | Chagrin Falls, OH",
        "description": "Design-build general contractor in Chagrin Falls, OH. Our licensed architect and our construction crew work as one team on remodels, additions and new homes.",
        "tag": "Design-Build · Architect on Staff",
        "h1_html": 'Design-Build With a <span class="accent">Licensed Architect</span> on Staff',
        "lede": "One team designs it and builds it. Our architect is a full member of the Chagrin Valley Cornerstone team, not an outside firm you'll never meet.",
        "photo": "crew-framing-second-story.jpg",
        "photo_alt": "Chagrin Valley Cornerstone crew framing the walls of a second-story addition",
        "quote_intro": "Bring an idea, a sketch or just a problem you want solved. We'll start with a conversation and a visit.",
        "body": """
<h2>What Design-Build Means</h2>
<p>In the traditional approach, you hire an architect to draw plans, then bid those plans out to contractors. The designer and builder never really work together, and when something on paper doesn't work in the field, you're stuck in the middle.</p>
<p>With design-build, one company is responsible for both. At Chagrin Valley Cornerstone that's especially true: we're one of the few residential contractors in the Chagrin Valley with a <strong>licensed architect on staff</strong>. Your architect visits the job site, knows the crew, and designs with real construction costs in mind.</p>

<h2>Why Homeowners Choose Design-Build</h2>
<ul>
  <li><strong>One point of contact.</strong> No refereeing between an architect and a builder.</li>
  <li><strong>Budget built into the design.</strong> We price the project as it's designed, so there's no surprise when the bids come back.</li>
  <li><strong>Faster start.</strong> No separate bidding phase between design and construction.</li>
  <li><strong>Fewer change orders.</strong> Problems get solved on paper, before they become expensive on site.</li>
  <li><strong>Accountability.</strong> If something isn't right, there's one team responsible for fixing it.</li>
</ul>

<h2>Projects We Handle Design-Build</h2>
<p>Design-build works best for projects where layout, structure and style all matter:</p>
<ul>
  <li><a href="/home-additions/">Home additions</a> and second stories</li>
  <li><a href="/kitchen-remodeling/">Kitchen remodels</a> that move walls or plumbing</li>
  <li>Whole-home renovations</li>
  <li><a href="/basement-finishing/">Basement finishing</a> with bedrooms, baths or bars</li>
  <li><a href="/new-home-construction/">New custom homes</a></li>
  <li><a href="/decks-outdoor-living/">Outdoor living spaces</a> with covered porches or pergolas</li>
</ul>

<div class="callout">
  <h3>No rotating subcontractors</h3>
  <p>Our own team is on every project. The people who start your job are the people who finish it, which keeps quality and communication consistent from design through the final walkthrough.</p>
</div>

<h2>Our Design-Build Process</h2>
<ol class="steps">
  <li><strong>Free consultation</strong> at your home to understand how you live and what you want to change.</li>
  <li><strong>Concept design</strong> with our architect, plus a budget range so you know where you stand early.</li>
  <li><strong>Final design and itemized estimate.</strong> Clear scope, clear price.</li>
  <li><strong>Permits.</strong> We prepare drawings and handle the building department.</li>
  <li><strong>Construction</strong> by our own crew, with regular updates.</li>
  <li><strong>Walkthrough and follow-up.</strong> We stand behind our work after we leave.</li>
</ol>
""",
        "faqs": [
            ("Is design-build more expensive?",
             "Not necessarily. Because the design is priced as it develops, you avoid paying for plans you can't afford to build, and fewer surprises during construction usually means fewer change orders."),
            ("Do I have to use your architect?",
             "No. If you already have plans from an outside architect, we can build from them. But many clients find it easier to work with our in-house architect from the start."),
            ("What areas do you offer design-build in?",
             "Chagrin Falls and the surrounding Chagrin Valley, including Solon, Pepper Pike, Moreland Hills, Bainbridge, Orange, Aurora and Gates Mills."),
            ("How early should I contact you?",
             "As early as possible. The best time to bring us in is before any plans are drawn, so the design can reflect both your goals and real construction costs."),
        ],
    },
    {
        "slug": "kitchen-remodeling",
        "short": "Kitchen Remodeling",
        "service_name": "Kitchen Remodeling",
        "title": "Kitchen Remodeling in Chagrin Falls, OH | Chagrin Valley Cornerstone",
        "description": "Kitchen remodeling in Chagrin Falls, Solon and the Chagrin Valley. Layout changes, cabinets, counters, tile and lighting, with an architect on staff for bigger changes.",
        "tag": "Kitchen Remodeling · Chagrin Valley",
        "h1_html": 'Kitchen Remodeling in <span class="accent">Chagrin Falls, OH</span>',
        "lede": "A kitchen built for the way your family actually cooks and gathers. From cabinet and counter updates to full gut-and-rebuild remodels that open up the floor plan.",
        "photo": None,
        "quote_intro": "Tell us what isn't working in your kitchen today. We'll come out, measure, and talk through options at every budget level.",
        "body": """
<h2>Kitchen Remodels From Refresh to Full Rebuild</h2>
<p>Some kitchens need new cabinets, counters and lighting. Others need walls moved, plumbing relocated and a whole new layout. We handle both, and because we have a <strong>licensed architect on staff</strong>, structural changes like removing a wall or adding an island with plumbing are designed properly from the start.</p>

<h2>What's Included</h2>
<ul>
  <li>Layout and design, including island and workflow planning</li>
  <li>Cabinet and countertop installation</li>
  <li>Tile backsplashes and flooring</li>
  <li>Wall removal and structural work for open floor plans</li>
  <li>Lighting upgrades, with licensed trades for electrical and plumbing as required</li>
  <li>Drywall, trim and painting to finish the space</li>
  <li>Kitchen <a href="/home-additions/">bump-out additions</a> when you need more square footage</li>
</ul>

<div class="callout">
  <h3>Problems found, problems handled</h3>
  <p>Opening up walls in an older home often reveals water damage, outdated wiring or framing issues. We look for these early and tell you about them right away, so you can make decisions with full information.</p>
</div>

<h2>How We Work</h2>
<ol class="steps">
  <li><strong>Consultation and measurements</strong> in your home.</li>
  <li><strong>Design</strong>: layout, finishes and, for bigger changes, drawings from our architect.</li>
  <li><strong>Itemized estimate</strong> so you know exactly what you're paying for.</li>
  <li><strong>Demolition and construction</strong> with a clean, protected job site.</li>
  <li><strong>Final walkthrough</strong> before we call it done.</li>
</ol>

<h2>Kitchen Remodeling Near You</h2>
<p>We remodel kitchens in Chagrin Falls and across the Eastside, including <a href="/solon/">Solon</a>, <a href="/pepper-pike/">Pepper Pike</a>, <a href="/moreland-hills/">Moreland Hills</a>, <a href="/orange/">Orange</a>, <a href="/bainbridge/">Bainbridge</a>, <a href="/aurora/">Aurora</a> and <a href="/gates-mills/">Gates Mills</a>. Also planning a bath? See <a href="/bathroom-remodeling/">bathroom remodeling</a>.</p>
""",
        "faqs": [
            ("How long does a kitchen remodel take?",
             "A cosmetic update can be a matter of weeks. A full remodel with layout changes takes longer, and cabinet lead times often set the schedule. We give you a realistic timeline with your estimate."),
            ("Can you remove a wall to open up my kitchen?",
             "Often, yes. Our in-house architect can determine whether a wall is load-bearing and design the beam or support needed to remove it safely."),
            ("Can I use my kitchen during the remodel?",
             "For a full remodel, usually not. We can help you plan a temporary kitchen setup elsewhere in the house and keep the work area sealed off from the rest of your home."),
            ("Do you offer free kitchen estimates?",
             "Yes. Estimates are free and no-pressure. Call (440) 840-3322 or use the form on this page."),
        ],
    },
    {
        "slug": "bathroom-remodeling",
        "short": "Bathroom Remodeling",
        "service_name": "Bathroom Remodeling",
        "title": "Bathroom Remodeling in Chagrin Falls, OH | Chagrin Valley Cornerstone",
        "description": "Bathroom remodeling in Chagrin Falls and the Chagrin Valley. Walk-in showers, tile, vanities and full primary bath renovations done by our own crew.",
        "tag": "Bathroom Remodeling · Chagrin Valley",
        "h1_html": 'Bathroom Remodeling in <span class="accent">Chagrin Falls, OH</span>',
        "lede": "Primary suites, hall baths and powder rooms, rebuilt properly from the studs out. Real waterproofing, careful tile work and finishes that last.",
        "photo": "bath-after.jpg",
        "photo_alt": "Finished bathroom remodel with marble-slab shower, frameless glass and floating oak vanity",
        "quote_intro": "Send us a few details about your bathroom and what you'd like to change. We'll come take a look and give you a clear, itemized estimate.",
        "body": """
<h2>Bathrooms Built Right Behind the Walls</h2>
<p>A beautiful bathroom that leaks in three years isn't a good bathroom. The parts you never see, like framing, waterproofing membranes and proper slope to the drain, decide how long a bathroom lasts. We take those steps seriously on every job.</p>

<figure>
  <img src="/assets/img/bath-before.jpg" alt="Shower walls framed and waterproofed with membrane before tile" loading="lazy" width="1200" height="1594">
  <figcaption>Mid-project: the shower framed and waterproofed before any tile goes on.</figcaption>
</figure>

<h2>Bathroom Projects We Do</h2>
<ul>
  <li>Primary bathroom renovations</li>
  <li>Tub-to-walk-in-shower conversions</li>
  <li>Custom tile showers, including niches, benches and mosaic floors</li>
  <li>Vanity, fixture and lighting upgrades</li>
  <li>Hall bath and powder room updates</li>
  <li>Accessible and aging-in-place bathrooms</li>
  <li>New bathrooms in <a href="/basement-finishing/">basements</a> and <a href="/home-additions/">additions</a></li>
</ul>

<figure>
  <img src="/assets/img/bathroom-remodel.jpg" alt="Bathroom remodel with herringbone marble tile shower and custom vanity" loading="lazy" width="1200" height="1594">
  <figcaption>A finished shower with herringbone marble tile.</figcaption>
</figure>

<h2>Our Process</h2>
<ol class="steps">
  <li><strong>Free in-home consultation</strong> to understand how you use the space.</li>
  <li><strong>Design and material selection</strong>, with help choosing tile, fixtures and finishes.</li>
  <li><strong>Itemized estimate</strong> with no hidden costs.</li>
  <li><strong>Demolition and rebuild</strong> by our own crew, with dust control and daily cleanup.</li>
  <li><strong>Final walkthrough</strong> to make sure every detail is right.</li>
</ol>

<h2>Serving the Chagrin Valley</h2>
<p>We remodel bathrooms in Chagrin Falls, <a href="/solon/">Solon</a>, <a href="/pepper-pike/">Pepper Pike</a>, <a href="/moreland-hills/">Moreland Hills</a>, <a href="/bainbridge/">Bainbridge</a>, <a href="/orange/">Orange</a>, <a href="/aurora/">Aurora</a> and <a href="/gates-mills/">Gates Mills</a>. Remodeling the kitchen too? See <a href="/kitchen-remodeling/">kitchen remodeling</a>.</p>
""",
        "faqs": [
            ("How long does a bathroom remodel take?",
             "A typical full bathroom remodel takes a few weeks of construction once materials are on hand. Larger primary baths with custom tile or layout changes take longer. We'll give you a schedule with your estimate."),
            ("Can you convert my tub into a walk-in shower?",
             "Yes. Tub-to-shower conversions are one of our most common bathroom projects, including curbless showers where the floor structure allows it."),
            ("Do you build accessible bathrooms?",
             "Yes. We can add grab-bar blocking, wider entries, curbless showers and comfort-height fixtures so a bathroom works for you for years to come."),
            ("What waterproofing do you use in showers?",
             "We install a waterproofing membrane system behind the tile on every shower we build, rather than relying on tile and grout to keep water out."),
        ],
    },
    {
        "slug": "basement-finishing",
        "short": "Basement Finishing",
        "service_name": "Basement Finishing",
        "title": "Basement Finishing in Chagrin Falls & Solon, OH | Chagrin Valley Cornerstone",
        "description": "Basement finishing and remodeling in Chagrin Falls, Solon and the Chagrin Valley. Family rooms, bedrooms, bathrooms and bars, framed, insulated and finished by our crew.",
        "tag": "Basement Finishing · Chagrin Valley",
        "h1_html": 'Basement Finishing in <span class="accent">Chagrin Falls &amp; Solon</span>',
        "lede": "Turn unused square footage into a family room, guest suite, home office or gym. Planned properly for moisture, egress and code, then finished to the same standard as the rest of your home.",
        "photo": None,
        "quote_intro": "Tell us how you'd like to use your basement. We'll check moisture, ceiling height and layout during a free visit.",
        "body": """
<h2>A Finished Basement That Stays Dry and Comfortable</h2>
<p>Basements in Northeast Ohio have to deal with moisture, cold foundation walls and low ductwork. A good basement finish starts by addressing those issues, not covering them up. We look at water history, grading and foundation condition before we frame a single wall, and we'll tell you honestly if something needs fixing first.</p>

<h2>What We Build</h2>
<ul>
  <li>Family rooms and media rooms</li>
  <li>Guest bedrooms with code-compliant egress windows</li>
  <li>Full and half bathrooms (see <a href="/bathroom-remodeling/">bathroom remodeling</a>)</li>
  <li>Wet bars and kitchenettes</li>
  <li>Home offices and gyms</li>
  <li>Storage and mechanical rooms built to stay accessible</li>
</ul>

<h2>Done the Right Way</h2>
<ul>
  <li><strong>Moisture first:</strong> assessment of water issues before finishing.</li>
  <li><strong>Insulated walls</strong> so the space is warm and comfortable.</li>
  <li><strong>Egress windows</strong> wherever a bedroom is planned.</li>
  <li><strong>Permits and inspections</strong> handled by us.</li>
  <li><strong>Smart layouts</strong> that work around ductwork, beams and utilities. For larger layouts our in-house architect can help plan the space.</li>
</ul>

<div class="callout">
  <h3>One crew, start to finish</h3>
  <p>Framing, drywall, trim, tile and flooring are done by our own team, so the finished basement feels like part of the house, not an afterthought.</p>
</div>

<h2>Basement Finishing Near You</h2>
<p>We finish basements in Chagrin Falls, <a href="/solon/">Solon</a>, <a href="/pepper-pike/">Pepper Pike</a>, <a href="/moreland-hills/">Moreland Hills</a>, <a href="/bainbridge/">Bainbridge</a>, <a href="/orange/">Orange</a>, <a href="/aurora/">Aurora</a> and <a href="/gates-mills/">Gates Mills</a>.</p>
""",
        "faqs": [
            ("Do I need a permit to finish my basement?",
             "In most communities, yes, especially when adding bedrooms, bathrooms or electrical work. We handle the permit and inspections for you."),
            ("Can you add a bedroom in my basement?",
             "Usually, as long as it has a proper egress window and meets ceiling height requirements. We'll check this during the estimate."),
            ("What if my basement has had water problems?",
             "We need to address the water source before finishing. We'll assess what we see and tell you honestly what needs to happen first."),
            ("How long does basement finishing take?",
             "It depends on size and features, such as a bathroom or bar. Most projects take several weeks of construction. You'll get a timeline with your estimate."),
        ],
    },
    {
        "slug": "new-home-construction",
        "short": "New Home Construction",
        "service_name": "New Home Construction",
        "title": "Custom Home Builder in Chagrin Falls, OH | Chagrin Valley Cornerstone",
        "description": "Custom new home construction in Chagrin Falls, Bainbridge, Moreland Hills and the Chagrin Valley. Designed by our in-house architect and built by our own crew.",
        "tag": "New Home Construction",
        "h1_html": 'Custom Home Builder in <span class="accent">Chagrin Falls, OH</span>',
        "lede": "Ground-up homes designed around how you actually live. Our architect and our builders work as one team, from site planning through the final walkthrough.",
        "photo": "second-floor-framing.jpg",
        "photo_alt": "Interior wall framing on a Chagrin Valley Cornerstone build",
        "quote_intro": "Have a lot, or looking for one? Tell us about the home you have in mind and we'll set up a time to talk.",
        "body": """
<h2>Custom Homes, Designed and Built In-House</h2>
<p>Building a new home is a long project with hundreds of decisions. With Chagrin Valley Cornerstone, you work with one team the whole way: our <strong>licensed architect</strong> designs the home with you, and our own crew builds it. No handoffs between firms, and no rotating subcontractors.</p>

<h2>What We Handle</h2>
<ul>
  <li>Site evaluation and home placement on the lot</li>
  <li>Custom design with our in-house architect</li>
  <li>Detailed, itemized budgeting</li>
  <li>Permits, zoning and inspections</li>
  <li>Foundation through framing, roofing, siding and windows</li>
  <li>Interior finishes: tile, trim, cabinetry and flooring</li>
  <li>Decks, porches and <a href="/decks-outdoor-living/">outdoor living</a> spaces</li>
</ul>

<div class="callout">
  <h3>Building on a Chagrin Valley lot</h3>
  <p>Many lots in the valley are wooded, sloped or on well and septic. These conditions affect where a house can sit and what it costs to build. Planning for them up front, with the architect and builder at the table together, prevents expensive surprises later.</p>
</div>

<h2>Our Process</h2>
<ol class="steps">
  <li><strong>Initial meeting</strong> to talk about your goals, lot and budget.</li>
  <li><strong>Site visit and feasibility</strong>, including access, slope and utilities.</li>
  <li><strong>Design</strong> with our architect, refined until it's right.</li>
  <li><strong>Itemized estimate and schedule.</strong></li>
  <li><strong>Permits and construction</strong> with regular updates and site walks.</li>
  <li><strong>Final walkthrough</strong>, and we stand behind the home after you move in.</li>
</ol>

<h2>Where We Build</h2>
<p>We build in Chagrin Falls and nearby communities including <a href="/bainbridge/">Bainbridge</a>, <a href="/moreland-hills/">Moreland Hills</a>, <a href="/gates-mills/">Gates Mills</a>, <a href="/pepper-pike/">Pepper Pike</a>, <a href="/orange/">Orange</a>, <a href="/solon/">Solon</a> and <a href="/aurora/">Aurora</a>. Not ready to build new? Consider a <a href="/home-additions/">home addition</a>.</p>
""",
        "faqs": [
            ("Do you design the house, or do I need my own architect?",
             "Our licensed architect can design your home as part of our design-build process. If you already have plans, we can build from those too."),
            ("Can you help me evaluate a lot before I buy it?",
             "Yes. A site visit before you buy can catch issues like slope, drainage, access or septic requirements that affect cost and design."),
            ("How long does it take to build a custom home?",
             "Design and permitting take several months, and construction typically takes many months after that depending on size and complexity. We'll give you a realistic schedule once the design is set."),
            ("Do you build in Bainbridge and Geauga County?",
             "Yes. We build in Bainbridge Township and the surrounding area and work with the county and township on permitting and zoning."),
        ],
    },
    {
        "slug": "decks-outdoor-living",
        "short": "Decks & Outdoor Living",
        "service_name": "Deck Building and Outdoor Living",
        "title": "Deck Builder in Chagrin Falls, OH | Decks, Patios & Pergolas",
        "description": "Custom decks, patios, pergolas and outdoor kitchens in Chagrin Falls, Solon and the Chagrin Valley. Built to handle Ohio winters.",
        "tag": "Decks & Outdoor Living",
        "h1_html": 'Deck Builder in <span class="accent">Chagrin Falls, OH</span>',
        "lede": "Custom decks, patios, pergolas and outdoor kitchens, built with proper footings and framing so they hold up to Ohio freeze-thaw winters.",
        "photo": None,
        "quote_intro": "Tell us about your yard and how you want to use it. We'll visit, measure and talk through materials and layout.",
        "body": """
<h2>Outdoor Spaces Built to Last</h2>
<p>A deck is a structure, not just boards on a frame. Footings below the frost line, correctly sized joists, proper flashing at the house and code-compliant railings decide whether a deck is safe and how long it lasts. We build every deck to that standard, whether it's a simple platform off the kitchen or a multi-level outdoor living area.</p>

<h2>What We Build</h2>
<ul>
  <li>New decks in composite or wood</li>
  <li>Deck replacements and rebuilds</li>
  <li>Multi-level decks for sloped yards</li>
  <li>Covered porches and screened porches</li>
  <li>Pergolas</li>
  <li>Patios and outdoor kitchens</li>
</ul>

<div class="callout">
  <h3>Rebuilding an old deck?</h3>
  <p>Older decks often have rotted ledger boards, undersized footings or railings that don't meet today's code. We inspect what's there and tell you honestly whether it can be repaired or should be replaced.</p>
</div>

<h2>Composite or Wood?</h2>
<p>Composite decking costs more up front but needs far less maintenance and won't splinter or need staining. Pressure-treated wood costs less initially but needs regular care. We'll walk through the trade-offs for your budget and how you use the space.</p>

<h2>Serving the Chagrin Valley</h2>
<p>We build decks and outdoor spaces in Chagrin Falls, <a href="/solon/">Solon</a>, <a href="/bainbridge/">Bainbridge</a>, <a href="/aurora/">Aurora</a>, <a href="/moreland-hills/">Moreland Hills</a>, <a href="/pepper-pike/">Pepper Pike</a>, <a href="/orange/">Orange</a> and <a href="/gates-mills/">Gates Mills</a>.</p>
""",
        "faqs": [
            ("Do I need a permit to build a deck?",
             "Most communities require a permit for new decks, especially attached or raised decks. We handle the permit and inspections."),
            ("When is the best time to build a deck?",
             "Spring and summer book up quickly. Getting your design and permit done in the winter means you can be first in line when the ground thaws."),
            ("Can you replace just the decking and keep the frame?",
             "Sometimes. If the framing and footings are sound and up to code, resurfacing can make sense. We'll inspect it and give you an honest recommendation."),
            ("Do you build covered porches?",
             "Yes. Covered and screened porches involve roof framing tied into the house, and our in-house architect helps design them to match your home."),
        ],
    },
    {
        "slug": "roofing-siding-windows",
        "short": "Roofing, Siding & Windows",
        "service_name": "Roofing, Siding and Window Replacement",
        "title": "Roofing, Siding & Window Replacement in Chagrin Falls, OH",
        "description": "Roof replacement, siding and window installation in Chagrin Falls and the Chagrin Valley, backed by our workmanship guarantee.",
        "tag": "Exterior · Roofing, Siding & Windows",
        "h1_html": 'Roofing, Siding &amp; Windows in <span class="accent">Chagrin Falls</span>',
        "lede": "Protect your home from the outside in. Roof replacements, siding and window installation done carefully by a local crew that stands behind its work.",
        "photo": None,
        "quote_intro": "Tell us what's going on with your roof, siding or windows. We'll inspect it and give you an honest recommendation.",
        "body": """
<h2>Your Home's First Line of Defense</h2>
<p>Northeast Ohio weather is hard on a house: heavy snow, ice dams, freeze-thaw cycles and summer storms. A well-installed roof, siding and windows keep water out and energy bills down. The details matter most at the edges, like flashing, underlayment and window sills, where shortcuts lead to leaks.</p>

<h2>Exterior Services</h2>
<h3>Roofing</h3>
<ul>
  <li>Full roof replacement</li>
  <li>Roof repairs and leak tracing</li>
  <li>Flashing and ventilation corrections</li>
</ul>
<h3>Siding</h3>
<ul>
  <li>Siding replacement and repair</li>
  <li>Trim, fascia and soffit</li>
  <li>Siding matched to <a href="/home-additions/">new additions</a></li>
</ul>
<h3>Windows</h3>
<ul>
  <li>Window replacement</li>
  <li>New window openings during remodels</li>
  <li>Properly flashed installations that keep water out of walls</li>
</ul>

<div class="callout">
  <h3>Honest inspections</h3>
  <p>Not every roof needs replacing. We'll tell you if a repair will do the job, and show you what we see.</p>
</div>

<h2>Serving the Chagrin Valley</h2>
<p>We handle exterior work in Chagrin Falls, <a href="/solon/">Solon</a>, <a href="/bainbridge/">Bainbridge</a>, <a href="/aurora/">Aurora</a>, <a href="/moreland-hills/">Moreland Hills</a>, <a href="/pepper-pike/">Pepper Pike</a>, <a href="/orange/">Orange</a> and <a href="/gates-mills/">Gates Mills</a>.</p>
""",
        "faqs": [
            ("How do I know if I need a new roof?",
             "Common signs include curling or missing shingles, granules in the gutters, leaks or stains on ceilings, and a roof nearing the end of its expected life. We'll inspect it and tell you honestly whether it needs repair or replacement."),
            ("Can you match siding on part of my house?",
             "Often, yes, especially when adding on. Exact matches depend on the product still being available, and we'll show you options if it isn't."),
            ("Do you replace windows in older homes?",
             "Yes. In older homes we pay close attention to framing and flashing around the opening so the new window seals properly."),
        ],
    },
]


AREAS = [
    {
        "slug": "solon",
        "name": "Solon",
        "county": "Cuyahoga County",
        "title": "General Contractor in Solon, OH | Remodeling & Additions",
        "description": "General contractor serving Solon, OH: kitchen and bath remodeling, basement finishing, additions and decks, with a licensed architect on staff.",
        "tag": "Solon, Ohio",
        "h1_html": 'General Contractor in <span class="accent">Solon, OH</span>',
        "lede": "Remodeling, additions, basements and decks for Solon homeowners, from a Chagrin Falls contractor with a licensed architect on staff.",
        "photo": "shower-tile-install.jpg",
        "photo_alt": "Marble-look tile going up in a walk-in shower with built-in niches",
        "quote_intro": "Tell us about your Solon home and what you'd like to change. We'll schedule a free visit.",
        "body": """
<h2>Remodeling and Building in Solon</h2>
<p>Solon is one of the largest communities we serve, with neighborhoods of colonials, split-levels and ranches built over several decades. Many of those homes now need updated kitchens and baths, a finished basement, or more space for a growing family. That's exactly the work we do.</p>
<p>Chagrin Valley Cornerstone is based just down the road in Chagrin Falls. We're a locally owned general contractor with a <strong>licensed architect on staff</strong> and our own crew on every job.</p>

<h2>Popular Projects in Solon</h2>
<ul>
  <li><a href="/kitchen-remodeling/">Kitchen remodeling</a>: opening up closed-off kitchens in older floor plans</li>
  <li><a href="/basement-finishing/">Basement finishing</a>: family rooms, guest suites and home offices</li>
  <li><a href="/bathroom-remodeling/">Bathroom remodeling</a>: primary baths and tub-to-shower conversions</li>
  <li><a href="/home-additions/">Home additions</a>: family rooms, primary suites and second stories</li>
  <li><a href="/decks-outdoor-living/">Decks and outdoor living</a></li>
  <li><a href="/roofing-siding-windows/">Roofing, siding and windows</a></li>
</ul>

<h2>Why Solon Homeowners Call Us</h2>
<ul>
  <li><strong>Architect and builder on one team.</strong> Ideal for layout changes, wall removals and additions.</li>
  <li><strong>No rotating subcontractors.</strong> The same crew from start to finish.</li>
  <li><strong>Local and accountable.</strong> We live and work in the Chagrin Valley.</li>
  <li><strong>Permits handled.</strong> We work with the City of Solon's building department on permits and inspections.</li>
</ul>
""",
        "faqs": [
            ("Do you work in Solon, Ohio?",
             "Yes. Solon is one of the main communities we serve from our base in Chagrin Falls."),
            ("Do you pull permits in Solon?",
             "Yes. We handle permits and inspections with the City of Solon for projects that require them."),
            ("What's the most common project you do in Solon?",
             "Kitchen and bathroom remodels and basement finishing are very common, along with additions for families who want more space without moving."),
        ],
    },
    {
        "slug": "pepper-pike",
        "name": "Pepper Pike",
        "county": "Cuyahoga County",
        "title": "General Contractor in Pepper Pike, OH | Additions & Remodeling",
        "description": "Home additions, remodeling and custom renovations in Pepper Pike, OH from a Chagrin Falls general contractor with a licensed architect on staff.",
        "tag": "Pepper Pike, Ohio",
        "h1_html": 'General Contractor in <span class="accent">Pepper Pike, OH</span>',
        "lede": "Additions, whole-home renovations and kitchen and bath remodels for Pepper Pike homes, designed by our in-house architect and built by our own crew.",
        "photo": "second-story-addition-after.jpg",
        "photo_alt": "Two-story home after a second-story addition by Chagrin Valley Cornerstone",
        "quote_intro": "Tell us about your Pepper Pike home and your plans. We'll set up a free, no-pressure visit.",
        "body": """
<h2>Renovations and Additions in Pepper Pike</h2>
<p>Pepper Pike is known for its large lots and substantial homes, many built in the mid-20th century and later. These houses often have great bones but dated layouts: closed kitchens, small primary baths and rooms that don't fit how families live today. Renovating and adding on lets you keep the lot and the location while getting the home you want.</p>
<p>Because we have a <strong>licensed architect on staff</strong>, we can take on the kind of layout changes and additions these homes often need, and make the new work match the original architecture.</p>

<h2>Projects We Do in Pepper Pike</h2>
<ul>
  <li><a href="/home-additions/">Home additions</a>: primary suites, family rooms and garages</li>
  <li><a href="/design-build/">Design-build</a> whole-home renovations</li>
  <li><a href="/kitchen-remodeling/">Kitchen remodeling</a> with open layouts</li>
  <li><a href="/bathroom-remodeling/">Primary bathroom renovations</a></li>
  <li><a href="/decks-outdoor-living/">Covered porches, decks and patios</a></li>
  <li><a href="/roofing-siding-windows/">Roof, siding and window replacement</a></li>
</ul>

<h2>Why Pepper Pike Homeowners Choose Us</h2>
<ul>
  <li><strong>Design that respects the house.</strong> Additions that look original, not tacked on.</li>
  <li><strong>Discretion and a clean site.</strong> We treat your home and your neighbors with respect.</li>
  <li><strong>One accountable team</strong> from design through the final walkthrough.</li>
  <li><strong>Permits handled</strong> with the City of Pepper Pike.</li>
</ul>
""",
        "faqs": [
            ("Do you serve Pepper Pike?",
             "Yes. Pepper Pike is a short drive from our Chagrin Falls base and one of the communities we work in regularly."),
            ("Can you design an addition for my Pepper Pike home?",
             "Yes. Our in-house licensed architect designs additions to match your home's existing style, and our crew builds them."),
            ("Do you handle permits in Pepper Pike?",
             "Yes. We prepare drawings and handle permits and inspections with the city."),
        ],
    },
    {
        "slug": "moreland-hills",
        "name": "Moreland Hills",
        "county": "Cuyahoga County",
        "title": "General Contractor in Moreland Hills, OH | Custom Homes & Additions",
        "description": "Custom homes, additions and remodeling in Moreland Hills, OH. Chagrin Falls general contractor with a licensed architect on staff.",
        "tag": "Moreland Hills, Ohio",
        "h1_html": 'General Contractor in <span class="accent">Moreland Hills, OH</span>',
        "lede": "Custom homes, additions and renovations for Moreland Hills properties, planned around wooded, rolling lots by a team that designs and builds in-house.",
        "photo": "custom-staircase-railing.jpg",
        "photo_alt": "New staircase with painted newel posts and black iron balusters",
        "quote_intro": "Tell us about your Moreland Hills property and your project. We'll schedule a visit.",
        "body": """
<h2>Building and Remodeling in Moreland Hills</h2>
<p>Moreland Hills sits right next to Chagrin Falls, and its wooded, rolling lots and larger homes are some of the most distinctive in the valley. Projects here often involve slopes, mature trees and long driveways, all of which affect how an addition or new home is planned and built.</p>
<p>With a <strong>licensed architect on staff</strong>, we plan around those site conditions from the start, so the design fits the land as well as the house.</p>

<h2>Projects We Do in Moreland Hills</h2>
<ul>
  <li><a href="/new-home-construction/">Custom new homes</a></li>
  <li><a href="/home-additions/">Home additions</a> and second stories</li>
  <li><a href="/design-build/">Design-build</a> whole-home renovations</li>
  <li><a href="/kitchen-remodeling/">Kitchen</a> and <a href="/bathroom-remodeling/">bathroom</a> remodeling</li>
  <li><a href="/decks-outdoor-living/">Decks, porches and outdoor living</a> for sloped yards</li>
  <li><a href="/basement-finishing/">Basement finishing</a>, including walkout basements</li>
</ul>

<h2>Why Moreland Hills Homeowners Choose Us</h2>
<ul>
  <li><strong>Practically neighbors.</strong> We're based in Chagrin Falls, right next door.</li>
  <li><strong>Site-aware design.</strong> Our architect plans for slope, trees and access.</li>
  <li><strong>Our own crew</strong>, not rotating subcontractors.</li>
  <li><strong>Permits handled</strong> with the village.</li>
</ul>
""",
        "faqs": [
            ("Do you work in Moreland Hills?",
             "Yes. Moreland Hills borders Chagrin Falls, where we're based, and we work there regularly."),
            ("Can you build on a sloped or wooded lot?",
             "Yes. Sloped and wooded lots are common in Moreland Hills, and planning for them up front with our in-house architect keeps the project on budget."),
            ("Do you build custom homes in Moreland Hills?",
             "Yes. We design and build custom homes, and we can also help you evaluate a lot before you buy."),
        ],
    },
    {
        "slug": "bainbridge",
        "name": "Bainbridge",
        "county": "Geauga County",
        "title": "General Contractor in Bainbridge Township, OH | Additions & New Homes",
        "description": "General contractor for Bainbridge Township, OH: additions, custom homes, decks, remodeling and basements. Licensed architect on staff.",
        "tag": "Bainbridge Township, Ohio",
        "h1_html": 'General Contractor in <span class="accent">Bainbridge, OH</span>',
        "lede": "Additions, custom homes, decks and remodeling for Bainbridge Township homeowners, from a Chagrin Falls team with an architect on staff.",
        "photo": "roof-tear-off-second-story.jpg",
        "photo_alt": "Crew removing an old roof to build a second story",
        "quote_intro": "Tell us about your Bainbridge property and what you'd like to build. We'll come out for a free visit.",
        "body": """
<h2>Building and Remodeling in Bainbridge Township</h2>
<p>Bainbridge Township, in Geauga County just east of Chagrin Falls, has larger lots and a more rural feel than the inner suburbs. Many homes are on private wells and septic systems, which matters when you're planning an addition, a new home or a new bathroom. Septic capacity and placement can limit where you can build and how many bedrooms you can add.</p>
<p>We plan for those factors from the first visit. Our <strong>licensed architect on staff</strong> designs with the site, the septic and township zoning in mind.</p>

<h2>Projects We Do in Bainbridge</h2>
<ul>
  <li><a href="/home-additions/">Home additions</a> and garages</li>
  <li><a href="/new-home-construction/">Custom new homes</a></li>
  <li><a href="/decks-outdoor-living/">Decks, porches and outdoor living</a></li>
  <li><a href="/basement-finishing/">Basement finishing</a></li>
  <li><a href="/kitchen-remodeling/">Kitchen</a> and <a href="/bathroom-remodeling/">bathroom</a> remodeling</li>
  <li><a href="/roofing-siding-windows/">Roofing, siding and windows</a></li>
</ul>

<h2>Why Bainbridge Homeowners Choose Us</h2>
<ul>
  <li><strong>Close by.</strong> Bainbridge is right next to our Chagrin Falls base.</li>
  <li><strong>We understand Geauga County projects</strong>, including township zoning and county permitting.</li>
  <li><strong>Architect and builder together</strong> for additions and new homes.</li>
  <li><strong>Our own crew</strong> on every job.</li>
</ul>
""",
        "faqs": [
            ("Do you work in Bainbridge Township?",
             "Yes. Bainbridge is right next to Chagrin Falls and one of the communities we serve most."),
            ("Does a septic system affect adding a bedroom?",
             "It can. Septic systems are often sized by number of bedrooms, so adding one may require review or upgrades. We'll factor this into planning from the start."),
            ("Who issues building permits in Bainbridge?",
             "Bainbridge projects typically involve township zoning approval and permits through Geauga County. We handle the process for you."),
        ],
    },
    {
        "slug": "orange",
        "name": "Orange",
        "county": "Cuyahoga County",
        "title": "General Contractor in Orange Village, OH | Remodeling & Additions",
        "description": "Remodeling, additions and renovations in Orange Village, OH from a Chagrin Falls general contractor with a licensed architect on staff.",
        "tag": "Orange Village, Ohio",
        "h1_html": 'General Contractor in <span class="accent">Orange, OH</span>',
        "lede": "Kitchen and bath remodeling, additions and renovations for Orange Village homes, by a local team that designs and builds in-house.",
        "photo": "bathroom-remodel.jpg",
        "photo_alt": "Bathroom remodel with herringbone marble tile shower",
        "quote_intro": "Tell us about your Orange Village home and what you'd like to change. We'll set up a free visit.",
        "body": """
<h2>Remodeling and Additions in Orange Village</h2>
<p>Orange Village is a quiet, residential community with spacious lots and a mix of ranches and two-story homes. Ranch homes in particular are great candidates for renovation: opening up the kitchen, updating baths, adding a primary suite on the main floor, or going up with a second story.</p>
<p>We're a Chagrin Falls general contractor with a <strong>licensed architect on staff</strong>, so we can take your project from idea to finished space with one team.</p>

<h2>Projects We Do in Orange</h2>
<ul>
  <li><a href="/home-additions/">Home additions</a>, including main-floor primary suites</li>
  <li><a href="/kitchen-remodeling/">Kitchen remodeling</a> and open floor plans</li>
  <li><a href="/bathroom-remodeling/">Bathroom remodeling</a> and accessible baths</li>
  <li><a href="/basement-finishing/">Basement finishing</a></li>
  <li><a href="/decks-outdoor-living/">Decks and patios</a></li>
  <li><a href="/roofing-siding-windows/">Roofing, siding and windows</a></li>
</ul>

<h2>Why Orange Homeowners Choose Us</h2>
<ul>
  <li><strong>Great for ranch renovations</strong>: open layouts and aging-in-place updates.</li>
  <li><strong>Architect on our team</strong> for wall removals and additions.</li>
  <li><strong>Our own crew</strong>, start to finish.</li>
  <li><strong>Permits handled</strong> with the village.</li>
</ul>
""",
        "faqs": [
            ("Do you work in Orange Village?",
             "Yes. Orange is a short drive from our Chagrin Falls base and part of our regular service area."),
            ("Can you add a primary suite to a ranch home?",
             "Often, yes. A main-floor primary suite addition is a popular way to make a ranch home work long-term. Our architect will look at what your lot and layout allow."),
            ("Do you offer free estimates in Orange?",
             "Yes. Estimates are free and no-pressure. Call (440) 840-3322 to schedule."),
        ],
    },
    {
        "slug": "aurora",
        "name": "Aurora",
        "county": "Portage County",
        "title": "General Contractor in Aurora, OH | Remodeling, Additions & Decks",
        "description": "Kitchen and bath remodeling, basements, additions and decks in Aurora, OH from a Chagrin Falls contractor with an architect on staff.",
        "tag": "Aurora, Ohio",
        "h1_html": 'General Contractor in <span class="accent">Aurora, OH</span>',
        "lede": "Remodeling, basement finishing, additions and decks for Aurora homeowners, from a local team with a licensed architect on staff.",
        "photo": "bath-after.jpg",
        "photo_alt": "Finished bathroom remodel with marble-slab shower",
        "quote_intro": "Tell us about your Aurora home and your project. We'll schedule a free visit.",
        "body": """
<h2>Remodeling and Building in Aurora</h2>
<p>Aurora, just south of the Chagrin Valley in Portage County, has a mix of older homes near the historic town center and newer neighborhoods built over the past few decades. Whether your home needs a full kitchen remodel, a finished basement or a new deck, we bring the same hands-on approach we're known for in Chagrin Falls.</p>

<h2>Projects We Do in Aurora</h2>
<ul>
  <li><a href="/kitchen-remodeling/">Kitchen remodeling</a></li>
  <li><a href="/bathroom-remodeling/">Bathroom remodeling</a></li>
  <li><a href="/basement-finishing/">Basement finishing</a></li>
  <li><a href="/home-additions/">Home additions</a></li>
  <li><a href="/decks-outdoor-living/">Decks, pergolas and patios</a></li>
  <li><a href="/roofing-siding-windows/">Roofing, siding and windows</a></li>
</ul>

<h2>Why Aurora Homeowners Choose Us</h2>
<ul>
  <li><strong>Licensed architect on staff</strong> for layout changes and additions.</li>
  <li><strong>Our own crew</strong>, not rotating subcontractors.</li>
  <li><strong>Clear, itemized estimates</strong> with no surprises.</li>
  <li><strong>Permits handled</strong> with the City of Aurora.</li>
</ul>
""",
        "faqs": [
            ("Do you serve Aurora, Ohio?",
             "Yes. Aurora is part of our regular service area, a short drive from our base in Chagrin Falls."),
            ("Do you handle permits in Aurora?",
             "Yes. We handle permits and inspections with the city for projects that need them."),
            ("Can you finish a basement in a newer Aurora home?",
             "Yes. Newer homes are often great candidates for basement finishing. We'll check ceiling height, egress and moisture during a free visit."),
        ],
    },
    {
        "slug": "gates-mills",
        "name": "Gates Mills",
        "county": "Cuyahoga County",
        "title": "General Contractor in Gates Mills, OH | Renovations & Additions",
        "description": "Renovations, additions and custom homes in Gates Mills, OH. Careful work on historic and estate homes by a Chagrin Falls contractor with an architect on staff.",
        "tag": "Gates Mills, Ohio",
        "h1_html": 'General Contractor in <span class="accent">Gates Mills, OH</span>',
        "lede": "Thoughtful renovations, additions and new homes in Gates Mills, with design by our in-house architect and craftsmanship that respects the village's character.",
        "photo": "second-story-addition-after.jpg",
        "photo_alt": "Two-story home after a second-story addition by Chagrin Valley Cornerstone",
        "quote_intro": "Tell us about your Gates Mills home and your plans. We'll schedule a visit.",
        "body": """
<h2>Renovating With Respect for Gates Mills</h2>
<p>Gates Mills is one of the most distinctive communities in Northeast Ohio, a historic village along the Chagrin River with older homes, large wooded properties and a strong sense of character. Renovating or adding on here calls for care: matching original details, choosing materials that fit, and working with the village on approvals.</p>
<p>Our <strong>licensed architect on staff</strong> makes that possible. We design additions and renovations that look like they belong, then build them with our own crew.</p>

<h2>Projects We Do in Gates Mills</h2>
<ul>
  <li><a href="/home-additions/">Additions</a> designed to match historic architecture</li>
  <li><a href="/design-build/">Whole-home renovations</a> for older homes</li>
  <li><a href="/new-home-construction/">Custom new homes</a></li>
  <li><a href="/kitchen-remodeling/">Kitchen</a> and <a href="/bathroom-remodeling/">bathroom</a> remodeling</li>
  <li><a href="/decks-outdoor-living/">Porches, decks and outdoor living</a></li>
  <li><a href="/roofing-siding-windows/">Roofing, siding and window work</a> on older homes</li>
</ul>

<h2>Why Gates Mills Homeowners Choose Us</h2>
<ul>
  <li><strong>Experience with distinctive homes</strong> along the Chagrin River.</li>
  <li><strong>Architect and builder on one team</strong>, so details are designed, not improvised.</li>
  <li><strong>Discretion</strong> and a clean, respectful job site.</li>
  <li><strong>Approvals handled</strong> with the village.</li>
</ul>
""",
        "faqs": [
            ("Do you work in Gates Mills?",
             "Yes. Gates Mills is part of our Chagrin Valley service area."),
            ("Can you match the details of an older home?",
             "Yes. Our in-house architect designs additions and renovations to match existing rooflines, trim, windows and materials."),
            ("Do you help with village approvals?",
             "Yes. We prepare the drawings and work through the village's permit and approval process for you."),
        ],
    },
]


AREA_HUB = {
    "title": "Service Areas | Chagrin Valley Cornerstone, General Contractor",
    "description": "Chagrin Valley Cornerstone serves Chagrin Falls, Solon, Pepper Pike, Moreland Hills, Bainbridge, Orange, Aurora and Gates Mills, OH.",
    "tag": "Where We Work",
    "h1_html": 'Serving the <span class="accent">Chagrin Valley</span>',
    "lede": "Based in Chagrin Falls, we build and remodel homes across the Eastside suburbs and the Chagrin Valley.",
    "photo": "second-story-addition-after.jpg",
    "photo_alt": "Two-story home after a second-story addition by Chagrin Valley Cornerstone",
    "quote_intro": "If you're near Chagrin Falls, there's a good chance we can help. Tell us where you are and what you're planning.",
    "body": """
<h2>Our Home Base: Chagrin Falls</h2>
<p>Chagrin Valley Cornerstone is a locally owned general contractor based in Chagrin Falls, Ohio, serving the area since 2013. We work in the communities around the valley, close enough that we're never far from your project.</p>

<h2>Communities We Serve</h2>
<ul>
  <li><a href="/">Chagrin Falls</a>, our home base</li>
  <li><a href="/solon/">Solon</a></li>
  <li><a href="/pepper-pike/">Pepper Pike</a></li>
  <li><a href="/moreland-hills/">Moreland Hills</a></li>
  <li><a href="/bainbridge/">Bainbridge Township</a></li>
  <li><a href="/orange/">Orange Village</a></li>
  <li><a href="/aurora/">Aurora</a></li>
  <li><a href="/gates-mills/">Gates Mills</a></li>
</ul>
<p>Don't see your town? We also take on projects in surrounding communities. Give us a call and we'll let you know.</p>

<h2>What We Do in Every Community</h2>
<ul>
  <li><a href="/home-additions/">Home additions</a></li>
  <li><a href="/design-build/">Design-build</a> with our in-house architect</li>
  <li><a href="/kitchen-remodeling/">Kitchen remodeling</a></li>
  <li><a href="/bathroom-remodeling/">Bathroom remodeling</a></li>
  <li><a href="/basement-finishing/">Basement finishing</a></li>
  <li><a href="/new-home-construction/">New home construction</a></li>
  <li><a href="/decks-outdoor-living/">Decks and outdoor living</a></li>
  <li><a href="/roofing-siding-windows/">Roofing, siding and windows</a></li>
</ul>
""",
    "faqs": [
        ("Where is Chagrin Valley Cornerstone located?",
         "We're based in Chagrin Falls, Ohio 44022 and serve the surrounding Chagrin Valley and Eastside communities."),
        ("Do you work outside the towns listed?",
         "Often, yes. Call (440) 840-3322 and tell us where your project is."),
    ],
}
