#!/usr/bin/env python3
"""Builds the Fairfield County concept previews from per-business data.

Every fact below was read on the business's own website on 2026-12-03
(see no-website-leads/leads.md). Nothing is invented: when a fact wasn't
found it goes in `missing` and is left off the page instead of guessed.
"""
import html
import pathlib
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUTHOR = "Isaac Duah-Acheampong"
HF = "https://d8j0ntlcm91z4.cloudfront.net/user_3EeX2Tx9cVg2URO3QfdOMI072AG/"
GEN = {  # Higgsfield images, prompted with no people, no text, no logos
    "cleaners": HF + "hf_20261203_141249_b5d93e49-9fb2-4948-ba88-c0b3c30ff2c9.png",
    "salon": HF + "hf_20261203_141251_dadb1020-35da-40b6-91d4-e876b7be68fb.png",
    "garage": HF + "hf_20261203_141251_958e1ec5-c059-40c4-b401-d0b891f83c69.png",
    "boiler": HF + "hf_20261203_141251_58460467-2a50-474a-a1a7-88994fc368c7.png",
}

# Theme tokens: display font, body font, background, ink, muted ink, accent,
# accent ink (text on accent), surface, radius.
FONTS = {
    "geist": ("Geist", "Geist-Variable.woff2", "100 900"),
    "onest": ("Onest", "onest.woff2", "100 900"),
    "bricolage": ("Bricolage Grotesque", "bricolage.woff2", "200 800"),
    "schibsted": ("Schibsted Grotesk", "schibsted.woff2", "400 900"),
    "redhat": ("Red Hat Display", "redhat.woff2", "300 900"),
    "archivo": ("Archivo", "archivo-wdth.woff2", "100 900"),
    "barlowc": ("Barlow Condensed", "barlow-condensed-700.woff2", "700"),
    "bigsh": ("Big Shoulders Display", "big-shoulders-display-latin-800-normal.woff2", "800"),
    "lexend": ("Lexend", "lexend-600.woff2", "600"),
    "instrument": ("Instrument Sans", "instrument-sans-latin-600-normal.woff2", "600"),
}

B = [
    dict(
        slug="marios-dry-cleaners-stamford",
        name="Mario's Professional Dry Cleaning & Laundry",
        short="Mario's",
        logo=None,
        kind="Dry cleaning & laundry",
        town="Stamford, CT",
        headline="Dry cleaning and laundry on Summer Street.",
        sub="In-store same-day service, plus pickup and delivery for homes and businesses around Stamford.",
        phone="203-388-8532",
        address="2802 Summer Street, Stamford, CT",
        hours=None,
        hero=GEN["cleaners"], hero_alt="Pressed shirts on hangers (illustrative image)",
        services=[
            ("Same-day service", "Bring it in by 10am for same-day service."),
            ("Residential pickup & delivery", "Pickup and delivery to your home."),
            ("Commercial pickup & delivery", "Service for businesses."),
            ("Recycling", "Mario's lists recycling among its services."),
        ],
        area="Stamford, Greenwich, Darien and New Canaan",
        facts=[
            "“Voted #1 in Fairfield County for Quality and Value” by the Quality Cleaning Council, as stated on the current site.",
            "Over 50 years of combined experience, as stated on the current site.",
        ],
        contact_note="Send a message through the contact form and Mario will get back to you.",
        theme=dict(d="bricolage", b="onest", bg="#f4f7fb", ink="#10223a", mute="#4a5b72", acc="#1f5fbf", acc_ink="#ffffff", surf="#ffffff", r="14px"),
        missing=["Opening hours", "Prices or rate sheet (the rates page did not load)", "Usable photos over https (the site's photos are http only, so a generated image is used)", "Logo over https (plain text name used)"],
    ),
    dict(
        slug="robert-christie-salon",
        name="Robert Christie Salon",
        short="Robert Christie",
        logo=None,
        kind="Hair salon",
        town="Fairfield, CT",
        headline="Let us help you shine.",
        sub="A full service hair salon on Post Road in Fairfield, specializing in original hair designs, multi-dimensional coloring and hair re-texturizing.",
        phone="203-255-6668",
        address="113 Post Rd, Fairfield, CT 06824",
        hours=None,
        hero=GEN["salon"], hero_alt="Empty salon chair and mirror (illustrative image)",
        services=[
            ("Hair design", "Original hair designs."),
            ("Coloring", "Multi-dimensional coloring."),
            ("Hair treatments", "Including hair re-texturizing."),
        ],
        area=None,
        facts=[],
        contact_note="Call the salon to ask about an appointment.",
        theme=dict(d="schibsted", b="schibsted", bg="#f3f1f4", ink="#1d1a22", mute="#5b5563", acc="#7a2e57", acc_ink="#ffffff", surf="#ffffff", r="2px"),
        missing=["Opening hours", "Online booking link", "Service list details and prices (service pages show only headings)", "Salon photos (the shared image is a GoDaddy stock photo, so a generated image is used)", "Logo (plain text name used)"],
    ),
    dict(
        slug="crescent-cleaners",
        name="Crescent Cleaners",
        short="Crescent",
        logo=None,
        kind="Dry cleaning, laundry & tailoring",
        town="Stamford, CT",
        headline="Cleaning, tailoring and free pickup, from Crescent Street.",
        sub="A full range of dry cleaning and laundry services, eco-friendly SystemK4 dry cleaning and in-house tailoring.",
        phone=None,
        address="67 Crescent St, Stamford, CT",
        hours=[("Tailoring drop-off", "Mon–Fri 7:30am–4pm, Sat 9am–3pm")],
        hero="https://crescentdrycleaners.com/images/building.jpg", hero_alt="Crescent Cleaners storefront",
        gallery=[
            ("https://crescentdrycleaners.com/images/tailor.jpg", "Tailoring at Crescent Cleaners"),
            ("https://crescentdrycleaners.com/images/delivery.jpg", "Crescent Cleaners pickup and delivery"),
            ("https://crescentdrycleaners.com/images/wedding-gown.jpg", "Wedding gown cleaning"),
        ],
        services=[
            ("Dry cleaning", "Including eco-friendly SystemK4 dry cleaning."),
            ("Laundered shirts", "Shirts laundered and finished."),
            ("Wash & fold", "Everyday laundry."),
            ("Linens & household items", "Table linens and household pieces."),
            ("Leather, suede, Uggs & fur", "Specialty garment care."),
            ("Wedding gowns", "Cleaning and preservation."),
            ("Tailoring", "Fittings with Tony the Tailor: 203-856-5228."),
            ("24-hour drop box & VIP bags", "Drop off any time."),
        ],
        area="Free pickup and delivery in Greenwich, Stamford, Darien, New Canaan, Westport and Weston",
        facts=[],
        form_url="https://crescentdrycleaners.com/index.htm#map",
        contact_note="Use the form on Crescent's site to sign up for pickup and delivery, or to send a comment or question.",
        theme=dict(d="redhat", b="redhat", bg="#f2f6f4", ink="#0f2a24", mute="#4b625c", acc="#1d7a5f", acc_ink="#ffffff", surf="#ffffff", r="12px"),
        missing=["Main store phone number (only the tailor's number, 203-856-5228, was seen)", "Store opening hours (only tailoring drop-off hours were seen)", "Prices"],
    ),
    dict(
        slug="bridge-auto-care",
        name="Bridge Auto Care, LLC",
        short="Bridge Auto Care",
        logo=None,
        kind="Auto repair",
        town="Westport, CT",
        headline="Foreign and domestic auto repair on Riverside Avenue.",
        sub="Family-owned since 2010 and formerly East Avenue Automotive. ASE certified, and a NAPA AutoCare Center.",
        phone="203-642-3388",
        phone2="203-349-5858",
        address="558 Riverside Ave, Westport, CT 06880",
        hours=[("Mon–Fri", "8am–5pm"), ("Saturday", "9am–2pm"), ("Sunday", "Closed")],
        hero=GEN["garage"], hero_alt="Car on a lift in a repair bay (illustrative image)",
        services=[
            ("Foreign & domestic repair", "Service for foreign and domestic vehicles."),
            ("ASE certified", "As stated on the current site."),
            ("NAPA AutoCare Center", "As stated on the current site."),
        ],
        area=None,
        facts=["Family-owned since 2010.", "Formerly East Avenue Automotive; now Bridge Auto Care at 558 Riverside Ave, Westport."],
        contact_note="Call either number, or send a message through the contact page.",
        theme=dict(d="barlowc", b="archivo", bg="#f1f2f0", ink="#16181a", mute="#54595e", acc="#c2410c", acc_ink="#ffffff", surf="#ffffff", r="4px"),
        missing=["A detailed service list (only foreign/domestic repair, ASE and NAPA were seen)", "Shop photos (a generated image is used)", "Logo with the current name (plain text name used)"],
    ),
    dict(
        slug="fairconn-plumbing-and-heating",
        name="FAIRCONN Plumbing and Heating LLC",
        short="FAIRCONN",
        logo="https://le-cdn.hibuwebsites.com/8d7432b83fd3472da357a60f5de8c210/dms3rep/multi/opt/logo-fairconn-plumbing-and-heating-291w.png",
        kind="Plumbing & heating",
        town="Stamford, CT",
        headline="24/7 plumbing and heating for Southern Fairfield County and Westchester.",
        sub="Free estimates within 24 hours, no overtime fees and a one-year labor warranty, led by a master plumber.",
        phone="203-428-1748",
        phone2="914-727-7347",
        email="service@fairconn.com",
        address="96 Culloden Rd, Stamford, CT 06902",
        hours=[("Emergency service", "24/7")],
        hero=GEN["boiler"], hero_alt="Tankless water heater and pipes (illustrative image)",
        services=[
            ("Boilers & radiators", "Boiler and radiator plumbing."),
            ("Water heaters", "Including Navien installs."),
            ("Drains & pipes", "Drain and pipe work."),
            ("Appliance installation", "Appliance hookups and installs."),
            ("Specialized plumbing", "Specialized plumbing services."),
        ],
        area="Southern Fairfield County and Westchester",
        facts=[
            "19+ years of experience, as stated on the current site.",
            "Master plumber. LEED Green and EPA RRP, as stated on the current site.",
            "Payment: Amex, Apple Pay, cash, check, Discover, Mastercard, PayPal, Visa and Zelle.",
        ],
        contact_note="Call, email, or send a message through the contact form.",
        theme=dict(d="geist", b="geist", bg="#f3f6f9", ink="#0d1b2a", mute="#475569", acc="#0e7490", acc_ink="#ffffff", surf="#ffffff", r="10px"),
        missing=["Regular office hours (the 'Hours:' label on the site is empty)", "Full town list wording (summarized as Southern Fairfield County and Westchester)", "Prices"],
    ),
    dict(
        slug="west-high-service-station",
        name="West High Service Station",
        short="West High",
        logo=None,
        kind="Auto repair, emissions & snow removal",
        town="Stamford, CT",
        headline="Family owned on West Main Street since 1926.",
        sub="ASE-certified auto repair, Connecticut emissions testing and commercial snow removal.",
        phone="203-324-0288",
        email="steven@westhighservice.com",
        address="355 W Main St, Stamford, CT 06902",
        hours=[("Shop, Mon–Fri", "7am–6:30pm"), ("Shop, Saturday", "7am–5pm"), ("Emissions, Mon–Fri", "8am–5pm"), ("Emissions, Saturday", "8am–1pm")],
        hero="https://www.westhighservice.com/wp-content/uploads/2020/11/snowbanner4.jpg", hero_alt="West High Service Station snow removal",
        gallery=[
            ("https://www.westhighservice.com/wp-content/uploads/2020/11/projects-brakes-1.jpg", "Brake work"),
            ("https://www.westhighservice.com/wp-content/uploads/2020/11/projects-alignment.jpg", "Alignment"),
            ("https://www.westhighservice.com/wp-content/uploads/2020/11/projects-emissions-2.jpg", "Emissions testing"),
        ],
        services=[
            ("Auto repair", "ASE-certified technicians."),
            ("CT emissions testing", "$20, cash only, no appointment needed (as listed on the current site)."),
            ("Commercial snow removal", "Snow removal for commercial properties."),
        ],
        area=None,
        facts=["Family owned, serving Stamford since 1926."],
        contact_note="Call or email the shop.",
        theme=dict(d="bigsh", b="archivo", bg="#f5f5f2", ink="#151515", mute="#55554f", acc="#b91c1c", acc_ink="#ffffff", surf="#ffffff", r="0px"),
        missing=["Contact form (none on the site)", "Snow removal service area"],
    ),
    dict(
        slug="unlimited-auto-body",
        name="Unlimited Auto Body",
        short="Unlimited",
        logo=None,
        kind="Auto body",
        town="Fairfield County, CT",
        headline="Auto body work, no appointment needed.",
        sub="Paint work with Glasurit, NCS and BASF products.",
        phone="203-327-7467",
        phone2="203-327-2886",
        email="info@unlimitedautobody.co",
        address=None,
        hours=[("Mon–Fri", "8am–5pm"), ("Saturday", "8am–12pm")],
        hero="https://images.squarespace-cdn.com/content/v1/65fd89b9b0a60708bd0392b8/e8b04af6-0da3-4fa4-9fe7-b8fabf355a20/shop+1.PNG", hero_alt="Unlimited Auto Body shop",
        services=[
            ("Auto body repair", "Walk in, no appointment needed."),
            ("Paint", "Glasurit, NCS and BASF products."),
        ],
        area=None,
        facts=[],
        contact_note="Call or email the shop.",
        theme=dict(d="archivo", b="archivo", bg="#f2f3f5", ink="#111418", mute="#535b66", acc="#2563eb", acc_ink="#ffffff", surf="#ffffff", r="8px"),
        missing=["Street address", "A clear founding year (the site says both 'Founded in 2014' and 'over 20 years', so neither is used)", "Detailed service list", "Which number is the fax (labels on the site are out of order)"],
    ),
    dict(
        slug="sunburst-plumbing-and-heating",
        name="Sunburst Plumbing & Heating, Inc.",
        short="Sunburst",
        logo="https://sunburstplumbing.co/files/2021/08/sunburst-logo-update_copy.png",
        kind="Plumbing & heating",
        town="Ridgefield, CT",
        headline="Locally owned plumbing and heating in Ridgefield.",
        sub="Heating systems, water systems, plumbing installs and repairs, and remodeling. Free estimates.",
        phone="203-431-0209",
        address="703 Danbury Road, Suite 5, Ridgefield, CT 06877",
        hours=[("Mon–Fri", "8:30am–4:30pm")],
        hero="https://sunburstplumbing.co/files/2023/11/Truckpic.jpg?w=1600&a=t", hero_alt="Sunburst Plumbing & Heating truck",
        services=[
            ("Heating systems", "Heating installs and repairs."),
            ("Water systems", "Water system work."),
            ("Plumbing", "Installs and repairs."),
            ("Remodeling", "Plumbing for remodels."),
        ],
        area="Fairfield, Litchfield and Western New Haven counties",
        facts=["Free estimates."],
        contact_note="Call, or send an email through the form on the contact page.",
        theme=dict(d="lexend", b="onest", bg="#fbf8f2", ink="#1f1a12", mute="#5c5446", acc="#d97706", acc_ink="#1f1a12", surf="#ffffff", r="16px"),
        missing=["Prices", "Emergency or weekend hours"],
    ),
    dict(
        slug="twin-ridge-auto-body",
        name="Twin Ridge Auto Body",
        short="Twin Ridge",
        logo="https://www.twinridgeautobody.net/custom/logo.png",
        kind="Auto body & repair",
        town="Stamford, CT",
        headline="Collision repair and more on Fahey Street, since 1996.",
        sub="Paint and refinishing, collision, classic restoration, maintenance and fleet service.",
        phone="203-327-6224",
        address="22 Fahey St, Stamford, CT 06907",
        hours=None,
        hero="https://www.twinridgeautobody.net/custom/our-shop-stamford-ct.png", hero_alt="Twin Ridge Auto Body shop",
        gallery=[
            ("https://www.twinridgeautobody.net/custom/before-after-stamford-auto-body-repair.png", "Before and after repair"),
            ("https://www.twinridgeautobody.net/custom/classic-restore-stamford-ct.png", "Classic restoration"),
            ("https://www.twinridgeautobody.net/custom/collision-repair-stamford-ct.png", "Collision repair"),
        ],
        services=[
            ("Paint & refinishing", ""), ("Collision repair", ""), ("Classic restoration", ""),
            ("Maintenance", ""), ("Auto glass", ""), ("Brakes", ""),
            ("Transmission", ""), ("Alignment & suspension", ""), ("Fleet service", ""),
        ],
        area=None,
        facts=["Since 1996, as stated on the current site."],
        contact_note="Call, or ask a question through the 'Ask an Expert' form.",
        theme=dict(d="barlowc", b="onest", bg="#eef1f4", ink="#0f1720", mute="#4b5563", acc="#0f62fe", acc_ink="#ffffff", surf="#ffffff", r="6px"),
        missing=["Correct weekday closing time (the site reads '8:00AM - 5:00AM'), so hours are left off", "Fleet details as page text (only in PDFs)"],
    ),
    dict(
        slug="isabelle-et-vincent",
        name="Isabelle et Vincent",
        short="Isabelle et Vincent",
        logo=None,
        kind="French bakery",
        town="Fairfield, CT",
        headline="A taste of Paris on Post Road.",
        sub="French pastries, breads, cakes and more, baked and served with quality and care.",
        phone="203-292-8022",
        address="1903 Post Road, Fairfield, CT 06824",
        hours=[("Every day", "6am–4pm")],
        hero="https://images.squarespace-cdn.com/content/v1/66e8b68ff515b433244b2b63/0967fe08-6655-4cf4-a667-96b5f872df0c/DSC_0270.JPG", hero_alt="Isabelle et Vincent bakery",
        gallery=[
            ("https://images.squarespace-cdn.com/content/v1/66e8b68ff515b433244b2b63/25f8c921-409d-402c-beee-fdf3f23d6c0d/DSC_1012.jpg", "From the bakery"),
            ("https://images.squarespace-cdn.com/content/v1/66e8b68ff515b433244b2b63/2673dca6-719e-4c59-868d-2eda6a254849/DSC_0921.jpg", "From the bakery"),
            ("https://images.squarespace-cdn.com/content/v1/66e8b68ff515b433244b2b63/503b01ba-4904-46d9-82d0-b71af136f6aa/DSC_0882.jpg", "From the bakery"),
        ],
        services=[
            ("Pastries", ""), ("Desserts", ""), ("Macarons", ""), ("Breads", ""),
            ("Cakes", ""), ("Sandwiches", ""), ("Quiche", ""), ("Events & venue rental", "See the bakery for details."),
        ],
        area=None,
        facts=[],
        contact_note="Call or stop in to the bakery.",
        theme=dict(d="instrument", b="onest", bg="#f6f3ee", ink="#1c2340", mute="#555b73", acc="#1e3a8a", acc_ink="#ffffff", surf="#ffffff", r="999px"),
        missing=["Prices", "Contact form or email", "Event and venue rental details"],
    ),
]

E = html.escape


def font_face(key):
    fam, file, w = FONTS[key]
    return f"@font-face{{font-family:'{fam}';src:url('../_assets/fonts/{file}') format('woff2');font-weight:{w};font-display:swap}}"


def tel(n):
    return "tel:+1" + "".join(c for c in n if c.isdigit())


def maps(addr):
    return "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(addr)


def page(b):
    t = b["theme"]
    dfam, bfam = FONTS[t["d"]][0], FONTS[t["b"]][0]
    faces = font_face(t["d"]) + (font_face(t["b"]) if t["b"] != t["d"] else "")
    card_r = t["r"] if t["r"] != "999px" else "18px"
    btn_r = t["r"]
    name = E(b["name"])

    brand = (f'<img class="logo" src="{E(b["logo"])}" alt="{name}">' if b.get("logo")
             else f'<span class="word">{E(b["short"])}</span>')

    ctas = []
    if b.get("phone"):
        ctas.append(f'<a class="btn" href="{tel(b["phone"])}">Call {E(b["phone"])}</a>')
    if b.get("address"):
        ctas.append(f'<a class="btn ghost" href="{maps(b["address"])}" rel="noopener">Get directions</a>')
    elif b.get("email"):
        ctas.append(f'<a class="btn ghost" href="mailto:{E(b["email"])}">Email the shop</a>')

    svc = "".join(
        f'<li><h3>{E(n)}</h3>' + (f'<p>{E(d)}</p>' if d else "") + "</li>" for n, d in b["services"])

    info = []
    if b.get("hours"):
        rows = "".join(f"<tr><th>{E(k)}</th><td>{E(v)}</td></tr>" for k, v in b["hours"])
        info.append(f'<div class="block"><h3>Hours</h3><table>{rows}</table></div>')
    if b.get("area"):
        info.append(f'<div class="block"><h3>Service area</h3><p>{E(b["area"])}</p></div>')
    if b.get("facts"):
        info.append('<div class="block"><h3>Good to know</h3><ul class="facts">' +
                    "".join(f"<li>{E(f)}</li>" for f in b["facts"]) + "</ul></div>")
    info_html = (f'<section class="wrap info" data-sc-stagger="70">{"".join(info)}</section>' if info else "")

    gallery = ""
    if b.get("gallery"):
        gallery = '<section class="wrap gallery" data-sc-stagger="80">' + "".join(
            f'<figure><img src="{E(u)}" alt="{E(a)}" loading="lazy"></figure>' for u, a in b["gallery"]) + "</section>"

    contact_rows = []
    if b.get("phone"):
        contact_rows.append(f'<li><span>Phone</span><a href="{tel(b["phone"])}">{E(b["phone"])}</a></li>')
    if b.get("phone2"):
        contact_rows.append(f'<li><span>Also</span><a href="{tel(b["phone2"])}">{E(b["phone2"])}</a></li>')
    if b.get("email"):
        contact_rows.append(f'<li><span>Email</span><a href="mailto:{E(b["email"])}">{E(b["email"])}</a></li>')
    if b.get("address"):
        contact_rows.append(f'<li><span>Address</span><a href="{maps(b["address"])}" rel="noopener">{E(b["address"])}</a></li>')

    sticky = (f'<a class="sticky-call" href="{tel(b["phone"])}">Call {E(b["short"])}</a>' if b.get("phone") else "")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>{name}: concept preview</title>
<meta name="description" content="Concept preview of a redesigned website for {name}, {E(b['town'])}. Not the official website.">
<style>
{faces}
:root{{--bg:{t['bg']};--ink:{t['ink']};--mute:{t['mute']};--acc:{t['acc']};--acc-ink:{t['acc_ink']};--surf:{t['surf']};--r:{card_r};--btn-r:{btn_r};
--line:color-mix(in oklab,var(--ink) 12%,transparent);--d:'{dfam}',system-ui,sans-serif;--b:'{bfam}',system-ui,sans-serif}}
*{{box-sizing:border-box}}
html{{-webkit-text-size-adjust:100%;scroll-behavior:smooth}}
body{{margin:0;background:var(--bg);color:var(--ink);font:400 17px/1.6 var(--b);-webkit-font-smoothing:antialiased}}
img{{max-width:100%;display:block}}
a{{color:inherit}}
.concept{{background:var(--ink);color:var(--bg);font-size:13.5px;line-height:1.4;padding:9px 20px;text-align:center}}
.wrap{{max-width:1180px;margin:0 auto;padding:0 22px}}
header.top{{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:18px 22px;max-width:1180px;margin:0 auto}}
.logo{{height:46px;width:auto;object-fit:contain}}
.word{{font:700 22px/1 var(--d);letter-spacing:-.01em}}
header nav{{display:flex;gap:22px;font-size:15px}}
header nav a{{text-decoration:none;color:var(--mute)}}
header nav a:hover{{color:var(--ink)}}
.btn{{display:inline-flex;align-items:center;justify-content:center;min-height:48px;padding:0 22px;border-radius:var(--btn-r);background:var(--acc);color:var(--acc-ink);
text-decoration:none;font-weight:600;font-size:16px;white-space:nowrap;border:1.5px solid var(--acc);transition:transform .15s ease,background .2s ease}}
.btn:active{{transform:translateY(1px) scale(.99)}}
.btn.ghost{{background:transparent;color:var(--ink);border-color:color-mix(in oklab,var(--ink) 30%,transparent)}}
.btn:focus-visible,a:focus-visible{{outline:3px solid var(--acc);outline-offset:3px}}
.hero{{display:grid;grid-template-columns:1.05fr 1fr;gap:48px;align-items:center;padding-top:28px;padding-bottom:64px}}
.kicker{{font-size:14px;color:var(--mute);margin:0 0 14px}}
h1{{font:700 clamp(36px,5.4vw,64px)/1.04 var(--d);letter-spacing:-.02em;margin:0 0 18px;text-wrap:balance}}
.lead{{font-size:19px;color:var(--mute);max-width:52ch;margin:0 0 28px}}
.ctas{{display:flex;flex-wrap:wrap;gap:12px}}
.hero figure{{margin:0;aspect-ratio:4/3;border-radius:var(--r);overflow:hidden;background:color-mix(in oklab,var(--ink) 8%,var(--bg))}}
.hero figure img{{width:100%;height:100%;object-fit:cover}}
section.block-sec{{padding:64px 0;border-top:1px solid var(--line)}}
h2{{font:700 clamp(28px,3.4vw,40px)/1.1 var(--d);letter-spacing:-.015em;margin:0 0 28px}}
.services{{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:0;background:var(--surf);border:1px solid var(--line);border-radius:var(--r);overflow:hidden}}
.services li{{padding:22px 22px 24px;box-shadow:1px 0 0 var(--line),0 1px 0 var(--line)}}
.services h3{{font:600 18px/1.3 var(--d);margin:0}}
.services p{{margin:6px 0 0;color:var(--mute);font-size:15.5px}}
.info{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:40px;padding-top:64px;padding-bottom:64px;border-top:1px solid var(--line)}}
.info h3{{font:600 13px/1 var(--b);letter-spacing:.08em;text-transform:uppercase;color:var(--mute);margin:0 0 14px}}
.info p{{margin:0;font-size:18px}}
table{{border-collapse:collapse;width:100%;font-size:16.5px}}
th{{text-align:left;font-weight:400;color:var(--mute);padding:7px 16px 7px 0;border-bottom:1px solid var(--line)}}
td{{text-align:right;padding:7px 0;border-bottom:1px solid var(--line);font-variant-numeric:tabular-nums}}
.facts{{margin:0;padding-left:18px}} .facts li{{margin:0 0 8px}}
.gallery{{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;padding-bottom:64px}}
.gallery figure{{margin:0;aspect-ratio:4/3;border-radius:var(--r);overflow:hidden;background:color-mix(in oklab,var(--ink) 8%,var(--bg))}}
.gallery img{{width:100%;height:100%;object-fit:cover}}
.contact{{background:var(--ink);color:var(--bg);padding:72px 0}}
.contact h2{{color:var(--bg)}}
.contact .grid{{display:grid;grid-template-columns:1fr 1fr;gap:48px;align-items:start}}
.contact p{{color:color-mix(in oklab,var(--bg) 75%,var(--ink));margin:0 0 24px;max-width:46ch}}
.contact ul{{list-style:none;margin:0;padding:0}}
.contact li{{display:grid;grid-template-columns:96px 1fr;gap:12px;padding:14px 0;border-bottom:1px solid color-mix(in oklab,var(--bg) 18%,transparent)}}
.contact li span{{color:color-mix(in oklab,var(--bg) 60%,var(--ink));font-size:14px;padding-top:2px}}
.contact li a{{text-decoration:none;font-size:18px;overflow-wrap:anywhere}}
.contact li a:hover{{text-decoration:underline}}
.contact .btn{{background:var(--acc);border-color:var(--acc);color:var(--acc-ink)}}
footer{{padding:28px 22px 96px;text-align:center;color:var(--mute);font-size:14px}}
.sticky-call{{display:none}}
[data-sc-in],[data-sc-stagger]>*{{opacity:0;transform:translateY(14px);transition:opacity .6s ease,transform .6s cubic-bezier(.2,.7,.2,1)}}
[data-sc-in].sc-in,[data-sc-stagger]>.sc-in{{opacity:1;transform:none}}
.no-js [data-sc-in],.no-js [data-sc-stagger]>*{{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){{html{{scroll-behavior:auto}}[data-sc-in],[data-sc-stagger]>*{{transform:none;transition-duration:.2s}}}}
@media (max-width:820px){{
 header nav{{display:none}}
 .hero{{grid-template-columns:1fr;gap:28px;padding-top:8px;padding-bottom:48px}}
 .hero figure{{order:-1;aspect-ratio:16/10}}
 .lead{{font-size:17.5px}}
 .ctas .btn{{flex:1 1 100%}}
 .gallery{{grid-template-columns:1fr 1fr}} .gallery figure:nth-child(3){{display:none}}
 .contact .grid{{grid-template-columns:1fr;gap:24px}}
 section.block-sec,.info{{padding-top:48px;padding-bottom:48px}}
 .sticky-call{{display:flex;position:fixed;left:14px;right:14px;bottom:14px;z-index:9;min-height:52px;align-items:center;justify-content:center;
  border-radius:var(--btn-r);background:var(--acc);color:var(--acc-ink);font-weight:600;text-decoration:none;box-shadow:0 8px 24px color-mix(in oklab,var(--ink) 25%,transparent)}}
}}
</style>
</head>
<body class="no-js">
<script>document.body.classList.remove('no-js')</script>
<div class="concept" role="note">Concept preview made by {AUTHOR}. Not the official website of {name}.</div>
<header class="top">
 <a href="#" aria-label="{name}" style="text-decoration:none">{brand}</a>
 <nav aria-label="Sections"><a href="#services">Services</a><a href="#contact">Contact</a></nav>
</header>
<main>
<section class="wrap hero">
 <div data-sc-in>
  <p class="kicker">{E(b['kind'])} · {E(b['town'])}</p>
  <h1>{E(b['headline'])}</h1>
  <p class="lead">{E(b['sub'])}</p>
  <div class="ctas">{''.join(ctas)}</div>
 </div>
 <figure><img src="{E(b['hero'])}" alt="{E(b['hero_alt'])}" fetchpriority="high"></figure>
</section>
<section class="block-sec" id="services">
 <div class="wrap">
  <h2>What {E(b['short'])} offers</h2>
  <ul class="services" data-sc-stagger="50">{svc}</ul>
 </div>
</section>
{gallery}
{info_html}
<section class="contact" id="contact">
 <div class="wrap grid">
  <div data-sc-in>
   <h2>Get in touch</h2>
   <p>{E(b['contact_note'])}</p>
   {(f'<a class="btn" href="{E(b["form_url"])}" rel="noopener">Open the pickup form</a>' if b.get('form_url') else (ctas[0] if ctas else ''))}
  </div>
  <ul data-sc-stagger="60">{''.join(contact_rows)}</ul>
 </div>
</section>
</main>
<footer>{name} · {E(b['town'])}<br>Concept preview by {AUTHOR}, Issachar Solutions. Details taken from the business's current public website.</footer>
{sticky}
<script src="../_assets/scrollcraft.js"></script>
</body>
</html>
"""


if __name__ == "__main__":
    for b in B:
        out = ROOT / b["slug"] / "index.html"
        out.parent.mkdir(exist_ok=True)
        out.write_text(page(b), encoding="utf-8")
        print("wrote", out.relative_to(ROOT))
