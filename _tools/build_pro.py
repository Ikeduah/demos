#!/usr/bin/env python3
"""Builds the 'simple, professional' companion pages at <slug>/pro/index.html.

Every fact comes from the business's own public website (checked 2026-12-03,
see no-website-leads/leads.md). Missing facts are left out, never guessed.
Images are the business's own photos or Higgsfield images made with no people.
Motion is CSS scroll-driven animation applied to real text and photos only.
"""
import html
import pathlib
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUTHOR = "Isaac Duah-Acheampong"
E = html.escape
HF = "https://d8j0ntlcm91z4.cloudfront.net/user_3EeX2Tx9cVg2URO3QfdOMI072AG/"
G = {
    "shirts": HF + "hf_20261203_141249_b5d93e49-9fb2-4948-ba88-c0b3c30ff2c9.png",
    "chair": HF + "hf_20261203_141251_dadb1020-35da-40b6-91d4-e876b7be68fb.png",
    "garage": HF + "hf_20261203_141251_958e1ec5-c059-40c4-b401-d0b891f83c69.png",
    "tankless": HF + "hf_20261203_141251_58460467-2a50-474a-a1a7-88994fc368c7.png",
    "swatch": HF + "hf_20261203_143052_36141615-c064-4e64-b238-c7d5deec90d1.png",
    "gauge": HF + "hf_20261203_143051_fe37a5ae-491e-4c4a-8511-342bc5f73daf.png",
    "house": HF + "hf_20261203_143052_6a42e369-6a35-4f11-8c35-2f759a910dea.png",
    "car": HF + "hf_20261203_143050_f98cd5b5-fc45-4b76-ae23-e25ee1df3402.png",
}
SQ = "https://images.squarespace-cdn.com/content/v1/66e8b68ff515b433244b2b63/"
HIBU = "https://le-cdn.hibuwebsites.com/8d7432b83fd3472da357a60f5de8c210/dms3rep/multi/opt/"


def maps(a):
    return "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(a)


def tel(n):
    return "tel:+1" + "".join(c for c in n if c.isdigit())


# family -> list of (file, weight)
FONTFILES = {
    "Hanken Grotesk": [("hanken-grotesk-latin-400-normal", 400), ("hanken-grotesk-latin-600-normal", 600), ("hanken-grotesk-latin-700-normal", 700)],
    "Gloock": [("gloock-latin-400-normal", 400)],
    "Figtree": [("figtree-latin-400-normal", 400), ("figtree-latin-500-normal", 500), ("figtree-latin-600-normal", 600), ("figtree-latin-700-normal", 700)],
    "Familjen Grotesk": [("familjen-grotesk-latin-400-normal", 400), ("familjen-grotesk-latin-600-normal", 600), ("familjen-grotesk-latin-700-normal", 700)],
    "Epilogue": [("epilogue-latin-400-normal", 400), ("epilogue-latin-600-normal", 600), ("epilogue-latin-700-normal", 700)],
    "Sora": [("sora-latin-400-normal", 400), ("sora-latin-600-normal", 600), ("sora-latin-700-normal", 700)],
    "Antonio": [("antonio-latin-600-normal", 600), ("antonio-latin-700-normal", 700)],
    "Unbounded": [("unbounded-latin-500-normal", 500), ("unbounded-latin-700-normal", 700)],
    "Young Serif": [("young-serif-latin-400-normal", 400)],
    "Onest": [("onest", "100 900")],
    "Schibsted Grotesk": [("schibsted", "400 900")],
    "Barlow Semi Condensed": [("barlow-semi-condensed-latin-600-normal", 600), ("barlow-semi-condensed-latin-700-normal", 700)],
    "Public Sans": [("public-sans-var", "100 900")],
    "Manrope": [("manrope-var", "200 800")],
    "Archivo": [("archivo-std", "100 900")],
    "Saira": [("saira-std", "100 900")],
    "Big Shoulders Display": [("big-shoulders-display-latin-700-normal", 700), ("big-shoulders-display-latin-800-normal", 800)],
    "Bodoni Moda": [("bodoni-moda-latin-700-normal", 700)],
}

B = [
 dict(slug="marios-dry-cleaners-stamford", name="Mario's Professional Dry Cleaning & Laundry", short="Mario's",
  theme=dict(bg="#f6f7fb", surf="#ffffff", ink="#141b33", soft="#525a76", acc="#c8202f", acc_ink="#ffffff", dark="#141b33", dark_ink="#f2f3f8",
             d="Hanken Grotesk", dw=700, b="Hanken Grotesk", track="-0.045em", case="none", r="10px"),
  hero="type", headline="Dry cleaning and laundry, same day in Stamford.",
  sub="Drop off at 2802 Summer Street by 10am and it's ready the same day. Pickup and delivery for homes and businesses.",
  heroimg=(G["shirts"], "Pressed shirts on hangers", "Illustrative image"),
  phone="203-388-8532", address="2802 Summer Street, Stamford, CT",
  ctas=[("Call 203-388-8532", tel("203-388-8532")), ("Get directions", maps("2802 Summer Street, Stamford, CT"))],
  statement="In by ten in the morning, out the same day. Or let Mario come to you, with pickup and delivery across Stamford, Greenwich, Darien and New Canaan.",
  svc_layout="rows", svc_title="Services",
  services=[("Same-day service", "Drop off in store by 10am."), ("Residential pickup & delivery", "Your dry cleaning collected and returned at home."),
            ("Commercial pickup & delivery", "Service for businesses."), ("Recycling", "Listed among Mario's services. Ask in store for details.")],
  facts_title="From Mario's site", facts=[("Recognition", "“Voted #1 in Fairfield County for Quality and Value”, Quality Cleaning Council"), ("Experience", "Over 50 years of combined experience")],
  hours=None, area=("Pickup & delivery", "Stamford, Greenwich, Darien and New Canaan"), gallery=[],
  contact=[("Phone", "203-388-8532", tel("203-388-8532")), ("Address", "2802 Summer Street, Stamford, CT", maps("2802 Summer Street, Stamford, CT")),
           ("Message", "Contact form on Mario's site", "http://www.mariosdrycleanersstamford.com/contact-marios-cleaners.html")],
  close="Bring it in by 10am.",
 ),
 dict(slug="robert-christie-salon", name="Robert Christie Salon", short="Robert Christie",
  theme=dict(bg="#f6f0f2", surf="#ffffff", ink="#2a1027", soft="#6e5468", acc="#7d2f57", acc_ink="#ffffff", dark="#2a1027", dark_ink="#f3dfe6",
             d="Gloock", dw=400, b="Figtree", track="-0.02em", case="none", r="999px"),
  hero="split", headline="Let us help you shine.",
  sub="A full service hair salon at 113 Post Road in Fairfield, specializing in original hair designs, multi-dimensional coloring and hair re-texturizing.",
  heroimg=(G["swatch"], "A fan of hair colour swatches", "Illustrative image"),
  phone="203-255-6668", address="113 Post Rd, Fairfield, CT 06824",
  ctas=[("Call to book", tel("203-255-6668")), ("Directions", maps("113 Post Rd, Fairfield, CT 06824"))],
  statement="Original hair designs, multi-dimensional color and hair re-texturizing, all under one roof on Post Road.",
  svc_layout="sticky", svc_title="What we do",
  services=[("Hair design", "Original hair designs."), ("Coloring", "Multi-dimensional coloring."), ("Hair treatments", "Including hair re-texturizing.")],
  facts_title=None, facts=[], hours=None, area=None,
  gallery=[(G["chair"], "An empty salon chair facing a mirror", "Illustrative image")],
  contact=[("Phone", "203-255-6668", tel("203-255-6668")), ("Address", "113 Post Rd, Fairfield, CT 06824", maps("113 Post Rd, Fairfield, CT 06824")), ("Booking", "By phone", None)],
  close="Book your visit.",
 ),
 dict(slug="crescent-cleaners", name="Crescent Cleaners", short="Crescent",
  theme=dict(bg="#fbfcfe", surf="#eef3fc", ink="#0b1838", soft="#4a5674", acc="#1d3fa6", acc_ink="#ffffff", dark="#132c78", dark_ink="#e4ebfa",
             d="Familjen Grotesk", dw=700, b="Familjen Grotesk", track="-0.035em", case="none", r="12px"),
  hero="photo", headline="Cleaning, tailoring and free pickup, from Crescent Street.",
  sub="Dry cleaning, laundry, eco-friendly SystemK4 cleaning and tailoring in Stamford, with free pickup and delivery in six towns.",
  heroimg=("https://crescentdrycleaners.com/images/building.jpg", "Crescent Cleaners on Crescent Street", None),
  phone="203-323-0507", address="48 Crescent St, Stamford, CT 06906",
  ctas=[("Sign up for free pickup", "https://crescentdrycleaners.com/index.htm#map"), ("Visit the shop", maps("48 Crescent St, Stamford, CT 06906"))],
  statement="Free pickup and delivery in Greenwich, Stamford, Darien, New Canaan, Westport and Weston, plus a 24-hour drop box when it suits you.",
  svc_layout="columns", svc_title="Services",
  services=[("Dry cleaning", "Including eco-friendly SystemK4."), ("Laundered shirts", "Washed and finished."), ("Wash & fold", "Everyday laundry."),
            ("Linens & household", "Table linens and household items."), ("Leather, suede, Uggs & fur", "Specialty garment care."),
            ("Wedding gowns", "Cleaning and preservation."), ("Tailoring", "Fittings with Tony the Tailor, 203-856-5228."), ("24-hour drop box & VIP bags", "Drop off any time.")],
  facts_title=None, facts=[], hours=("Tailoring drop-off", [("Monday to Friday", "7:30am – 4pm"), ("Saturday", "9am – 3pm")]),
  area=("Free pickup & delivery", "Greenwich, Stamford, Darien, New Canaan, Westport and Weston"),
  gallery=[("https://crescentdrycleaners.com/images/tailor.jpg", "Tailoring at Crescent Cleaners", None),
           ("https://crescentdrycleaners.com/images/delivery.jpg", "Crescent pickup and delivery", None),
           ("https://crescentdrycleaners.com/images/wedding-gown.jpg", "Wedding gown care", None)],
  contact=[("Shop", "203-323-0507", tel("203-323-0507")), ("Tailor", "203-856-5228", tel("203-856-5228")), ("Address", "48 Crescent St, Stamford, CT 06906", maps("48 Crescent St, Stamford, CT 06906")),
           ("Pickup", "Sign-up form on Crescent's site", "https://crescentdrycleaners.com/index.htm#map")],
  close="Start free pickup.",
 ),
 dict(slug="bridge-auto-care", name="Bridge Auto Care, LLC", short="Bridge Auto Care",
  theme=dict(bg="#f5f7fb", surf="#ffffff", ink="#0d1730", soft="#4d5a74", acc="#0c2a6b", acc_ink="#ffffff", dark="#081d4c", dark_ink="#e3e9f7",
             d="Barlow Semi Condensed", dw=700, b="Public Sans", track="-0.005em", case="none", r="8px"),
  logo="https://www.eastavenueautomotive.com/Portals/180/logo.png",
  hero="photo", headline="Foreign and domestic auto repair in Westport.",
  sub="Family-owned since 2010, ASE certified and a NAPA AutoCare Center. Formerly East Avenue Automotive, now at 558 Riverside Ave.",
  heroimg=("https://a2.nd-cdn.us/99temps/template2/service-imgs/service-img-repair-1.jpg", "A car raised on a lift in a repair bay", "Photo from the shop's website"),
  phone="203-642-3388", address="558 Riverside Ave, Westport, CT 06880",
  ctas=[("Call (203) 642-3388", tel("203-642-3388")), ("Directions", maps("558 Riverside Ave, Westport, CT 06880"))],
  statement="East Avenue Automotive is now Bridge Auto Care. The same family-owned shop, with a new name and a new home on Riverside Avenue.",
  svc_layout="rows", svc_title="Why drivers come here",
  services=[("Foreign & domestic", "Repair for foreign and domestic vehicles."), ("ASE certified", "As stated on the shop's site."),
            ("NAPA AutoCare Center", "As stated on the shop's site."), ("Family-owned since 2010", "Renamed and moved to Westport.")],
  facts_title=None, facts=[], hours=("Shop hours", [("Monday to Friday", "8am – 5pm"), ("Saturday", "9am – 2pm"), ("Sunday", "Closed")]),
  area=None, gallery=[],
  contact=[("Phone", "(203) 642-3388", tel("203-642-3388")), ("Also", "(203) 349-5858", tel("203-349-5858")),
           ("Address", "558 Riverside Ave, Westport, CT 06880", maps("558 Riverside Ave, Westport, CT 06880")),
           ("Message", "Contact page", "https://www.eastavenueautomotive.com/Contact")],
  close="Pull in or call ahead.",
 ),
 dict(slug="fairconn-plumbing-and-heating", name="FAIRCONN Plumbing and Heating LLC", short="FAIRCONN",
  logo=HIBU + "logo-fairconn-plumbing-and-heating-291w.png",
  theme=dict(bg="#061227", surf="#0b1f40", ink="#eef4fb", soft="#a5b6cd", acc="#45b4ea", acc_ink="#061227", dark="#12305d", dark_ink="#eef4fb",
             d="Manrope", dw=800, b="Manrope", track="-0.04em", case="none", r="14px"),
  hero="split", headline="Plumbing and heating, 24/7.",
  sub="Emergency service around the clock across Southern Fairfield County and Westchester. Free estimates within 24 hours and no overtime fees.",
  heroimg=(HIBU + "fairconn-plumbing-and-heating-homepage-hero-1920w.png", "A FAIRCONN van beside polished pipes and valves", None),
  phone="203-428-1748", address="96 Culloden Rd, Stamford, CT 06902",
  ctas=[("Call (203) 428-1748", tel("203-428-1748")), ("Free estimate", "https://www.fairconn.com/contact")],
  statement="A master plumber with 19+ years in the trade, a one-year labor warranty on the work, and no overtime fees, day or night.",
  svc_layout="rows", svc_title="Services",
  services=[("Boilers & radiators", "Boiler and radiator plumbing."), ("Water heaters", "Including Navien installs."), ("Drains & pipes", "Drain and pipe service."),
            ("Appliance installation", "Hookups and installs."), ("Specialized plumbing", "Specialized plumbing services.")],
  facts_title="Good to know", facts=[("Licensed", "Master plumber"), ("Certified", "LEED Green and EPA RRP"), ("Warranty", "One-year labor warranty"),
            ("Payment", "Amex, Apple Pay, cash, check, Discover, Mastercard, PayPal, Visa, Zelle")],
  hours=("Emergency service", [("Every day", "24 hours")]), area=("Service area", "Southern Fairfield County and Westchester"),
  gallery=[(HIBU + "boiler-and-radiator-plumbing-hero-01-fairconn-plumbing-and-heating-664w.jpg", "Boiler and radiator work", None),
           (HIBU + "water-heater-services-hero-fairconn-plumbing-and-heating-664w.jpg", "Water heater service", None),
           (HIBU + "drains-and-pipes-hero-fairconn-plumbing-and-heating-664w.jpg", "Drain and pipe work", None)],
  contact=[("Call", "(203) 428-1748", tel("203-428-1748")), ("Alternate", "(914) 727-7347", tel("914-727-7347")),
           ("Email", "service@fairconn.com", "mailto:service@fairconn.com"), ("Office", "96 Culloden Rd, Stamford, CT 06902", maps("96 Culloden Rd, Stamford, CT 06902"))],
  close="Call any hour.",
 ),
 dict(slug="west-high-service-station", name="West High Service Station", short="West High",
  theme=dict(bg="#f5f6f8", surf="#ffffff", ink="#0d1526", soft="#4e5a70", acc="#1d4fb8", acc_ink="#ffffff", dark="#0f2a66", dark_ink="#e6ecf8",
             d="Archivo", dw=800, b="Archivo", track="-0.02em", case="none", r="6px"),
  hero="photo", headline="Family owned on West Main since 1926.",
  sub="ASE-certified auto repair, Connecticut emissions testing and commercial snow removal in Stamford.",
  heroimg=("https://www.westhighservice.com/wp-content/uploads/2020/11/projects-brakes-1.jpg", "Brake work at West High", None),
  phone="203-324-0288", address="355 W Main St, Stamford, CT 06902",
  ctas=[("Call (203) 324-0288", tel("203-324-0288")), ("Directions", maps("355 W Main St, Stamford, CT 06902"))],
  statement="Connecticut emissions testing for $20, cash only, no appointment needed. Plus ASE-certified repair, all from the same family-owned station.",
  svc_layout="sticky", svc_title="Services",
  services=[("Auto repair", "ASE-certified technicians."), ("CT emissions testing", "$20, cash only, no appointment needed."), ("Commercial snow removal", "Plowing for commercial properties in Lower Fairfield County. Quotes: Steven (203) 979-8681 or Chris (203) 979-6050.")],
  facts_title=None, facts=[],
  hours=("Hours", [("Shop, Mon–Fri", "7am – 6:30pm"), ("Shop, Saturday", "7am – 5pm"), ("Emissions, Mon–Fri", "8am – 5pm"), ("Emissions, Saturday", "8am – 1pm")]),
  area=None,
  gallery=[("https://www.westhighservice.com/wp-content/uploads/2020/11/projects-brakes-1.jpg", "Brake work", None),
           ("https://www.westhighservice.com/wp-content/uploads/2020/11/projects-alignment.jpg", "Alignment", None),
           ("https://www.westhighservice.com/wp-content/uploads/2020/11/projects-emissions-2.jpg", "Emissions testing", None)],
  contact=[("Phone", "(203) 324-0288", tel("203-324-0288")), ("Email", "steven@westhighservice.com", "mailto:steven@westhighservice.com"),
           ("Address", "355 W Main St, Stamford, CT 06902", maps("355 W Main St, Stamford, CT 06902"))],
  close="Stop by West Main.",
 ),
 dict(slug="unlimited-auto-body", name="Unlimited Auto Body", short="Unlimited",
  theme=dict(bg="#0f0f11", surf="#18181b", ink="#f4f4f5", soft="#a1a1aa", acc="#e0242f", acc_ink="#ffffff", dark="#e0242f", dark_ink="#ffffff",
             d="Saira", dw=700, b="Saira", track="-0.02em", case="none", r="4px"),
  hero="type", headline="Auto body and paint. No appointment needed.",
  sub="Walk in during shop hours. Paint work with Glasurit, NCS and BASF products.",
  heroimg=("https://images.squarespace-cdn.com/content/v1/65fd89b9b0a60708bd0392b8/e8b04af6-0da3-4fa4-9fe7-b8fabf355a20/shop+1.PNG", "Unlimited Auto Body shop", None),
  phone="203-327-7467", address=None,
  ctas=[("Call (203) 327-7467", tel("203-327-7467")), ("Email the shop", "mailto:info@unlimitedautobody.co")],
  statement="Bring the car in, no appointment needed. Repairs are refinished with paint from Glasurit, NCS and BASF.",
  svc_layout="rows", svc_title="The work",
  services=[("Auto body repair", "Walk-in body work during shop hours."), ("Paint & refinishing", "Glasurit, NCS and BASF products.")],
  facts_title=None, facts=[], hours=("Shop hours", [("Monday to Friday", "8am – 5pm"), ("Saturday", "8am – 12pm")]), area=None, gallery=[],
  contact=[("Phone", "(203) 327-7467", tel("203-327-7467")), ("Phone", "(203) 327-2886", tel("203-327-2886")), ("Email", "info@unlimitedautobody.co", "mailto:info@unlimitedautobody.co")],
  close="Walk right in.",
 ),
 dict(slug="sunburst-plumbing-and-heating", name="Sunburst Plumbing & Heating, Inc.", short="Sunburst",
  theme=dict(bg="#ffffff", surf="#f6f8fd", ink="#0d1433", soft="#4b5577", acc="#1428a0", acc_ink="#ffffff", dark="#0c1a6e", dark_ink="#e6eaf8",
             d="Antonio", dw=700, b="Figtree", track="0em", case="uppercase", r="999px"),
  hero="split", headline="Find the source. Fix it fast.",
  sub="A locally owned plumbing and heating company in Ridgefield. We inspect your water heater, boiler or plumbing system, fix what's wrong, and install brand-new systems. Free estimates on all services.",
  heroimg=("https://sunburstplumbing.co/files/2023/11/Truckpic.jpg", "Two Sunburst Plumbing & Heating vans", "Photo from the company's website"),
  phone="203-431-0209", address="703 Danbury Road, Suite 5, Ridgefield, CT 06877",
  ctas=[("Call for a free estimate", tel("203-431-0209")), ("Email us", "https://sunburstplumbing.co/contact-us/")],
  statement="Free estimates on all services, at affordable rates, across Fairfield, Litchfield and Western New Haven counties.",
  svc_layout="columns", svc_title="Services",
  services=[("Heating systems", "Boilers and water heaters inspected, repaired or replaced."), ("Plumbing installs & repairs", "We find the source and fix it fast."),
            ("Remodeling", "Plumbing reworked for your bathroom or kitchen remodel."), ("Water systems", "Call to talk through what your home needs.")],
  facts_title=None, facts=[], hours=("Office hours", [("Monday to Friday", "8:30am – 4:30pm")]),
  area=("Service area", "Fairfield, Litchfield and Western New Haven counties"),
  gallery=[("https://sunburstplumbing.co/files/2023/11/1699018480983_heating_sysytems.jpg", "A water heater in a basement", None),
           ("https://sunburstplumbing.co/files/2023/11/1699018464315_plumbing_installs_repairs_.jpg", "Pipes exposed in an open bathroom wall", None),
           ("https://sunburstplumbing.co/files/2023/11/Plumbing_Remodeling.jpg", "A gold faucet set on a vessel sink", None)],
  contact=[("Phone", "(203) 431-0209", tel("203-431-0209")), ("Office", "703 Danbury Road, Suite 5, Ridgefield, CT 06877", maps("703 Danbury Road, Suite 5, Ridgefield, CT 06877")),
           ("Email", "Contact form", "https://sunburstplumbing.co/contact-us/")],
  close="Get a free estimate.",
 ),
 dict(slug="twin-ridge-auto-body", name="Twin Ridge Auto Body", short="Twin Ridge",
  logo="https://www.twinridgeautobody.net/custom/logo.png",
  theme=dict(bg="#f4f5f7", surf="#ffffff", ink="#0d0f12", soft="#545b66", acc="#c62f3b", acc_ink="#ffffff", dark="#0d0f12", dark_ink="#eef0f3",
             d="Big Shoulders Display", dw=800, b="Hanken Grotesk", track="0em", case="uppercase", r="6px"),
  hero="photo", headline="Where true craftsmanship meets technology.",
  sub="Full-service auto body repair and vehicle maintenance at 22 Fahey Street in Stamford, since 1996.",
  heroimg=("https://www.twinridgeautobody.net/custom/twin-ridge-auto-body-rpair-stamford1-large.png", "A dark green sports car outside the shop", "Photo from the shop's website"),
  phone="203-327-6224", address="22 Fahey St, Stamford, CT 06907",
  ctas=[("Call 203-327-6224", tel("203-327-6224")), ("Ask an expert", "https://www.twinridgeautobody.net/Stamford-auto-body-repair-shop.php")],
  statement="Our word is our bond. We will not quote without seeing the vehicle, and our estimates are final prices.",
  svc_layout="columns", svc_title="Services",
  services=[("Collision repair", ""), ("Auto body & refinishing", ""), ("Custom paint", ""), ("Auto glass repair", ""), ("Car & truck care", ""),
            ("Brakes", ""), ("Transmission", ""), ("Alignment", ""), ("Steering & suspension", ""), ("Light-duty fleet repair", "")],
  facts_title="From the shop", facts=[("Equipment", "5,000 square feet of state-of-the-art equipment"), ("Training", "I-CAR trained in Refinishing and Welding"),
                                      ("Estimates", "Fast, free electronic estimates, insurance company compatible")],
  hours=("Shop hours", [("Monday to Friday", "8am – 5pm"), ("Saturday", "9am – 11am"), ("Sunday", "Closed")]), area=None,
  gallery=[("https://www.twinridgeautobody.net/custom/our-shop-stamford-ct.png", "A pickup on the shop floor, marked up for repair", None),
           ("https://www.twinridgeautobody.net/custom/before-after-stamford-auto-body-repair.png", "A car before and after repair", None),
           ("https://www.twinridgeautobody.net/custom/classic-restore-stamford-ct.png", "A restored classic roadster", None)],
  contact=[("Phone", "203-327-6224", tel("203-327-6224")), ("Address", "22 Fahey St, Stamford, CT 06907", maps("22 Fahey St, Stamford, CT 06907")),
           ("Questions", "Ask an Expert form", "https://www.twinridgeautobody.net/Stamford-auto-body-repair-shop.php")],
  close="Bring it to Fahey Street.",
 ),
 dict(slug="isabelle-et-vincent", name="Isabelle et Vincent", short="Isabelle et Vincent",
  theme=dict(bg="#faf6f2", surf="#ffffff", ink="#2b1916", soft="#6b5048", acc="#b0303a", acc_ink="#ffffff", dark="#2b1916", dark_ink="#f5ebe2",
             d="Bodoni Moda", dw=700, b="Hanken Grotesk", track="-0.02em", case="none", r="999px"),
  hero="split", headline="A taste of Paris on Post Road.",
  sub="A traditional French bakery and a staple in Fairfield. Authentic French and European pastries, desserts, breads and more, open every day from 6am to 4pm.",
  heroimg=(SQ + "a3ec5cc0-1b78-4a41-b17e-e852331a97f3/DSC_0867.JPG", "Red glazed entremets on gold boards", None),
  phone="203-292-8022", address="1903 Post Road, Fairfield, CT 06824",
  ctas=[("Call 203-292-8022", tel("203-292-8022")), ("Directions", maps("1903 Post Road, Fairfield, CT 06824"))],
  statement="All made from scratch in house, with traditional recipes from France, and served with quality and care.",
  svc_layout="columns", svc_title="The menu",
  services=[("Pastries", ""), ("Desserts", ""), ("Macarons", ""), ("Breads", ""), ("Cakes", ""), ("Sandwiches", ""), ("Quiche", ""), ("Events & venue rental", "Ask the bakery.")],
  facts_title=None, facts=[], hours=("Hours", [("Every day", "6am – 4pm")]), area=None,
  gallery=[(SQ + "25f8c921-409d-402c-beee-fdf3f23d6c0d/DSC_1012.jpg", "Baguettes", None),
           (SQ + "90064dad-881a-4a6d-bd3e-f3106ca738f1/DSC_0929.JPG", "Green macarons", None),
           (SQ + "e269902c-af4c-491f-917d-f6a022a3a4c6/DSC_0971.JPG", "Cakes in the case", None),
           (SQ + "a3d8819c-bca7-42ad-8537-b3cd3adf9a85/DSC_0142.JPG", "The dining room", None)],
  contact=[("Phone", "203-292-8022", tel("203-292-8022")), ("Address", "1903 Post Road, Fairfield, CT 06824", maps("1903 Post Road, Fairfield, CT 06824")), ("Hours", "Every day, 6am – 4pm", None)],
  close="See you at the counter.",
 ),
]


def faces(t):
    out, seen = [], set()
    for fam in (t["d"], t["b"]):
        if fam in seen:
            continue
        seen.add(fam)
        for f, w in FONTFILES[fam]:
            out.append(f"@font-face{{font-family:'{fam}';src:url('../../_assets/fonts/{f}.woff2') format('woff2');font-weight:{w};font-display:swap}}")
    return "\n".join(out)


def img(src, alt, cap, cls="", eager=False):
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    c = f'<span class="cap">{E(cap)}</span>' if cap else ""
    return f'<figure class="{cls}"><img src="{E(src)}" alt="{E(alt)}" {load}>{c}</figure>'


def link(label, val, href):
    if not href:
        return E(val)
    ext = ' rel="noopener"' if href.startswith("http") else ""
    return f'<a href="{E(href)}"{ext}>{E(val)}</a>'


def rel(h):
    return ' rel="noopener"' if h.startswith("http") else ""


def page(b):
    t = b["theme"]
    name = E(b["name"])
    brand = (f'<img class="logo" src="{E(b["logo"])}" alt="{name}">' if b.get("logo") else f'<span class="word">{E(b["short"])}</span>')
    first = b["ctas"][0]
    ctas = "".join(
        f'<a class="btn{" ghost" if i else ""}" href="{E(h)}"{rel(h)}>{E(l)}</a>'
        for i, (l, h) in enumerate(b["ctas"]))
    h1 = E(b["headline"])
    src, alt, cap = b["heroimg"]

    if b["hero"] == "photo":
        hero = f'''<section class="hero hero-photo">
  <div class="hp-media">{img(src, alt, cap, "", True)}</div>
  <div class="hp-copy wrap"><h1 class="kin">{h1}</h1><p class="lead">{E(b["sub"])}</p><div class="ctas">{ctas}</div></div>
</section>'''
    elif b["hero"] == "split":
        hero = f'''<section class="hero hero-split wrap">
  <div class="hs-copy"><h1 class="kin">{h1}</h1><p class="lead">{E(b["sub"])}</p><div class="ctas">{ctas}</div></div>
  {img(src, alt, cap, "hs-media", True)}
</section>'''
    else:
        hero = f'''<section class="hero hero-type">
  <div class="wrap"><h1 class="kin">{h1}</h1>
  <div class="ht-row"><p class="lead">{E(b["sub"])}</p><div class="ctas">{ctas}</div></div></div>
  <div class="band-wrap">{img(src, alt, cap, "band", True)}</div>
</section>'''

    words = " ".join(f"<span>{E(w)}</span>" for w in b["statement"].split())
    statement = f'<section class="statement wrap"><p class="lit">{words}</p></section>'

    items = "".join(f'<li class="rv"><h3>{E(n)}</h3>' + (f"<p>{E(d)}</p>" if d else "") + "</li>" for n, d in b["services"])
    lay = b["svc_layout"]
    if lay == "sticky":
        services = f'<section class="svc svc-sticky wrap" id="services"><h2 class="sec">{E(b["svc_title"])}</h2><ul>{items}</ul></section>'
    elif lay == "columns":
        services = f'<section class="svc svc-cols wrap" id="services"><h2 class="sec rv">{E(b["svc_title"])}</h2><ul>{items}</ul></section>'
    else:
        services = f'<section class="svc svc-rows wrap" id="services"><h2 class="sec rv">{E(b["svc_title"])}</h2><ul>{items}</ul></section>'

    band = ""
    if b.get("band"):
        bs, ba, bc = b["band"]
        band = f'<section class="band-wrap">{img(bs, ba, bc, "band")}</section>'

    info = []
    if b.get("hours"):
        title, rows = b["hours"]
        tr = "".join(f"<tr><th>{E(k)}</th><td>{E(v)}</td></tr>" for k, v in rows)
        info.append(f'<div class="rv"><h3>{E(title)}</h3><table>{tr}</table></div>')
    if b.get("area"):
        info.append(f'<div class="rv"><h3>{E(b["area"][0])}</h3><p class="big">{E(b["area"][1])}</p></div>')
    if b.get("facts"):
        fl = "".join(f"<li><span>{E(k)}</span>{E(v)}</li>" for k, v in b["facts"])
        info.append(f'<div class="rv"><h3>{E(b["facts_title"])}</h3><ul class="facts">{fl}</ul></div>')
    info_html = f'<section class="info wrap">{"".join(info)}</section>' if info else ""

    gallery = ""
    if b.get("gallery"):
        gallery = '<section class="gallery wrap">' + "".join(img(s, a, c, "g rv") for s, a, c in b["gallery"]) + "</section>"

    rows = "".join(f'<li><span>{E(k)}</span>{link(k, v, h)}</li>' for k, v, h in b["contact"])
    close = f'''<section class="close" id="contact"><div class="wrap">
  <h2 class="kin-scroll">{E(b["close"])}</h2>
  <div class="close-grid"><ul>{rows}</ul><div><a class="btn btn-inv" href="{E(first[1])}"{rel(first[1])}>{E(first[0])}</a></div></div>
</div></section>'''

    up = "text-transform:uppercase;" if t["case"] == "uppercase" else ""
    css = f"""
{faces(t)}
:root{{--bg:{t['bg']};--surf:{t['surf']};--ink:{t['ink']};--soft:{t['soft']};--acc:{t['acc']};--acc-ink:{t['acc_ink']};--dark:{t['dark']};--dark-ink:{t['dark_ink']};
--d:'{t['d']}',system-ui,sans-serif;--b:'{t['b']}',system-ui,sans-serif;--r:{t['r']};--line:color-mix(in oklab,var(--ink) 13%,transparent);--ease:cubic-bezier(.22,1,.36,1)}}
*{{box-sizing:border-box}}html{{-webkit-text-size-adjust:100%;scroll-behavior:smooth}}
body{{margin:0;background:var(--bg);color:var(--ink);font:400 17px/1.6 var(--b);-webkit-font-smoothing:antialiased;overflow-x:clip}}
::selection{{background:var(--acc);color:var(--acc-ink)}}:root{{accent-color:var(--acc);caret-color:var(--acc)}}
img{{display:block;max-width:100%}}a{{color:inherit;text-underline-offset:.2em;text-decoration-thickness:1px}}
:focus-visible{{outline:2px solid var(--acc);outline-offset:3px}}
.concept{{background:color-mix(in oklab,var(--ink) 92%,var(--bg));color:color-mix(in oklab,var(--bg) 80%,var(--ink));font-size:12.5px;line-height:1.4;text-align:center;padding:8px 16px}}
.concept a{{color:inherit;margin-left:.5em}}
.wrap{{max-width:1240px;margin:0 auto;padding:0 clamp(20px,5vw,56px)}}
.nav{{position:sticky;top:0;z-index:40;background:color-mix(in oklab,var(--bg) 94%,transparent);border-bottom:1px solid var(--line)}}
.nav .wrap{{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:68px}}
.logo{{height:40px;width:auto;max-width:200px;object-fit:contain;background:#fff;padding:4px 8px;border-radius:6px}}
.word{{font:{t['dw']} 21px/1 var(--d);letter-spacing:-.02em;{up}}}
.nav nav{{display:flex;align-items:center;gap:28px;font-size:15px}}
.nav nav a{{text-decoration:none;color:var(--soft);transition:color .2s}}.nav nav a:hover{{color:var(--ink)}}
.btn{{display:inline-flex;align-items:center;justify-content:center;min-height:50px;padding:0 24px;border-radius:var(--r);background:var(--acc);color:var(--acc-ink);
 font:600 16px/1 var(--b);text-decoration:none;white-space:nowrap;border:1.5px solid var(--acc);transition:transform .2s var(--ease),background .2s,border-color .2s}}
.btn:hover{{background:color-mix(in oklab,var(--acc) 88%,var(--ink))}}.btn:active{{transform:translateY(1px) scale(.99)}}
.btn.ghost{{background:transparent;color:var(--ink);border-color:color-mix(in oklab,var(--ink) 28%,transparent)}}.btn.ghost:hover{{border-color:var(--ink)}}
.nav .btn{{min-height:42px;padding:0 18px;font-size:15px}}
.nav nav a.btn{{color:var(--acc-ink)}}
h1,h2,h3{{font-family:var(--d);font-weight:{t['dw']};letter-spacing:{t['track']};{up}text-wrap:balance}}
h1{{font-size:clamp(44px,7.2vw,104px);line-height:.98;margin:0}}
.lead{{font-size:clamp(17px,1.5vw,20px);color:var(--soft);max-width:52ch;margin:24px 0 0}}
.ctas{{display:flex;flex-wrap:wrap;gap:12px;margin-top:32px}}
figure{{margin:0;position:relative;overflow:hidden;background:color-mix(in oklab,var(--ink) 7%,var(--bg))}}
figure img{{width:100%;height:100%;object-fit:cover}}
.cap{{position:absolute;right:12px;bottom:12px;font-size:12px;background:rgb(0 0 0 / .55);color:#fff;padding:3px 8px;border-radius:4px}}

/* heroes */
.hero-photo{{position:relative;min-height:min(88svh,880px);display:flex;align-items:flex-end;color:#fff}}
.hp-media{{position:absolute;inset:0}}.hp-media figure{{height:100%}}
.hp-media::after{{content:"";position:absolute;inset:0;background:linear-gradient(to top,rgb(8 10 12 / .82) 0%,rgb(8 10 12 / .45) 38%,transparent 70%)}}
.hp-copy{{position:relative;z-index:2;padding-bottom:clamp(40px,7vw,88px);width:100%}}
.hp-copy h1{{max-width:15ch}}.hp-copy .lead{{color:rgb(255 255 255 / .84)}}
.hero-photo .btn.ghost{{color:#fff;border-color:rgb(255 255 255 / .55)}}.hero-photo .btn.ghost:hover{{border-color:#fff}}
.hero-split{{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);gap:clamp(32px,6vw,88px);align-items:center;padding-top:clamp(32px,6vw,80px);padding-bottom:clamp(48px,7vw,96px)}}
.hs-media{{aspect-ratio:4/5;border-radius:calc(var(--r) * .5 + 8px);max-height:78svh}}
.hero-type{{padding-top:clamp(40px,7vw,104px)}}
.hero-type h1{{max-width:16ch;font-size:clamp(46px,8.4vw,128px)}}
.ht-row{{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:24px 48px;margin-top:8px}}
.ht-row .lead{{margin-top:24px}}.ht-row .ctas{{margin-top:0}}
.band-wrap{{padding:clamp(40px,6vw,80px) 0 0}}
.band{{height:clamp(300px,72svh,760px);margin:0 auto;width:100%}}

/* kinetic headline */
.kin .w{{display:inline-block;overflow:hidden;vertical-align:top;padding-bottom:.06em;margin-bottom:-.06em}}
.kin .w > span{{display:inline-block;transform:translateY(105%);animation:rise .9s var(--ease) forwards;animation-delay:calc(var(--i) * 55ms + 120ms)}}
@keyframes rise{{to{{transform:none}}}}

/* statement that lights up word by word */
.statement{{padding-top:clamp(96px,12vw,176px);padding-bottom:clamp(96px,12vw,176px)}}
.lit{{font:{t['dw']} clamp(28px,4.2vw,58px)/1.14 var(--d);letter-spacing:{t['track']};{up}margin:0;max-width:24ch}}
.lit span{{color:color-mix(in oklab,var(--ink) 18%,var(--bg));transition:color .35s ease}}
.lit span.on{{color:var(--ink)}}

/* services */
.sec{{font-size:clamp(34px,4.6vw,64px);line-height:1;margin:0 0 40px}}
.svc{{padding-bottom:clamp(80px,10vw,144px)}}
.svc ul{{list-style:none;margin:0;padding:0}}
.svc h3{{margin:0;line-height:1.1}}
.svc p{{margin:8px 0 0;color:var(--soft)}}
.svc-rows li{{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:24px;align-items:baseline;padding:28px 0;border-top:1px solid var(--line)}}
.svc-rows li:last-child{{border-bottom:1px solid var(--line)}}
.svc-rows h3{{font-size:clamp(24px,2.8vw,38px)}}.svc-rows p{{margin:0;font-size:18px}}
.svc-sticky{{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:clamp(32px,6vw,96px);align-items:start}}
.svc-sticky .sec{{position:sticky;top:110px}}
.svc-sticky li{{padding:36px 0;border-top:1px solid var(--line)}}
.svc-sticky h3{{font-size:clamp(28px,3.4vw,46px)}}.svc-sticky p{{font-size:18px}}
.svc-cols ul{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:clamp(32px,6vw,96px)}}
.svc-cols li{{padding:22px 0;border-top:1px solid var(--line)}}
.svc-cols h3{{font-size:clamp(21px,2.2vw,28px)}}

/* info */
.info{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:48px clamp(32px,5vw,72px);padding-top:clamp(64px,8vw,112px);padding-bottom:clamp(64px,8vw,112px);border-top:1px solid var(--line)}}
.info h3{{font:600 13px/1 var(--b);letter-spacing:.1em;text-transform:uppercase;color:var(--soft);margin:0 0 18px}}
.info table{{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}}
.info th{{text-align:left;font-weight:400;color:var(--soft);padding:10px 16px 10px 0;border-bottom:1px solid var(--line)}}
.info td{{text-align:right;font-weight:600;padding:10px 0;border-bottom:1px solid var(--line);white-space:nowrap}}
.info .big{{font:{t['dw']} clamp(22px,2.4vw,30px)/1.2 var(--d);letter-spacing:{t['track']};{up}margin:0}}
.facts{{list-style:none;margin:0;padding:0}}.facts li{{padding:10px 0;border-bottom:1px solid var(--line)}}
.facts span{{display:block;font-size:13px;color:var(--soft)}}

/* gallery */
.gallery{{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr) minmax(0,1fr);gap:14px;padding-bottom:clamp(80px,10vw,144px)}}
.gallery figure{{aspect-ratio:3/4;border-radius:min(var(--r),18px)}}
.gallery figure:only-child{{grid-column:1/-1;aspect-ratio:16/8}}

/* close */
.close{{background:var(--dark);color:var(--dark-ink);padding:clamp(88px,11vw,160px) 0 clamp(64px,8vw,104px)}}
.close h2{{font-size:clamp(48px,9vw,140px);line-height:.92;margin:0 0 clamp(40px,6vw,72px);max-width:12ch}}
.close-grid{{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);gap:40px;align-items:end}}
.close ul{{list-style:none;margin:0;padding:0}}
.close li{{display:grid;grid-template-columns:120px 1fr;gap:16px;padding:16px 0;border-top:1px solid color-mix(in oklab,var(--dark-ink) 22%,transparent);font-size:19px;font-weight:600}}
.close li span{{font-size:14px;font-weight:400;opacity:.75;padding-top:3px}}
.close a{{color:var(--dark-ink);overflow-wrap:anywhere}}
.close a.btn-inv,.btn-inv{{background:var(--dark-ink);color:var(--dark);border-color:var(--dark-ink)}}.btn-inv:hover{{background:color-mix(in oklab,var(--dark-ink) 88%,var(--dark))}}
footer{{padding:28px clamp(20px,5vw,56px) 96px;text-align:center;color:var(--soft);font-size:13.5px}}
.dock{{display:none}}

/* scroll-driven motion: only where the browser supports it; content is visible by default */
@supports (animation-timeline: view()) {{
  .rv{{animation:rv linear both;animation-timeline:view();animation-range:entry 5% cover 28%}}
  @keyframes rv{{from{{opacity:0;transform:translateY(32px)}}to{{opacity:1;transform:none}}}}
  .band{{animation:band linear both;animation-timeline:view();animation-range:entry 0% cover 50%}}
  @keyframes band{{from{{clip-path:inset(0 8% 0 8% round 28px)}}to{{clip-path:inset(0 0 0 0 round 0)}}}}
  .band img,.g img,.hs-media img{{animation:settle linear both;animation-timeline:view()}}
  @keyframes settle{{from{{transform:scale(1.16)}}to{{transform:scale(1)}}}}
  .hp-media img{{animation:drift linear both;animation-timeline:scroll(root);animation-range:0 100svh}}
  @keyframes drift{{to{{transform:scale(1.12) translateY(5%)}}}}
  .close h2{{animation:big linear both;animation-timeline:view();animation-range:entry 0% cover 40%}}
  @keyframes big{{from{{opacity:.2;transform:translateX(-4%)}}to{{opacity:1;transform:none}}}}
}}
@media (prefers-reduced-motion:reduce){{*,*::before,*::after{{animation:none!important;transition:none!important}}.kin .w > span{{transform:none}}.lit span{{color:var(--ink)}}}}
@media (max-width:860px){{
  .nav nav a:not(.btn){{display:none}}
  .hero-split{{grid-template-columns:minmax(0,1fr)}}.hs-media{{order:-1;aspect-ratio:4/3}}
  .ctas .btn{{flex:1 1 auto}}
  .svc-rows li{{grid-template-columns:minmax(0,1fr);gap:6px}}
  .svc-sticky{{grid-template-columns:minmax(0,1fr)}}.svc-sticky .sec{{position:static}}
  .svc-cols ul{{grid-template-columns:minmax(0,1fr)}}
  .gallery{{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}}.gallery figure:first-child{{grid-column:1/-1;aspect-ratio:4/3}}
  .close-grid{{grid-template-columns:minmax(0,1fr)}}.close li{{grid-template-columns:90px 1fr;font-size:17px}}
  .dock{{display:flex;position:fixed;left:12px;right:12px;bottom:12px;z-index:50;box-shadow:0 12px 30px -10px rgb(0 0 0 / .45)}}
}}
"""
    js = """
document.querySelectorAll('.kin').forEach(function(h){var i=0;h.innerHTML=h.textContent.trim().split(/\\s+/).map(function(w){return '<span class="w"><span style="--i:'+(i++)+'">'+w.replace(/&/g,'&amp;').replace(/</g,'&lt;')+'</span></span>'}).join(' ')});
(function(){var ps=[].slice.call(document.querySelectorAll('.lit'));if(!ps.length)return;
if(matchMedia('(prefers-reduced-motion: reduce)').matches){ps.forEach(function(p){[].forEach.call(p.children,function(s){s.classList.add('on')})});return}
var tick=false;function run(){tick=false;var vh=innerHeight;ps.forEach(function(p){var r=p.getBoundingClientRect(),k=(vh*.82-r.top)/(r.height+vh*.3);k=Math.max(0,Math.min(1,k));var n=Math.round(k*p.children.length);for(var i=0;i<p.children.length;i++)p.children[i].classList.toggle('on',i<n)})}
addEventListener('scroll',function(){if(!tick){tick=true;requestAnimationFrame(run)}},{passive:true});addEventListener('resize',run);run()})();
"""
    nav_cta = f'<a class="btn" href="{E(first[1])}"{rel(first[1])}>{E("Call" if first[1].startswith("tel") else first[0])}</a>'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>{name} (concept preview, simple version)</title>
<style>{css}</style>
</head>
<body>
<div class="concept" role="note">Concept preview made by {AUTHOR}. Not the official website of {name}. <a href="../">See the bold version</a></div>
<header class="nav"><div class="wrap">
  <a href="#" style="text-decoration:none" aria-label="{name}">{brand}</a>
  <nav aria-label="Sections"><a href="#services">Services</a><a href="#contact">Contact</a>{nav_cta}</nav>
</div></header>
<main>
{hero}
{statement}
{services}
{band}
{info_html}
{gallery}
{close}
</main>
<footer>{name}{(" · " + E(b["address"])) if b.get("address") else ""}<br>Concept preview by {AUTHOR}, Issachar Solutions. Details from the business's current public website.</footer>
<a class="btn dock" href="{E(first[1])}"{rel(first[1])}>{E(first[0])}</a>
<script>{js}</script>
</body>
</html>
"""


if __name__ == "__main__":
    import optimize_images
    for b in B:
        out = ROOT / b["slug"] / "pro" / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(b), encoding="utf-8")
        optimize_images.run(str(out))  # small WebP via wsrv.nl, or pages load slowly
        print("wrote", out.relative_to(ROOT))
