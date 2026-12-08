"""Builds the five pages into ../site and a one-file preview.
Edit the details below, then run:  python3 build.py
"""
import base64, json, pathlib, re
from html import escape
from urllib.parse import quote_plus

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"

NAME = "Phologa Security Service"
DOMAIN = "https://phologasecurity.co.za"
PHONE_SHOW, PHONE = "082 299 3224", "+27822993224"
WA = "https://wa.me/27822993224"
EMAIL = "info@phologasecurity.co.za"
# Required in security advertising (see README). Each appears in the footer once filled in.
PSIRA = ""           # PSIRA registration number
POSTAL = ""          # postal address
CONTACT_PERSON = ""  # named executive contact
YEAR = 2026

BRANCHES = [
    ("mankweng", "Mankweng, Polokwane",
     ["Stand No. 1282, R71 Road", "Moremadi Park, Mankweng", "Polokwane, Limpopo"],
     "1282 R71 Road, Moremadi Park, Mankweng, Polokwane"),
    ("johannesburg", "Johannesburg",
     ["66 Grace Street, Fairview", "Corner Commissioner and Grace", "Johannesburg, Gauteng"],
     "66 Grace Street, Fairview, Johannesburg"),
]

ICONS = {
    "guard": '<path d="M12 3l8 3v6c0 5-3.500 8-8 9-4.500-1-8-4-8-9V6z"/><path d="M8.500 12l2.500 2.500 4.500-5"/>',
    "building": '<path d="M4 21V5l8-2v18M12 9l8 2v10M2 21h20"/><path d="M7 8h2M7 12h2M7 16h2M15 14h2M15 18h2"/>',
    "patrol": '<circle cx="6" cy="18" r="2.500"/><circle cx="18" cy="6" r="2.500"/><path d="M8.500 18H15a3 3 0 000-6H9a3 3 0 010-6h6.500"/>',
    "vip": '<circle cx="12" cy="7" r="4"/><path d="M4 21c0-4.500 3.500-7 8-7s8 2.500 8 7M12 14l-1.500 3 1.500 3 1.500-3z"/>',
    "event": '<path d="M3 7h18v3a2 2 0 000 4v3H3v-3a2 2 0 000-4z"/><path d="M15 7v2M15 11v2M15 15v2"/>',
    "training": '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11.500V17c3.500 3 8.500 3 12 0v-5.500M22 9v6"/>',
    "phone": '<path d="M5 3h4l2 5-2.500 1.500a11 11 0 006 6L16 13l5 2v4a2 2 0 01-2 2A16 16 0 013 5a2 2 0 012-2z"/>',
    "chat": '<path d="M4 5h16v11H10l-5 4v-4H4z"/><path d="M8 9h8M8 12h5"/>',
    "mail": '<path d="M3 5h18v14H3z"/><path d="M3 6l9 7 9-7"/>',
}

def icon(name):
    return f'<svg class="icon" viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'

SERVICES = [
    ("guards", "guard", "Armed and unarmed guards",
     "Uniformed officers posted at your premises, armed or unarmed depending on the risk.",
     ["Gate and reception duty", "Day and night shifts", "Warehouses, yards and building sites"]),
    ("guarding", "building", "Business and residential guarding",
     "Access control and an on-site presence for shops, offices, complexes and homes.",
     ["Visitor and vehicle checks", "Shops and office buildings", "Homes, complexes and residences"]),
    ("patrols", "patrol", "Patrol services",
     "Officers who do rounds of your property to spot problems early and deter intruders.",
     ["Perimeter checks", "After-hours rounds", "Large or spread-out sites"]),
    ("vip", "vip", "VIP protection",
     "Close protection for executives, public figures and guests who need an escort.",
     ["Executives and officials", "Travel between venues", "Guests at public appearances"]),
    ("events", "event", "Event security",
     "Entry checks, crowd control and guarding for functions, shows and community gatherings.",
     ["Ticket and entry control", "Crowd management", "Stage, VIP area and parking cover"]),
    ("training", "training", "Security training",
     "Courses for people starting or advancing a career as a security officer.",
     ["Grade E, D and C", "Grade B", "Grade A"]),
]

COURSES = [
    ("Grade EDC", "R1950", "The entry grades, E, D and C. Start here if you are new to security work.",
     "Covers the basic duties of a security officer, such as access control and patrolling."),
    ("Grade B", "R1300", "The next step for officers who want to supervise.",
     "Supervisor-level training for leading a shift or a post."),
    ("Grade A", "R1350", "The most senior security officer grade.",
     "Training in managing officers and sites."),
]

NAV = [("index", "Home"), ("services", "Services"), ("training", "Training"),
       ("branches", "Branches"), ("contact", "Contact")]

def maps(q):
    return "https://www.google.com/maps/search/?api=1&query=" + quote_plus(q)

def header(active):
    current = ' aria-current="page"'
    links = "".join(f'<a href="{k}.html"{current if k == active else ""}>{v}</a>' for k, v in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap">
  <div><a href="tel:{PHONE}">{PHONE_SHOW}</a><a href="mailto:{EMAIL}">{EMAIL}</a></div>
  <div>Mankweng, Polokwane and Johannesburg</div>
</div></div>
<header class="header"><div class="wrap">
  <a class="brand" href="index.html"><img src="assets/logo.png" alt="" width="460" height="361"><span><b>Phologa</b><span>Security Service</span></span></a>
  <button class="menu" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
  <nav class="nav" id="nav" aria-label="Main">{links}<a class="btn" href="contact.html#quote">Request a quote</a></nav>
</div></header>'''

def footer():
    services = "".join(f'<li><a href="services.html#{s[0]}">{s[2]}</a></li>' for s in SERVICES)
    branches = "".join(f'<li><b>{b[1]}</b><br>{"<br>".join(b[2])}</li>' for b in BRANCHES)
    details = [("PSIRA registration", PSIRA), ("Postal address", POSTAL), ("Contact person", CONTACT_PERSON)]
    extra = "".join(f" {label}: {value}." for label, value in details if value)
    return f'''<footer class="footer"><div class="wrap">
  <div class="cols">
    <div><div class="plate"><img src="assets/logo.png" alt="{NAME}" width="460" height="361"></div></div>
    <div><h2>Services</h2><ul>{services}</ul></div>
    <div><h2>Branches</h2><ul>{branches}</ul></div>
    <div><h2>Contact</h2><ul><li><a href="tel:{PHONE}">{PHONE_SHOW}</a></li><li><a href="{WA}" target="_blank" rel="noopener">WhatsApp us</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li></ul></div>
  </div>
  <div class="legal">&copy; {YEAR} {NAME}.{extra}</div>
</div></footer>
<a class="btn float" href="{WA}" target="_blank" rel="noopener">{icon("chat")}WhatsApp us</a>
<div class="mobilebar"><a href="tel:{PHONE}">{icon("phone")}Call</a><a href="{WA}" target="_blank" rel="noopener">{icon("chat")}WhatsApp</a></div>'''

def cta(title, text):
    return f'''<section class="cta"><div class="wrap"><div><h2>{title}</h2><p>{text}</p></div>
<div class="actions"><a class="btn" href="contact.html#quote">Request a quote</a><a class="btn ghost" href="tel:{PHONE}">{icon("phone")}Call {PHONE_SHOW}</a></div></div></section>'''

def pagehead(title, text):
    return f'<section class="pagehead"><div class="wrap"><h1>{title}</h1><p>{text}</p></div></section>'

def strip():
    return f'''<div class="strip"><div class="wrap">
  <a href="tel:{PHONE}">{icon("phone")}<span><small>Call us</small><b>{PHONE_SHOW}</b></span></a>
  <a href="{WA}" target="_blank" rel="noopener">{icon("chat")}<span><small>WhatsApp</small><b>Send us a message</b></span></a>
  <a href="mailto:{EMAIL}">{icon("mail")}<span><small>Email</small><b>{EMAIL}</b></span></a>
</div></div>'''

def branch_cards():
    return '<div class="branches">' + "".join(f'''<div class="branch"><h3>{n} branch</h3>
<address>{"<br>".join(lines)}</address>
<a class="btn outline" href="{maps(q)}" target="_blank" rel="noopener">Get directions</a></div>''' for k, n, lines, q in BRANCHES) + "</div>"

def field(fid, label, kind="text", required=False, wide=False, options=None, param=None, auto=None):
    req = " required" if required else ""
    name = escape(label.replace(" (optional)", ""))
    if options:
        opts = '<option value="">Choose one</option>' + "".join(f"<option>{o}</option>" for o in options)
        dp = f' data-param="{param}"' if param else ""
        control = f'<select id="{fid}" name="{name}"{dp}{req}>{opts}</select>'
    elif kind == "textarea":
        control = f'<textarea id="{fid}" name="{name}" rows="4"{req}></textarea>'
    else:
        ac = f' autocomplete="{auto}"' if auto else ""
        control = f'<input id="{fid}" name="{name}" type="{kind}"{ac}{req}>'
    return f'<label class="field{" wide" if wide else ""}" for="{fid}">{label}{control}</label>'

def form(subject, fields):
    return f'''<form class="formbox" data-subject="{subject}" novalidate>
<div class="fields">{"".join(fields)}</div>
<div class="actions"><button class="btn" type="submit" value="whatsapp">{icon("chat")}Send on WhatsApp</button><button class="btn outline" type="submit" value="email">{icon("mail")}Send by email</button></div>
<p class="status" role="status"></p>
<p class="formnote">This opens your WhatsApp or email app with the message filled in. This website does not store your details.</p>
<noscript><p>Please call {PHONE_SHOW} or email {EMAIL}.</p></noscript>
</form>'''

def home():
    tiles = "".join(f'''<article class="service"><span class="badge">{icon(ic)}</span><h3>{t}</h3><p>{d}</p>
<a href="{"training.html" if k == "training" else "services.html#" + k}">{"See courses and fees" if k == "training" else "Read more"}</a></article>'''
                    for k, ic, t, d, _ in SERVICES)
    prices = "".join(f'<li><a href="training.html?grade={quote_plus(n)}#enrol"><span>{n}</span><b>{p}</b></a></li>' for n, p, *_ in COURSES)
    return f'''<section class="hero"><div class="wrap">
  <div><h1>Guarding for your home, business and events</h1>
  <p>{NAME} provides armed and unarmed guards, patrols, VIP protection and officer training in Mankweng, Polokwane and Johannesburg.</p>
  <div class="actions"><a class="btn light" href="contact.html#quote">Request a quote</a><a class="btn ghost" href="services.html">View our services</a></div></div>
  <div class="hex-photo"><img src="assets/officer.webp" alt="Smiling security officer holding a hand-held metal detector" width="608" height="772"></div>
</div></section>
{strip()}
<section class="section"><div class="wrap split">
  <div><h2>A security company based in Mankweng</h2>
  <p>We work from our office on the R71 at Moremadi Park, with a second branch in Fairview, Johannesburg.</p>
  <p>We protect people, premises and events, and we train people who want to work as security officers.</p>
  <div class="actions"><a class="btn outline" href="branches.html">Find a branch</a></div></div>
  <div class="framed">{"".join(f'<a href="{maps(q)}" target="_blank" rel="noopener"><b>{n}</b><span>{", ".join(lines[:2])}</span><em>Get directions</em></a>' for _, n, lines, q in BRANCHES)}</div>
</div></section>
<section class="section mist"><div class="wrap">
  <div class="head"><div><h2>Our services</h2><p>Tell us what needs protecting and we will suggest the right cover.</p></div><a class="btn" href="services.html">All services</a></div>
  <div class="services">{tiles}</div>
</div></section>
<section class="sectors" aria-label="Who we protect"><div class="wrap"><ul>
  <li><b>Homes</b><span>Houses, complexes and residences</span></li>
  <li><b>Businesses</b><span>Shops, offices and work sites</span></li>
  <li><b>Events</b><span>Functions, shows and gatherings</span></li>
  <li><b>VIPs</b><span>Executives, officials and guests</span></li>
</ul></div></section>
<section class="section forest"><div class="wrap split top">
  <div><h2>Why choose Phologa</h2><p>One local company for guarding your site and for training security officers.</p></div>
  <ul class="reasons">
    <li><h3>Cover that fits the risk</h3><p>Armed or unarmed officers, on a fixed post or on patrol.</p></li>
    <li><h3>Training in-house</h3><p>We run security officer courses from Grade E up to Grade A.</p></li>
    <li><h3>Two branches</h3><p>Mankweng in Limpopo and Fairview in Johannesburg.</p></li>
    <li><h3>Easy to reach</h3><p>Call, WhatsApp or email us and talk about your site.</p></li>
  </ul>
</div></section>
<section class="section"><div class="wrap">
  <h2>How to get guards on your site</h2>
  <ol class="steps">
    <li><h3>Tell us about the site</h3><p>Where it is, what needs protecting and which hours you need covered.</p></li>
    <li><h3>Agree the plan and price</h3><p>We discuss the number of officers, the type of cover and the cost.</p></li>
    <li><h3>Officers take up post</h3><p>Your guards start on the date we agree with you.</p></li>
  </ol>
</div></section>
<section class="section mist"><div class="wrap split">
  <div><h2>Security officer training</h2>
  <p>Accredited and professional courses. Register today and secure your future.</p>
  <div class="actions"><a class="btn" href="training.html#enrol">Enrol now</a><a class="btn outline" href="training.html">About the courses</a></div></div>
  <ul class="prices">{prices}</ul>
</div></section>
{cta("Need guards for your site or event?", "Send us the details and we will get back to you with a quote.")}'''

def services():
    rows = ""
    for k, ic, title, text, points in SERVICES:
        if k == "training":
            button = '<a class="btn" href="training.html">See courses and fees</a>'
        else:
            button = f'<a class="btn" href="contact.html?service={quote_plus(title)}#quote">Ask about this service</a>'
        rows += f'''<article class="detail" id="{k}"><span class="badge">{icon(ic)}</span>
<div><h2>{title}</h2><p>{text}</p></div>
<div><ul>{"".join(f"<li>{p}</li>" for p in points)}</ul><div class="actions">{button}</div></div></article>'''
    return (pagehead("Our services", "Guarding, patrols, close protection, event security and training.")
            + f'<section class="section"><div class="wrap">{rows}</div></section>'
            + cta("Not sure what you need?", "Describe the problem and we will suggest the cover that suits it."))

def training():
    cards = "".join(f'''<article class="course"><header><h3>{n}</h3><b>{p}</b></header>
<div><p><strong>{a}</strong></p><p>{b}</p><a class="btn" href="training.html?grade={quote_plus(n)}#enrol">Enrol for {n}</a></div></article>''' for n, p, a, b in COURSES)
    f = form("Training enrolment enquiry", [
        field("e-name", "Your name", required=True, auto="name"),
        field("e-phone", "Phone number", "tel", required=True, auto="tel"),
        field("e-grade", "Course", options=[c[0] for c in COURSES], required=True, param="grade"),
        field("e-branch", "Branch", options=[b[1] for b in BRANCHES], required=True),
        field("e-msg", "Your question (optional)", "textarea", wide=True),
    ])
    return (pagehead("Security officer training", "Accredited and professional courses. Register today and secure your future.")
            + f'''<section class="section"><div class="wrap"><h2>Courses and fees</h2><div class="courses">{cards}</div></div></section>
<section class="section mist" id="enrol"><div class="wrap split top">
<div><h2>Enrol or ask a question</h2>
<p>Send your details and the course you want. Ask us for the next start date, how long the course takes and what to bring.</p>
<p>To work as a security officer in South Africa you also need to be registered with PSIRA, the Private Security Industry Regulatory Authority.</p></div>
{f}</div></section>''')

def branches():
    return (pagehead("Our branches", "Visit us in Mankweng or Johannesburg, or call before you come.")
            + f'<section class="section mist"><div class="wrap">{branch_cards()}</div></section>'
            + cta("Is your site somewhere else?", "Call us to ask whether we can cover your area."))

def contact():
    f = form("Security quote request", [
        field("q-name", "Your name", required=True, auto="name"),
        field("q-phone", "Phone number", "tel", required=True, auto="tel"),
        field("q-service", "Service", options=[s[2] for s in SERVICES if s[0] != "training"] + ["Not sure yet"], required=True, param="service"),
        field("q-area", "Site area or town", required=True),
        field("q-msg", "What do you need protected? (optional)", "textarea", wide=True),
    ])
    return (pagehead("Contact us", "Call, WhatsApp or email, or send the quote request below.")
            + f'''<section class="section" id="quote"><div class="wrap split top">
<div><h2>Request a quote</h2><p>The more you tell us about the site and the hours, the more accurate the quote.</p>
<p><b>Phone</b><br><a href="tel:{PHONE}">{PHONE_SHOW}</a></p>
<p><b>WhatsApp</b><br><a href="{WA}" target="_blank" rel="noopener">Send us a message</a></p>
<p><b>Email</b><br><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
{f}</div></section>
<section class="section mist"><div class="wrap"><h2>Visit a branch</h2>{branch_cards()}</div></section>''')

PAGES = {
    "index": (home, f"{NAME} | Guards and security training in Polokwane and Johannesburg",
              "Armed and unarmed guards, patrols, VIP protection, event security and security officer training in Mankweng, Polokwane and Johannesburg."),
    "services": (services, f"Security services | {NAME}",
                 "Armed and unarmed guarding, business and residential security, patrols, VIP protection and event security."),
    "training": (training, f"Security officer training and fees | {NAME}",
                 "Grade EDC R1950, Grade B R1300, Grade A R1350. Enrol in Mankweng or Johannesburg."),
    "branches": (branches, f"Branches in Mankweng and Johannesburg | {NAME}",
                 "Find Phologa Security Service in Mankweng, Polokwane and Fairview, Johannesburg."),
    "contact": (contact, f"Contact and quote requests | {NAME}",
                f"Call {PHONE_SHOW}, WhatsApp or email {EMAIL} for a security quote."),
}

def document(key, body, title, desc):
    url = f"{DOMAIN}/" + ("" if key == "index" else f"{key}.html")
    ld = ""
    if key == "index":
        data = {"@context": "https://schema.org", "@type": "LocalBusiness", "name": NAME, "url": DOMAIN,
                "telephone": PHONE, "email": EMAIL, "image": f"{DOMAIN}/assets/logo.png",
                "address": {"@type": "PostalAddress", "streetAddress": "Stand No. 1282, R71 Road, Moremadi Park, Mankweng",
                            "addressLocality": "Polokwane", "addressRegion": "Limpopo", "addressCountry": "ZA"}}
        ld = f'<script type="application/ld+json">{json.dumps(data)}</script>'
    return f'''<!doctype html>
<html lang="en-ZA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}/assets/logo.png">
<meta name="theme-color" content="#08310f">
<link rel="icon" href="assets/favicon.png">
<link rel="stylesheet" href="assets/style.css">
{ld}
</head>
<body>
{header(key)}
<main id="main">
{body}
</main>
{footer()}
<script src="assets/main.js"></script>
</body>
</html>
'''

def data_uri(path, mime):
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()

def preview():
    """Everything in one HTML file, so it can be opened or sent without a server."""
    css = (SITE / "assets/style.css").read_text()
    for w in ("Regular", "Medium", "Bold"):
        css = css.replace(f"fonts/poppins-{w}.woff", data_uri(SITE / f"assets/fonts/poppins-{w}.woff", "font/woff"))
    js = (SITE / "assets/main.js").read_text()
    pages = "".join(f'<div class="page" data-page="{k}">{v[0]()}</div>' for k, v in PAGES.items())
    html = header("index") + f'<main id="main">{pages}</main>' + footer()

    def route(m):
        page, query, anchor = m.group(1), m.group(2) or "", m.group(3) or ""
        return f'href="#/{page}/{anchor[1:]}{query}"'
    html = re.sub(r'href="(index|services|training|branches|contact)\.html(\?[^"#]*)?(#[^"]*)?"', route, html)
    html = html.replace('href="#main"', 'href="#/index/main"')
    for name, mime in (("logo.png", "image/png"), ("officer.webp", "image/webp")):
        html = html.replace(f'src="assets/{name}"', f'src="{data_uri(SITE / "assets" / name, mime)}"')
    router = '''
function show(){
  var parts=(location.hash.slice(2)||"index").split("?");
  var seg=parts[0].split("/"), page=seg[0]||"index", anchor=seg[1];
  var el=document.querySelector('[data-page="'+page+'"]'); if(!el)return;
  document.querySelectorAll(".page").forEach(function(p){p.hidden=p!==el});
  document.querySelectorAll(".nav a:not(.btn)").forEach(function(a){
    if(a.getAttribute("href")==="#/"+page+"/")a.setAttribute("aria-current","page");else a.removeAttribute("aria-current")});
  new URLSearchParams(parts[1]||"").forEach(function(v,k){var s=el.querySelector('select[data-param="'+k+'"]');if(s)s.value=v});
  var target=anchor&&document.getElementById(anchor);
  if(target)target.scrollIntoView({behavior:"instant"});else window.scrollTo({top:0,behavior:"instant"});
}
addEventListener("hashchange",show);show();'''
    (ROOT / "phologa-preview.html").write_text(
        f'<!doctype html><html lang="en-ZA"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<title>{NAME}</title><style>{css}</style></head><body>{html}<script>{js}{router}</script></body></html>')

for key, (fn, title, desc) in PAGES.items():
    (SITE / f"{key}.html").write_text(document(key, fn(), title, desc))
(SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
(SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{DOMAIN}/{'' if k == 'index' else k + '.html'}</loc></url>\n" for k in PAGES) + "</urlset>\n")
preview()
print("built", ", ".join(PAGES))
