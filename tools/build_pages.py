#!/usr/bin/env python3
"""Generate inner pages that share the ND Construction chrome."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PHONE_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M5 3h3l2 5-2.5 1.5a11 11 0 0 0 7 7L16 14l5 2v3a2 2 0 0 1-2 2A17 17 0 0 1 3 5a2 2 0 0 1 2-2Z"/></svg>'
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
MAIL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="1"/><path d="m3 7 9 6 9-6"/></svg>'
SMS = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M4 5h16v11H9l-5 4V5Z"/></svg>'

SERVICES = [
    ("repairs", "Handyman repairs", "Service calls, punch lists and licensed repairs for homes, rentals and businesses."),
    ("plumbing", "Plumbing repairs", "Faucets, disposals, fixtures and plumbing repairs installed and replaced."),
    ("electrical", "Electrical fixtures", "Light fixtures, lighting updates and ceiling fans installed and replaced."),
    ("drywall", "Drywall", "Patching, repair and finishing so walls and ceilings are ready for paint."),
    ("remodeling", "Remodeling", "Kitchens, baths and whole rooms, from layout through tile, trim and fixtures."),
    ("property-maintenance", "Property maintenance", "Make-readies, turns, work orders and recurring maintenance for managed properties."),
]


def pfx(depth):
    return "../" * depth


def head(depth, title, desc, canonical, extra_schema=""):
    r = pfx(depth)
    return f"""<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="google-site-verification" content="WCgRIhiS7F0KLmqPXUPXfdO3L8cjYW-iHpI_uCzUSGQ" />
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>🔨 {title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{canonical}">
<meta name="theme-color" content="#121417">
<meta name="format-detection" content="telephone=yes">
<link rel="icon" href="{r}favicon.ico" sizes="32x32">
<link rel="icon" type="image/png" sizes="32x32" href="{r}assets/favicon-32.png">
<link rel="icon" type="image/png" sizes="192x192" href="{r}assets/icon-192.png">
<link rel="apple-touch-icon" href="{r}assets/apple-touch-icon.png">
<link rel="preload" href="{r}assets/fonts/playfair-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{r}assets/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin>
<meta property="og:type" content="website">
<meta property="og:locale" content="en_US">
<meta property="og:site_name" content="ND Construction">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="https://ndconstructionaz.com/assets/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="ND Construction LLC logo. Licensed, bonded and insured contractor in Mesa, AZ.">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="https://ndconstructionaz.com/assets/og-image.png">
<meta name="twitter:image:alt" content="ND Construction LLC logo. Licensed, bonded and insured contractor in Mesa, AZ.">
<link rel="stylesheet" href="{r}site.css">
{extra_schema}
</head>
"""


def header(depth, current=""):
    r = pfx(depth)
    def cur(key):
        return ' aria-current="page"' if current == key else ""
    return f"""<body>
<a class="skip" href="#main">Skip to main content</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="{r}" aria-label="ND Construction home"><picture><source type="image/webp" srcset="{r}assets/logo.webp"><img src="{r}assets/logo.png" width="360" height="124" alt="ND Construction LLC"></picture></a>
    <nav class="nav" aria-label="Main">
      <ul>
        <li><a href="{r}#work">Our work</a></li>
        <li><a href="{r}services/"{cur("services")}>Services</a></li>
        <li><a href="{r}property-managers/"{cur("pm")}>Property managers</a></li>
        <li><a href="{r}reviews/"{cur("reviews")}>Reviews</a></li>
        <li><a href="{r}service-area/"{cur("area")}>Service area</a></li>
        <li><a href="{r}#contact">Contact</a></li>
      </ul>
    </nav>
    <a class="header-phone" href="tel:+14805805168">(480) 580-5168</a>
    <a class="btn btn-primary header-cta" href="{r}request-estimate/">Request an Estimate</a>
    <a class="btn btn-primary header-cta-mobile" href="{r}request-estimate/">Estimate</a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="mobile-nav" aria-label="Open menu"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M3 7h18M3 12h18M3 17h18"/></svg></button>
  </div>
  <nav id="mobile-nav" class="mobile-nav" aria-label="Mobile" hidden>
    <ul>
      <li><a href="{r}#work">Our work</a></li>
      <li><a href="{r}services/"{cur("services")}>Services</a></li>
      <li><a href="{r}property-managers/"{cur("pm")}>Property managers</a></li>
      <li><a href="{r}reviews/"{cur("reviews")}>Reviews</a></li>
      <li><a href="{r}service-area/"{cur("area")}>Service area</a></li>
      <li><a href="{r}#contact">Contact</a></li>
      <li><a class="btn btn-primary" href="{r}request-estimate/">Request an Estimate</a></li>
      <li><a class="btn btn-outline" href="tel:+14805805168">{PHONE_SVG}Call (480) 580-5168</a></li>
    </ul>
  </nav>
</header>
"""


def footer(depth):
    r = pfx(depth)
    return f"""<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <a class="footer-logo" href="{r}" aria-label="ND Construction home"><img src="{r}assets/logo.png" width="360" height="124" alt="ND Construction LLC" loading="lazy"></a>
        <p style="margin-top:18px">ND Construction LLC &middot; Mesa, Arizona<br>Licensed, bonded and insured &middot; AZ ROC #361255</p>
      </div>
      <div>
        <h2>Contact</h2>
        <ul>
          <li><a href="{r}request-estimate/">Request an Estimate</a></li>
          <li><a href="tel:+14805805168">(480) 580-5168</a></li>
          <li><a href="sms:+14805805168">Text us</a></li>
          <li><a href="mailto:ndconstructionaz@gmail.com">ndconstructionaz@gmail.com</a></li>
        </ul>
      </div>
      <div>
        <h2>Services</h2>
        <ul>
          <li><a href="{r}services/repairs/">Handyman repairs</a></li>
          <li><a href="{r}services/plumbing/">Plumbing repairs</a></li>
          <li><a href="{r}services/electrical/">Electrical fixtures</a></li>
          <li><a href="{r}services/drywall/">Drywall</a></li>
          <li><a href="{r}services/remodeling/">Remodeling</a></li>
          <li><a href="{r}services/property-maintenance/">Property maintenance</a></li>
          <li><a href="{r}property-managers/">Property managers</a></li>
        </ul>
      </div>
      <div>
        <h2>Explore</h2>
        <ul>
          <li><a href="{r}#work">Our work</a></li>
          <li><a href="{r}reviews/">Reviews</a></li>
          <li><a href="{r}commercial/">Commercial projects</a></li>
          <li><a href="{r}service-area/">Service area</a></li>
          <li><a href="{r}privacy/">Privacy</a></li>
          <li><a href="https://www.yelp.com/biz/nd-construction-mesa" rel="noopener">Yelp</a></li>
          <li><a href="https://g.page/r/CV2xoYdon11oEBM" rel="noopener">Google</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-base">
      <span>&copy; <span id="yr">2026</span> ND Construction LLC. Serving Mesa, Gilbert, Chandler, Tempe, Queen Creek, Scottsdale, Phoenix and nearby.</span>
      <span>Verify our license at the <a href="https://roc.az.gov/" rel="noopener">Arizona Registrar of Contractors</a></span>
    </div>
  </div>
</footer>
<nav class="action-bar" aria-label="Quick contact">
  <a href="{r}request-estimate/">Estimate</a>
  <a href="tel:+14805805168">{PHONE_SVG}Call</a>
  <a href="sms:+14805805168">{SMS}Text</a>
</nav>
<script src="{r}lead-track.js" defer></script>
<script src="{r}form-config.js" defer></script>
<script src="{r}reviews.js" defer></script>
<script src="{r}estimate-form.js" defer></script>
<script src="{r}site.js" defer></script>
</body>
</html>
"""


def form_html(depth, service_value=""):
    r = pfx(depth)
    options = [
        ("", "Choose a service"),
        ("repairs", "Handyman / repairs"),
        ("plumbing", "Plumbing repairs"),
        ("electrical", "Electrical fixtures"),
        ("drywall", "Drywall"),
        ("remodeling", "Remodeling"),
        ("property-maintenance", "Property maintenance"),
        ("make-ready", "Make-ready / turn"),
        ("commercial", "Commercial"),
        ("other", "Other"),
    ]
    opts = "\n".join(
        f'<option value="{v}"{" selected" if v == service_value else ""}>{l}</option>' for v, l in options
    )
    return f"""<form class="estimate-form" data-root="{r}" action="https://gforms.org/ndconstructionaz@gmail.com" method="POST" enctype="multipart/form-data" novalidate>
  <input type="hidden" name="lead_source" value="">
  <input type="hidden" name="utm_source" value="">
  <input type="hidden" name="utm_medium" value="">
  <input type="hidden" name="utm_campaign" value="">
  <input type="hidden" name="utm_term" value="">
  <input type="hidden" name="utm_content" value="">
  <input type="hidden" name="page_url" value="">
  <input type="hidden" name="_next" value="https://ndconstructionaz.com/request-estimate/thanks/">
  <input type="hidden" name="_url" value="">
  <div class="hp" aria-hidden="true">
    <label for="company_website_{depth}_{service_value or "x"}">Company website</label>
    <input id="company_website_{depth}_{service_value or "x"}" type="text" name="company_website" tabindex="-1" autocomplete="off">
  </div>
  <div class="form-grid two">
    <div class="field"><label for="name_{depth}_{service_value or "x"}">Name</label><input id="name_{depth}_{service_value or "x"}" name="name" autocomplete="name" required></div>
    <div class="field"><label for="phone_{depth}_{service_value or "x"}">Phone</label><input id="phone_{depth}_{service_value or "x"}" name="phone" type="tel" autocomplete="tel" required></div>
  </div>
  <div class="field"><label for="email_{depth}_{service_value or "x"}">Email</label><input id="email_{depth}_{service_value or "x"}" name="email" type="email" autocomplete="email" required></div>
  <div class="form-grid two">
    <div class="field"><label for="address_{depth}_{service_value or "x"}">Project address</label><input id="address_{depth}_{service_value or "x"}" name="address" autocomplete="street-address"><p class="hint">Address or ZIP is required.</p></div>
    <div class="field"><label for="zip_{depth}_{service_value or "x"}">ZIP code</label><input id="zip_{depth}_{service_value or "x"}" name="zip" inputmode="numeric" autocomplete="postal-code"></div>
  </div>
  <div class="field"><label for="service_{depth}_{service_value or "x"}">Service type</label><select id="service_{depth}_{service_value or "x"}" name="service_type" required>{opts}</select></div>
  <div class="field"><label for="description_{depth}_{service_value or "x"}">Project description</label><textarea id="description_{depth}_{service_value or "x"}" name="description" required></textarea></div>
  <div class="form-grid two">
    <div class="field"><label for="timeline_{depth}_{service_value or "x"}">Preferred timeline</label>
      <select id="timeline_{depth}_{service_value or "x"}" name="timeline">
        <option value="">No preference</option>
        <option value="asap">As soon as possible</option>
        <option value="2-weeks">Within 2 weeks</option>
        <option value="1-month">Within a month</option>
        <option value="flexible">Flexible</option>
      </select>
    </div>
    <div class="field"><label for="budget_{depth}_{service_value or "x"}">Estimated budget (optional)</label><input id="budget_{depth}_{service_value or "x"}" name="budget" placeholder="Optional"></div>
  </div>
  <div class="field">
    <label for="photos_{depth}_{service_value or "x"}">Photos from your phone</label>
    <input id="photos_{depth}_{service_value or "x"}" name="photos[]" type="file" accept="image/*" multiple>
    <p class="photo-list">No photos selected. You can attach several pictures of the job.</p>
  </div>
  <p class="form-status" hidden></p>
  <div class="form-fallback" hidden>
    <p>The website could not confirm that this request was delivered. Your details are still filled in. Call, text, or email them now so the job is not lost. If you email, attach any photos again.</p>
    <div class="btn-row">
      <a class="btn btn-primary" href="tel:+14805805168">Call (480) 580-5168</a>
      <a class="btn btn-outline" data-fallback-text href="sms:+14805805168">Text (480) 580-5168</a>
      <a class="btn btn-outline" data-fallback-mail href="mailto:ndconstructionaz@gmail.com">Email these details</a>
    </div>
  </div>
  <button class="btn btn-primary" type="submit">Send estimate request</button>
  <p class="form-backups">Prefer to talk? Call <a href="tel:+14805805168">(480) 580-5168</a>, text photos, or email <a href="mailto:ndconstructionaz@gmail.com">ndconstructionaz@gmail.com</a>.</p>
  <noscript><p class="form-backups">JavaScript is off. This form still emails ND Construction. You can also use the phone and email links above.</p></noscript>
</form>
"""


def crumbs(depth, items):
    r = pfx(depth)
    parts = [f'<a href="{r}">ND Construction</a>']
    for label, href in items:
        parts.append(f'<a href="{href}">{label}</a>' if href else label)
    return '<p class="crumb">' + " / ".join(parts) + "</p>"


def write(path, html):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(html, encoding="utf-8")
    print("wrote", path.relative_to(ROOT))


def service_schema(name, desc, url):
    return f"""<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "Service",
  "name": "{name}",
  "description": "{desc}",
  "url": "{url}",
  "provider": {{
    "@type": "GeneralContractor",
    "@id": "https://ndconstructionaz.com/#business",
    "name": "ND Construction",
    "telephone": "+1-480-580-5168",
    "email": "ndconstructionaz@gmail.com",
    "areaServed": "Mesa, AZ and the East Valley"
  }},
  "areaServed": ["Mesa", "Gilbert", "Chandler", "Tempe", "Queen Creek", "Scottsdale", "Phoenix"]
}}
</script>
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "LocalBusiness",
  "@id": "https://ndconstructionaz.com/#business",
  "name": "ND Construction",
  "url": "https://ndconstructionaz.com/",
  "telephone": "+1-480-580-5168",
  "email": "ndconstructionaz@gmail.com",
  "address": {{"@type": "PostalAddress", "addressLocality": "Mesa", "addressRegion": "AZ", "addressCountry": "US"}}
}}
</script>"""


SERVICE_COPY = {
    "repairs": {
        "title": "Handyman and Repair Services in Mesa, AZ | ND Construction",
        "desc": "Licensed handyman repairs, punch lists and service calls in Mesa and the East Valley. AZ ROC #361255. Request an estimate with photos.",
        "h1": "Handyman repairs and service calls.",
        "lede": "When a repair needs a licensed contractor, ND Construction comes out, looks at the job and gives you a clear quote before work starts.",
        "body": """
      <p>Homeowners and property managers call us for the repairs that keep getting put off: damaged walls, doors that stick, fixture problems, punch-list items and the jobs that need more than a quick patch.</p>
      <h2>Typical repair work</h2>
      <ul class="checklist">
        <li>Service calls and punch lists</li>
        <li>Drywall patches and paint-ready repairs</li>
        <li>Doors, trim and finish carpentry fixes</li>
        <li>Plumbing and electrical fixture repairs</li>
        <li>Water-damage follow-up after the source is stopped</li>
      </ul>
      <p>Send photos with your request so we can understand the scope before the walkthrough. See recent repair photos in <a href="../../#work">our work gallery</a>.</p>
""",
        "review_key": "repairs",
    },
    "plumbing": {
        "title": "Plumbing Fixture Repair in Mesa, AZ | ND Construction",
        "desc": "Plumbing fixture installation and repairs in Mesa, Gilbert, Chandler and the East Valley. Licensed contractor, AZ ROC #361255.",
        "h1": "Plumbing fixtures and repairs.",
        "lede": "Faucets, disposals, fixture replacements and plumbing repairs for homes, rentals and small commercial spaces.",
        "body": """
      <p>ND Construction handles fixture-level plumbing: replacements, installs and repairs that restore a kitchen, bath or rental unit to working order.</p>
      <h2>What we take on</h2>
      <ul class="checklist">
        <li>Faucet and fixture replacement</li>
        <li>Garbage disposal install and replacement</li>
        <li>Plumbing repairs tied to remodels and turns</li>
        <li>Fixture updates during make-readies</li>
      </ul>
      <p>If you are updating a kitchen or bath, see <a href="../remodeling/">remodeling</a>. Property managers can send turns through the <a href="../../property-managers/">property manager page</a>.</p>
""",
        "review_key": "plumbing",
    },
    "electrical": {
        "title": "Electrical Fixture Installation in Mesa, AZ | ND Construction",
        "desc": "Light fixture, lighting update and ceiling fan installation in Mesa and the East Valley. Licensed, bonded and insured. AZ ROC #361255.",
        "h1": "Electrical fixtures, lighting and fans.",
        "lede": "Light fixtures, lighting updates and ceiling fans installed and replaced for homes, rentals and businesses.",
        "body": """
      <p>We install and replace the electrical fixtures people live with every day: lights, fans and the updates that finish a remodel or a rental turn.</p>
      <h2>What we take on</h2>
      <ul class="checklist">
        <li>Light fixture installation and replacement</li>
        <li>Ceiling fan installation</li>
        <li>Lighting updates during remodels</li>
        <li>Fixture work as part of make-readies and repairs</li>
      </ul>
      <p>Pair fixture work with <a href="../drywall/">drywall repair</a> or a larger <a href="../remodeling/">remodel</a> when the room needs more than a swap.</p>
""",
        "review_key": "electrical",
    },
    "drywall": {
        "title": "Drywall Repair in Mesa, AZ | ND Construction",
        "desc": "Drywall patching, repair and finishing in Mesa and the East Valley so walls and ceilings are ready for paint. AZ ROC #361255.",
        "h1": "Drywall repair and finishing.",
        "lede": "Patching, repair and finishing so walls and ceilings are ready for paint in homes, rentals and commercial spaces.",
        "body": """
      <p>Drywall is often the difference between a unit that looks finished and one that still shows the last tenant, leak or remodel. We patch, repair and finish so the surface is ready for paint.</p>
      <h2>What we take on</h2>
      <ul class="checklist">
        <li>Hole and crack patching</li>
        <li>Water-damage drywall repair after the leak is fixed</li>
        <li>Texture and finish matching as the job requires</li>
        <li>Make-ready drywall so a unit can be painted and rented</li>
      </ul>
      <p>See related <a href="../repairs/">repair work</a> and <a href="../../property-managers/">property manager services</a>.</p>
""",
        "review_key": "drywall",
    },
    "remodeling": {
        "title": "Kitchen and Bath Remodeling in Mesa, AZ | ND Construction",
        "desc": "Kitchen, bathroom and whole-room remodeling in Mesa and the East Valley. Licensed contractor, AZ ROC #361255. Request an estimate with photos.",
        "h1": "Remodeling, start to finish.",
        "lede": "Kitchens, baths and whole rooms, from layout and framing through tile, trim and fixtures, handled by one licensed contractor.",
        "body": """
      <p>ND Construction takes remodels from the first walkthrough to the final punch list. Framing, drywall, plumbing and electrical fixtures, flooring, carpentry and finish work stay under one license.</p>
      <h2>Remodel work</h2>
      <ul class="checklist">
        <li>Kitchen remodels</li>
        <li>Bathroom and shower remodels</li>
        <li>Flooring, trim, doors and accent walls</li>
        <li>Fixture, lighting and finish updates</li>
      </ul>
      <p>Browse completed rooms in <a href="../../#work">our work gallery</a>, then send photos of your space with the estimate form.</p>
""",
        "review_key": "remodeling",
    },
    "property-maintenance": {
        "title": "Property Maintenance for Rentals in Mesa, AZ | ND Construction",
        "desc": "Recurring property maintenance, make-readies, turns and work orders for rental and managed properties in Mesa and the East Valley. AZ ROC #361255.",
        "h1": "Property maintenance that keeps units rent-ready.",
        "lede": "Make-readies, turns, work orders and the recurring repairs that keep managed properties in service.",
        "body": """
      <p>Property managers need a licensed contractor who can take a work order, document the job with photos and get the unit back without a string of separate trades.</p>
      <h2>Maintenance work</h2>
      <ul class="checklist">
        <li>Make-readies and unit turns</li>
        <li>Tenant repair requests and punch lists</li>
        <li>Drywall, flooring, doors and fixture repairs</li>
        <li>Recurring maintenance for managed properties</li>
      </ul>
      <p>Read how we work with managers on the <a href="../../property-managers/">property manager page</a>, or send the work order through the estimate form.</p>
""",
        "review_key": "property-maintenance",
    },
}


def build_service(slug):
    info = SERVICE_COPY[slug]
    depth = 2
    url = f"https://ndconstructionaz.com/services/{slug}/"
    html = head(depth, info["title"], info["desc"], url, service_schema(info["h1"], info["desc"], url))
    html += header(depth, "services")
    html += f"""<main id="main">
<section class="hero hero--texture page-hero" aria-labelledby="hero-h">
  <div class="wrap hero-inner">
    {crumbs(depth, [("Services", "../"), (info["h1"].rstrip("."), "")])}
    <p class="eyebrow">Services</p>
    <h1 id="hero-h">{info["h1"]}</h1>
    <p class="lede">{info["lede"]}</p>
    <div class="btn-row">
      <a class="btn btn-primary" href="../../request-estimate/?service={slug}">Request an Estimate</a>
      <a class="btn btn-outline" href="tel:+14805805168">{PHONE_SVG}Call (480) 580-5168</a>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap two-col">
    <div class="prose">
      {info["body"]}
      <h2>License</h2>
      <p>ND Construction LLC is licensed, bonded and insured. Arizona ROC license #361255. Serving Mesa, Gilbert, Chandler, Tempe, Queen Creek, Scottsdale and Phoenix.</p>
      <div class="related">
        <a href="../repairs/">Repairs</a>
        <a href="../plumbing/">Plumbing</a>
        <a href="../electrical/">Electrical</a>
        <a href="../drywall/">Drywall</a>
        <a href="../remodeling/">Remodeling</a>
        <a href="../property-maintenance/">Property maintenance</a>
      </div>
    </div>
    <aside class="aside-card" aria-label="Request an estimate">
      <h2>Request an estimate</h2>
      <p>Send the address, a short description and photos from your phone.</p>
      <a class="btn btn-primary" href="../../request-estimate/?service={slug}">Open the estimate form</a>
      <a class="btn btn-outline" href="tel:+14805805168">{PHONE_SVG}Call (480) 580-5168</a>
      <a class="btn btn-outline" href="mailto:ndconstructionaz@gmail.com">{MAIL}Email us</a>
    </aside>
  </div>
</section>
<section class="section bg-ivory" aria-labelledby="rev-h">
  <div class="wrap">
    <p class="eyebrow">Reviews</p>
    <h2 id="rev-h">What clients said on Yelp.</h2>
    <div data-reviews="{info["review_key"]}" data-src="../../reviews.json" data-limit="2"></div>
  </div>
</section>
</main>
"""
    html += footer(depth)
    write(ROOT / "services" / slug / "index.html", html)


def build_services_hub():
    depth = 1
    title = "Contractor Services in Mesa, AZ | ND Construction"
    desc = "Remodeling, repairs, plumbing fixtures, electrical fixtures, drywall and property maintenance from a licensed Mesa contractor. AZ ROC #361255."
    html = head(depth, title, desc, "https://ndconstructionaz.com/services/")
    html += header(depth, "services")
    cards = "\n".join(
        f'<li class="service reveal"><span class="service-num">{i:02d}</span><h3><a href="{slug}/">{name}</a></h3><p>{blurb}</p></li>'
        for i, (slug, name, blurb) in enumerate(SERVICES, 1)
    )
    html += f"""<main id="main">
<section class="hero hero--texture page-hero" aria-labelledby="hero-h">
  <div class="wrap hero-inner">
    {crumbs(depth, [("Services", "")])}
    <p class="eyebrow">Services</p>
    <h1 id="hero-h">Licensed work for homes, rentals and businesses.</h1>
    <p class="lede">Choose a service to see the details, or send photos and a short description for an estimate.</p>
    <div class="btn-row"><a class="btn btn-primary" href="../request-estimate/">Request an Estimate</a></div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <ul class="services">{cards}</ul>
  </div>
</section>
</main>
"""
    html += footer(depth)
    write(ROOT / "services" / "index.html", html)


def build_estimate():
    depth = 1
    title = "Request an Estimate | ND Construction Mesa, AZ"
    desc = "Request an estimate from ND Construction. Send your contact details, project address, description and photos. Licensed Mesa contractor, AZ ROC #361255."
    html = head(depth, title, desc, "https://ndconstructionaz.com/request-estimate/")
    html += header(depth)
    html += f"""<main id="main">
<section class="hero hero--texture page-hero" aria-labelledby="hero-h">
  <div class="wrap hero-inner">
    {crumbs(depth, [("Request an Estimate", "")])}
    <p class="eyebrow">Estimate request</p>
    <h1 id="hero-h">Tell us about the job.</h1>
    <p class="lede">Send your contact details, the project address or ZIP, a short description and photos from your phone. We will follow up to talk through the work.</p>
  </div>
</section>
<section class="section">
  <div class="wrap two-col">
    <div>
      {form_html(depth)}
    </div>
    <aside class="aside-card" aria-label="Other ways to reach us">
      <h2>Other ways to reach us</h2>
      <p>Mon&ndash;Fri 7&ndash;5, Sat 8&ndash;2. Sunday closed.</p>
      <a class="btn btn-primary" href="tel:+14805805168">{PHONE_SVG}Call (480) 580-5168</a>
      <a class="btn btn-outline" href="sms:+14805805168">{SMS}Text photos</a>
      <a class="btn btn-outline" href="mailto:ndconstructionaz@gmail.com?subject=Project%20inquiry%20for%20ND%20Construction">{MAIL}Email us</a>
    </aside>
  </div>
</section>
</main>
"""
    html += footer(depth)
    write(ROOT / "request-estimate" / "index.html", html)

    thanks = head(2, "Estimate request sent | ND Construction", "Thanks for contacting ND Construction. We will follow up about your estimate request.", "https://ndconstructionaz.com/request-estimate/thanks/")
    thanks = thanks.replace('content="index, follow, max-image-preview:large"', 'content="noindex, follow"')
    thanks += header(2)
    thanks += """<main id="main">
<section class="hero hero--texture page-hero" aria-labelledby="hero-h">
  <div class="wrap hero-inner">
    <p class="eyebrow">Thank you</p>
    <h1 id="hero-h">Request confirmed.</h1>
    <p class="lede" id="thanks-copy">The form service confirmed this estimate request. ND Construction will follow up using the phone or email you sent. If you need us sooner, call (480) 580-5168.</p>
    <div class="btn-row">
      <a class="btn btn-primary" href="tel:+14805805168">Call (480) 580-5168</a>
      <a class="btn btn-outline" href="../../">Back to home</a>
    </div>
  </div>
</section>
</main>
"""
    thanks += footer(2)
    write(ROOT / "request-estimate" / "thanks" / "index.html", thanks)


def build_reviews():
    depth = 1
    title = "Customer Reviews | ND Construction Mesa, AZ"
    desc = "Verified five-star Yelp reviews for ND Construction, a licensed Mesa contractor. AZ ROC #361255."
    html = head(depth, title, desc, "https://ndconstructionaz.com/reviews/")
    html += header(depth, "reviews")
    html += f"""<main id="main">
<section class="hero hero--texture page-hero" aria-labelledby="hero-h">
  <div class="wrap hero-inner">
    {crumbs(depth, [("Reviews", "")])}
    <p class="eyebrow">Reviews</p>
    <h1 id="hero-h">Five-star reviews from Yelp.</h1>
    <p class="lede">These quotes are published as written, with the reviewer name, date and a link back to Yelp. We only feature five-star reviews we could verify.</p>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div data-reviews="reviews" data-src="../reviews.json"></div>
    <aside class="owner-pending" hidden data-owner-pending="reviews">
      <h2>Owner input needed</h2>
      <p>Yelp blocked automated access to the full review pages from the build environment. Please paste verbatim text, city and date for Denise H., Cory P., Skylor S., and the full untrimmed Dave W. and Sofie M. reviews if you want those added.</p>
    </aside>
  </div>
</section>
</main>
"""
    html += footer(depth)
    write(ROOT / "reviews" / "index.html", html)


def build_commercial():
    depth = 1
    title = "Commercial Projects | ND Construction Mesa, AZ"
    desc = "Commercial build-outs and repairs by ND Construction in Mesa and the East Valley, including bars and restaurants. AZ ROC #361255."
    html = head(depth, title, desc, "https://ndconstructionaz.com/commercial/")
    html += header(depth)
    html += f"""<main id="main">
<section class="hero hero--texture page-hero" aria-labelledby="hero-h">
  <div class="wrap hero-inner">
    {crumbs(depth, [("Commercial projects", "")])}
    <p class="eyebrow">Businesses</p>
    <h1 id="hero-h">Commercial build-outs and repairs.</h1>
    <p class="lede">ND Construction handles interior build-outs and repairs for businesses, including bars and restaurants, across the Valley.</p>
    <div class="btn-row"><a class="btn btn-primary" href="../request-estimate/?service=commercial">Request an Estimate</a></div>
  </div>
</section>
<section class="section">
  <div class="wrap prose">
    <p>The company Yelp profile describes small commercial build-outs, including a sushi bar in Old Town Scottsdale. Project photographs for that work are not published here until the owner approves them.</p>
    <aside class="pending-block" hidden data-owner-pending="commercial-photos">
      <h2>Owner input needed</h2>
      <p>Please approve commercial project photographs already in the company files, or confirm which existing gallery photos may be shown as commercial work. No commercial photos are currently tagged in the site portfolio.</p>
    </aside>
    <p>For a current commercial job, <a href="../request-estimate/?service=commercial">request an estimate</a> or call <a href="tel:+14805805168">(480) 580-5168</a>.</p>
  </div>
</section>
</main>
"""
    html += footer(depth)
    write(ROOT / "commercial" / "index.html", html)


def build_privacy():
    depth = 1
    title = "Privacy | ND Construction"
    desc = "How ND Construction uses estimate-request details, photos and lead-source information sent through ndconstructionaz.com."
    html = head(depth, title, desc, "https://ndconstructionaz.com/privacy/")
    html += header(depth)
    html += f"""<main id="main">
<section class="hero hero--texture page-hero" aria-labelledby="hero-h">
  <div class="wrap hero-inner">
    {crumbs(depth, [("Privacy", "")])}
    <p class="eyebrow">Privacy</p>
    <h1 id="hero-h">How estimate requests are handled.</h1>
  </div>
</section>
<section class="section">
  <div class="wrap prose">
    <p>When you send the estimate form, ND Construction receives your name, phone, email, project address or ZIP, service type, description, timeline, optional budget and any photos you attach. Those details are used to respond to your request.</p>
    <p>The form also records the page you sent it from and basic lead-source information such as UTM tags or the referring site. That tracking stays in your browser session and in the request itself. This site does not use advertising cookies or a paid analytics plan.</p>
    <p>Phase 1 delivery emails the request to ndconstructionaz@gmail.com through GForms, a free form-to-email service. Photos are sent as email attachments. GForms keeps submissions for 30 days, then deletes them.</p>
    <p>Questions: <a href="mailto:ndconstructionaz@gmail.com">ndconstructionaz@gmail.com</a> or <a href="tel:+14805805168">(480) 580-5168</a>.</p>
  </div>
</section>
</main>
"""
    html += footer(depth)
    write(ROOT / "privacy" / "index.html", html)


if __name__ == "__main__":
    build_services_hub()
    for slug, _, _ in SERVICES:
        build_service(slug)
    build_estimate()
    build_reviews()
    build_commercial()
    build_privacy()
