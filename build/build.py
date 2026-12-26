#!/usr/bin/env python3
"""Static site generator for nortongm.com (NGM Holdings Inc).

Run: python3 build/build.py  ->  writes the finished site to site/
"""
import html
import pathlib
import shutil
import datetime

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "site"
STATIC = ROOT / "build" / "static"

DOMAIN = "https://nortongm.com"
COMPANY = "NGM Holdings Inc"
# Contact form: submissions are delivered to affiliates@nortongm.com via Web3Forms.
FORM_ACTION = "https://api.web3forms.com/submit"
FORM_KEY = "3af918a9-3cda-42aa-87e7-c849261ef058"  # Web3Forms public access key (affiliates@nortongm.com)
ADDRESS_LINES = ["Casa 3, Villa Pedasía", "Pedasí, Los Santos", "Republic of Panama"]
YEAR = datetime.date.today().year

NAV = [
    ("/", "Home"),
    ("/about/", "About"),
    ("/portfolio/", "Portfolio"),
    ("/partners/", "Partners"),
    ("/contact/", "Contact"),
]

PORTFOLIO = [
    {
        "group": "Real estate",
        "name": "Panama Properties",
        "url": "https://panama-properties.com/",
        "domain": "panama-properties.com",
        "text": "A licensed Panamanian real estate brokerage (licence 0936) that represents buyers "
                "across Panama, from Panama City and the Pacific coast to Boquete and Bocas del Toro, "
                "and markets sellers' properties to an international audience.",
    },
    {
        "group": "Real estate",
        "name": "Panama Capital Partners",
        "url": "https://panamacapitalpartners.com/",
        "domain": "panamacapitalpartners.com",
        "text": "The company's real estate investment and development arm, focused on "
                "property projects in Panama.",
    },
    {
        "group": "Home finishes",
        "name": "Azuero Interiors",
        "url": "https://azuerointeriors.com/",
        "domain": "azuerointeriors.com",
        "text": "Tile, natural stone, bathrooms, kitchens and doors for homes on Panama's Azuero "
                "Peninsula. The region's ITALGRES distributor, with a showroom in Pedasí.",
    },
    {
        "group": "Moving abroad",
        "name": "Panama Expat Life",
        "url": "https://panamaexpatlife.com/",
        "domain": "panamaexpatlife.com",
        "text": "A practical guide to relocating to Panama: residency, healthcare, banking, "
                "shipping and choosing where to live.",
    },
    {
        "group": "Moving abroad",
        "name": "Paraguay Expat Life",
        "url": "https://paraguayexpatlife.com/",
        "domain": "paraguayexpatlife.com",
        "text": "Residency, the cédula, cost of living, healthcare and banking for people "
                "moving to Paraguay, explained step by step.",
    },
    {
        "group": "Travel",
        "name": "Panama Visitor Guide",
        "url": "https://panamavisitorguide.com/",
        "domain": "panamavisitorguide.com",
        "text": "A locally checked travel guide to Panama for visitors: the canal, the islands, "
                "the highlands, getting around and where to stay.",
    },
    {
        "group": "Travel",
        "name": "Okinawa Island Guide",
        "url": "https://okinawaislandguide.com/",
        "domain": "okinawaislandguide.com",
        "text": "Planning help for Okinawa and its islands: beaches, Ryukyu history and culture, "
                "car rental and getting around.",
    },
    {
        "group": "Travel",
        "name": "Hokkaido Visitor Guide",
        "url": "https://hokkaidovisitorguide.com/",
        "domain": "hokkaidovisitorguide.com",
        "text": "Planning help for Japan's northern island in every season: Sapporo, the "
                "countryside, getting around and where to stay.",
    },
    {
        "group": "Travel",
        "name": "Kyushu Visitor Guide",
        "url": "https://kyushuvisitorguide.com/",
        "domain": "kyushuvisitorguide.com",
        "text": "Fukuoka, Nagasaki, onsen towns and volcanoes, with JR Kyushu Rail Pass advice "
                "and itineraries checked against official sources.",
    },
]


def esc(s):
    return html.escape(s, quote=True)


def card(p):
    return f"""<article class="card">
  <p class="tag">{esc(p['group'])}</p>
  <h3><a href="{p['url']}" rel="noopener" target="_blank">{esc(p['name'])}</a></h3>
  <p>{esc(p['text'])}</p>
  <p class="domain"><a href="{p['url']}" rel="noopener" target="_blank">{esc(p['domain'])} &#8599;</a></p>
</article>"""


def portfolio_grid(items):
    return '<div class="grid">\n' + "\n".join(card(p) for p in items) + "\n</div>"


ADDRESS_HTML = "<br>".join(esc(l) for l in ADDRESS_LINES)

ORG_JSONLD = f"""<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"Organization","name":"{COMPANY}","url":"{DOMAIN}/",
"logo":"{DOMAIN}/logo.svg",
"address":{{"@type":"PostalAddress","streetAddress":"Casa 3, Villa Pedasía","addressLocality":"Pedasí",
"addressRegion":"Los Santos","addressCountry":"PA"}},
"subOrganization":[{",".join('{"@type":"Organization","name":"%s","url":"%s"}' % (p['name'], p['url']) for p in PORTFOLIO)}]}}
</script>"""

PAGES = []


def page(path, title, description, h1, body, kicker="", hero=False):
    PAGES.append(dict(path=path, title=title, description=description, h1=h1,
                      body=body, kicker=kicker, hero=hero))


# ---------------------------------------------------------------- Home
page(
    "/",
    "NGM Holdings Inc | Real estate and digital publishing, Panama",
    "NGM Holdings Inc is a Panama-based company that owns and operates a licensed real estate "
    "brokerage and a portfolio of travel and relocation websites.",
    "Real estate and digital publishing, built for the long term",
    f"""
<section class="band">
  <div class="wrap two">
    <div>
      <h2>Who we are</h2>
      <p>{COMPANY} is a privately held company based in Panama. We own and operate
      Panama Properties, a licensed real estate brokerage, Panama Capital Partners, our
      real estate investment and development arm, Azuero Interiors, a distributor of tile
      and home finishes, and a growing group of
      independent travel and relocation guides read by people planning trips and moves
      to Panama, Paraguay and Japan.</p>
      <p>We build our businesses to keep, not to sell. Every site in the portfolio is
      owned and run directly by the company, and its content is checked against
      official sources and updated as rules and prices change.</p>
      <p><a class="more" href="/about/">More about the company &rarr;</a></p>
    </div>
    <dl class="facts">
      <div><dt>Headquarters</dt><dd>Pedasí, Los Santos, Panama</dd></div>
      <div><dt>Activities</dt><dd>Real estate brokerage and development, home finishes, digital publishing</dd></div>
      <div><dt>Brands</dt><dd>{len(PORTFOLIO)} operating brands</dd></div>
      <div><dt>Markets</dt><dd>Panama, Paraguay, Japan</dd></div>
    </dl>
  </div>
</section>

<section class="band alt">
  <div class="wrap">
    <h2>Our portfolio</h2>
    <p class="intro">The businesses and websites owned and operated by {COMPANY}.</p>
    {portfolio_grid(PORTFOLIO)}
  </div>
</section>

<section class="band">
  <div class="wrap cta">
    <div>
      <h2>Working with us</h2>
      <p>We work with travel, relocation and financial-services brands whose products are
      genuinely useful to our readers. Partnership and business enquiries are welcome.</p>
    </div>
    <p><a class="button" href="/partners/">Partner with NGM</a></p>
  </div>
</section>
""",
    kicker="NGM Holdings Inc",
    hero=True,
)

# ---------------------------------------------------------------- About
page(
    "/about/",
    "About NGM Holdings Inc",
    "About NGM Holdings Inc: a Panama-based holding company for a licensed real estate "
    "brokerage and a portfolio of travel and relocation websites.",
    "About the company",
    f"""
<section class="band">
  <div class="wrap narrow prose">
    <p class="lead">{COMPANY} is a privately held company based in Pedasí, on Panama's
    Azuero Peninsula. It owns and operates businesses in three areas: real estate, home
    finishes and digital publishing.</p>

    <h2>Real estate</h2>
    <p>Through <a href="https://panama-properties.com/" rel="noopener" target="_blank">Panama Properties</a>,
    the company runs a licensed Panamanian real estate brokerage (licence 0936). Panama
    Properties represents buyers across the country and markets sellers' properties to
    buyers in North America and beyond.</p>
    <p>Through <a href="https://panamacapitalpartners.com/" rel="noopener" target="_blank">Panama Capital Partners</a>,
    the company invests in and develops real estate projects in Panama.</p>

    <h2>Home finishes</h2>
    <p>Through <a href="https://azuerointeriors.com/" rel="noopener" target="_blank">Azuero Interiors</a>,
    the company distributes ITALGRES tile, stone, bathroom, kitchen and door products in Pedasí and
    across the Azuero Peninsula.</p>

    <h2>Digital publishing</h2>
    <p>The company publishes independent guides for people travelling to or moving to
    Panama, Paraguay and Japan. The sites are written to answer real planning questions:
    what things cost, how the rules work and how to get from one place to another. Facts
    are checked against official sources and dated, and pages are updated when things change.</p>
    <p>The guides are free to read. They earn revenue through affiliate partnerships with
    travel and relocation brands, and each site says so clearly on every page.</p>

    <h2>How we work</h2>
    <ul>
      <li><strong>Long-term ownership.</strong> We build sites and businesses to hold and grow, not to sell.</li>
      <li><strong>Reader first.</strong> We recommend products only where they genuinely help, and we never publish investment or cryptocurrency promotions.</li>
      <li><strong>Accuracy.</strong> Prices, timetables and rules are checked against official sources and dated on the page.</li>
      <li><strong>Transparency.</strong> Affiliate relationships are disclosed on every site.</li>
    </ul>

    <h2>Leadership</h2>
    <p>The company is directed by Ken Norton, who has more than 25 years of experience
    in business and investing and has lived in Panama since 2021.</p>

    <h2>Company details</h2>
    <dl class="details">
      <div><dt>Legal name</dt><dd>{COMPANY}</dd></div>
      <div><dt>Registered address</dt><dd>{ADDRESS_HTML}</dd></div>
      <div><dt>Contact</dt><dd><a href="/contact/">Contact form</a></dd></div>
      <div><dt>Website</dt><dd>nortongm.com</dd></div>
    </dl>
  </div>
</section>
""",
    kicker="About",
)

# ---------------------------------------------------------------- Portfolio
groups = []
for g in dict.fromkeys(p["group"] for p in PORTFOLIO):
    items = [p for p in PORTFOLIO if p["group"] == g]
    groups.append(f'<h2>{esc(g)}</h2>\n{portfolio_grid(items)}')

page(
    "/portfolio/",
    "Portfolio | NGM Holdings Inc",
    "The businesses and websites owned and operated by NGM Holdings Inc: Panama Properties, "
    "Azuero Interiors and travel and relocation guides for Panama, Paraguay and Japan.",
    "Our portfolio",
    f"""
<section class="band">
  <div class="wrap">
    <p class="intro">Every brand below is owned and operated directly by {COMPANY}.</p>
    {chr(10).join(groups)}
  </div>
</section>
""",
    kicker="Portfolio",
)

# ---------------------------------------------------------------- Partners
page(
    "/partners/",
    "Partner with NGM Holdings Inc",
    "Partnership information for brands and affiliate programmes: NGM Holdings Inc publishes "
    "travel and relocation guides for Panama, Paraguay and Japan.",
    "Partner with us",
    f"""
<section class="band">
  <div class="wrap narrow prose">
    <p class="lead">Our guides reach people at the moment they are planning a trip or a move:
    booking flights and tours, renting cars, arranging insurance, sending money abroad and
    setting up a new life in another country.</p>

    <h2>Who reads our sites</h2>
    <ul>
      <li>Travellers planning trips to Panama, Okinawa, Hokkaido and Kyushu</li>
      <li>People relocating to Panama and Paraguay, including retirees and remote workers</li>
      <li>Buyers looking for property in Panama</li>
    </ul>

    <h2>What we look for in a partner</h2>
    <ul>
      <li>Products and services that genuinely solve a reader's planning problem, such as
      tours, transfers, car rental, accommodation, eSIMs, travel and health insurance,
      money transfer and international moving</li>
      <li>Clear pricing and good customer service, because our readers trust our recommendations</li>
      <li>Trackable affiliate or referral programmes, direct or through a network</li>
    </ul>
    <p>We do not accept investment or cryptocurrency promotions, and we do not
    sell links that pass search ranking credit. Sponsored and affiliate links are marked
    accordingly.</p>

    <h2>Get in touch</h2>
    <p>For affiliate programmes and partnership enquiries, send us your programme details
    and the site or sites you have in mind through our <a href="/contact/">contact form</a>.</p>
    <p><a class="button" href="/contact/">Send a partnership enquiry</a></p>
  </div>
</section>
""",
    kicker="Partners",
)

# ---------------------------------------------------------------- Contact
page(
    "/contact/",
    "Contact NGM Holdings Inc",
    "Contact NGM Holdings Inc about affiliate programmes, partnerships and business enquiries.",
    "Contact",
    f"""
<section class="band">
  <div class="wrap two">
    <div>
      <p class="lead">For affiliate programmes, partnerships and other business enquiries,
      send us a message and we will get back to you by email.</p>
      <form class="form" action="{FORM_ACTION}" method="POST">
        <input type="hidden" name="access_key" value="{FORM_KEY}">
        <input type="hidden" name="subject" value="New enquiry from nortongm.com">
        <input type="hidden" name="from_name" value="nortongm.com contact form">
        <input type="hidden" name="redirect" value="{DOMAIN}/thank-you/">
        <input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
        <div class="row">
          <label>Your name<input type="text" name="name" required autocomplete="name"></label>
          <label>Email<input type="email" name="email" required autocomplete="email"></label>
        </div>
        <div class="row">
          <label>Company<input type="text" name="company" autocomplete="organization"></label>
          <label>Website<input type="url" name="website" placeholder="https://"></label>
        </div>
        <label>Enquiry type
          <select name="enquiry_type" required>
            <option value="">Choose one</option>
            <option>Affiliate programme</option>
            <option>Partnership or sponsorship</option>
            <option>Other business enquiry</option>
          </select>
        </label>
        <label>Message<textarea name="message" rows="6" required></textarea></label>
        <p><button class="button" type="submit">Send message</button></p>
        <p class="note">By sending this form you agree to our <a href="/privacy/">privacy policy</a>.</p>
      </form>
      <p class="note">Looking to buy or sell property in Panama? Contact
      <a href="https://panama-properties.com/" rel="noopener" target="_blank">Panama Properties</a>
      directly. For questions about a guide's content, use the contact details on that site.</p>
    </div>
    <dl class="details">
      <div><dt>Company</dt><dd>{COMPANY}</dd></div>
      <div><dt>Registered address</dt><dd>{ADDRESS_HTML}</dd></div>
    </dl>
  </div>
</section>
""",
    kicker="Contact",
)

page(
    "/thank-you/",
    "Message sent | NGM Holdings Inc",
    "Thank you for contacting NGM Holdings Inc.",
    "Thank you",
    """
<section class="band">
  <div class="wrap narrow prose">
    <p class="lead">Your message has been sent. We will reply by email.</p>
    <p><a href="/">Back to the home page</a></p>
  </div>
</section>
""",
    kicker="Message sent",
)

# ---------------------------------------------------------------- Privacy
page(
    "/privacy/",
    "Privacy policy | NGM Holdings Inc",
    "Privacy policy for nortongm.com, the corporate website of NGM Holdings Inc.",
    "Privacy policy",
    f"""
<section class="band">
  <div class="wrap narrow prose">
    <p class="small">Last updated: 30 November 2026</p>
    <p>This policy covers nortongm.com, the corporate website of {COMPANY}. Each website in our
    portfolio has its own privacy policy, which applies when you use that site.</p>
    <h2>Information we collect</h2>
    <p>This website does not use accounts, advertising or tracking cookies. If you send us a
    message through our contact form, we receive your name, email address, company and website
    (if given) and your message. We use this only to reply to you and handle your enquiry.</p>
    <p>Contact form messages are delivered to us by Web3Forms, which processes them on our
    behalf. See <a href="https://web3forms.com/privacy" rel="noopener" target="_blank">Web3Forms' privacy policy</a>.</p>
    <p>Our hosting provider, Cloudflare, processes basic technical data (such as IP addresses)
    to deliver the site securely and protect it from abuse. See
    <a href="https://www.cloudflare.com/privacypolicy/" rel="noopener" target="_blank">Cloudflare's privacy policy</a>.</p>
    <h2>Sharing</h2>
    <p>We do not sell or rent personal information. We share it only where required by law
    or with service providers who help us run our business.</p>
    <h2>Your rights</h2>
    <p>You can ask us to see, correct or delete the personal information we hold about you by
    contacting us through our <a href="/contact/">contact form</a>.</p>
    <h2>Changes</h2>
    <p>We may update this policy from time to time. The date at the top shows when it last changed.</p>
  </div>
</section>
""",
    kicker="Legal",
)

# ---------------------------------------------------------------- Terms
page(
    "/terms/",
    "Terms of use | NGM Holdings Inc",
    "Terms of use for nortongm.com, the corporate website of NGM Holdings Inc.",
    "Terms of use",
    f"""
<section class="band">
  <div class="wrap narrow prose">
    <p class="small">Last updated: 30 November 2026</p>
    <p>By using nortongm.com you agree to these terms. Each website in our portfolio has its
    own terms, which apply when you use that site.</p>
    <h2>Content</h2>
    <p>The information on this site describes {COMPANY} and its businesses. It is provided for
    general information only and is not legal, tax, financial or investment advice.</p>
    <h2>Intellectual property</h2>
    <p>The names, logos and content of {COMPANY} and its brands belong to the company. Please do
    not reuse them without written permission.</p>
    <h2>Links</h2>
    <p>This site links to websites we own and to third-party sites. We are not responsible for
    the content or practices of third-party sites.</p>
    <h2>Liability</h2>
    <p>To the extent permitted by law, {COMPANY} is not liable for any loss arising from use of
    this site.</p>
    <h2>Governing law</h2>
    <p>These terms are governed by the laws of the Republic of Panama.</p>
    <h2>Contact</h2>
    <p>Questions about these terms: please use our <a href="/contact/">contact form</a>.</p>
  </div>
</section>
""",
    kicker="Legal",
)


# ---------------------------------------------------------------- Template
def render(p):
    nav = "\n".join(
        f'<a href="{h}"{" aria-current=\"page\"" if h == p["path"] else ""}>{esc(t)}</a>'
        for h, t in NAV
    )
    canonical = DOMAIN + p["path"]
    if p["hero"]:
        top = f"""<header class="hero">
  <div class="wrap">
    <p class="kicker">{esc(p['kicker'])}</p>
    <h1>{esc(p['h1'])}</h1>
    <p class="sub">A Panama-based company that owns and operates a licensed real estate brokerage
    and a portfolio of travel and relocation guides.</p>
    <p><a class="button light" href="/portfolio/">View our portfolio</a>
    <a class="button ghost" href="/contact/">Contact us</a></p>
  </div>
</header>"""
    else:
        top = f"""<header class="pagehead">
  <div class="wrap">
    <p class="kicker">{esc(p['kicker'])}</p>
    <h1>{esc(p['h1'])}</h1>
  </div>
</header>"""
    jsonld = ORG_JSONLD if p["path"] == "/" else ""
    return f"""<!doctype html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(p['title'])}</title>
<meta name="description" content="{esc(p['description'])}">
<link rel="canonical" href="{canonical}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(p['title'])}">
<meta property="og:description" content="{esc(p['description'])}">
<meta property="og:url" content="{canonical}">
<meta property="og:site_name" content="{COMPANY}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css">
{jsonld}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="topbar">
  <div class="wrap bar">
    <a class="brand" href="/" aria-label="{COMPANY} home">
      <img src="/logo.svg" alt="" width="40" height="40">
      <span><b>NGM</b> Holdings Inc</span>
    </a>
    <nav aria-label="Main">
{nav}
    </nav>
  </div>
</div>
{top}
<main id="main">
{p['body']}
</main>
<footer class="foot">
  <div class="wrap footgrid">
    <div>
      <p class="brand small"><img src="/logo.svg" alt="" width="32" height="32"><span><b>NGM</b> Holdings Inc</span></p>
      <p>{ADDRESS_HTML}</p>
      <p><a href="/contact/">Contact us</a></p>
    </div>
    <div>
      <p class="fh">Company</p>
      <p><a href="/about/">About</a><br><a href="/portfolio/">Portfolio</a><br><a href="/partners/">Partners</a><br><a href="/contact/">Contact</a></p>
    </div>
    <div>
      <p class="fh">Our brands</p>
      <p>{'<br>'.join(f'<a href="{x["url"]}" rel="noopener" target="_blank">{esc(x["name"])}</a>' for x in PORTFOLIO)}</p>
    </div>
  </div>
  <div class="wrap legal">
    <p>&copy; {YEAR} {COMPANY}. All rights reserved.</p>
    <p><a href="/privacy/">Privacy</a> &middot; <a href="/terms/">Terms</a></p>
  </div>
</footer>
</body>
</html>
"""


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    for f in STATIC.iterdir():
        shutil.copy(f, OUT / f.name)
    for p in PAGES:
        target = OUT / p["path"].lstrip("/") / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(render(p), encoding="utf-8")
    # 404
    nf = dict(path="/404", title="Page not found | NGM Holdings Inc",
              description="Page not found.", h1="Page not found", kicker="404", hero=False,
              body='<section class="band"><div class="wrap narrow prose"><p>That page does not exist. '
                   '<a href="/">Go to the home page</a>.</p></div></section>')
    (OUT / "404.html").write_text(render(nf), encoding="utf-8")
    today = datetime.date.today().isoformat()
    urls = "\n".join(f"  <url><loc>{DOMAIN}{p['path']}</loc><lastmod>{today}</lastmod></url>" for p in PAGES if p["path"] != "/thank-you/")
    (OUT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n')
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
    print(f"Built {len(PAGES)} pages into {OUT}")


if __name__ == "__main__":
    main()
