# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import content_data as c

ROOT = os.path.dirname(__file__)

def val(p, key):
    """A property's override for a shared content_data value, or the shared value."""
    return (p or {}).get("overrides", {}).get(key, getattr(c, key))

def ph(img_path, label, alt, big=False):
    """Photo placeholder block: shows real image if present, graceful fallback if not."""
    return f'''<div class="ph">
      <div class="ph-fallback">{c.ICONS['camera']}<div>{label}</div></div>
      <img src="{img_path}" alt="{alt}" loading="lazy">
    </div>'''

def nav(active_root, rel="", p=None):
    items = [
        ("Dining", "dining"), ("Hikes", "hikes"), ("Spiritual Sites", "spiritual"),
        ("Points of Interest", "poi"), ("Scenic Drives", "drives"), ("Shopping", "shopping"),
        ("Guest Tips", "tips"),
    ]
    links = "".join(f'<a href="#{anchor}">{label}</a>' for label, anchor in items)
    home_href = "#stay" if active_root else f"{rel}index.html"
    return f'''<header class="nav">
    <div class="wrap">
      {brand_html(p, rel)}
      <nav class="navlinks">
        <a class="home-link active" href="{home_href}">Your Stay</a>
        {links}
      </nav>
    </div>
  </header>'''

def brand_html(p=None, rel=""):
    b = val(p, "BRAND")
    href = b.get("href") or f"{rel}index.html"
    return f'<a class="brand" href="{href}"><span class="brand-mark">{b["mark"]}</span>{b["name"]}</a>'

def card_grid(items, img_dir):
    cards = []
    for it in items:
        slug = it["name"].lower().replace("&","and").replace("'","")
        slug = "".join(ch if ch.isalnum() else "-" for ch in slug)
        slug = "-".join(filter(None, slug.split("-")))
        tags = "".join(f'<span class="tag">{t}</span>' for t in it["tags"])
        img_src = it.get("img") or f"../assets/img/sedona/{img_dir}/{slug}.jpg"
        cards.append(f'''<div class="card">
        <div class="ph" style="border-radius:0;aspect-ratio:16/11;">
          <div class="ph-fallback">{c.ICONS['camera']}<div>{it['name']}</div></div>
          <img src="{img_src}" alt="{it['name']}" loading="lazy">
        </div>
        <div class="badge">{c.ICONS['pin']}<span>{it['time']}</span></div>
        <div class="card-body">
          <h3>{it['name']}</h3>
          <div class="tags">{('<span class="tag" style="background:transparent;color:var(--accent-dark);padding-left:0;font-weight:700;">'+it['tag']+'</span>')}</div>
          <p>{it['desc']}</p>
          <div class="tags">{tags}</div>
        </div>
      </div>''')
    return f'<div class="card-grid">{"".join(cards)}</div>'

def section(kicker, heading, accent_word, lede, intro, tip, items, img_dir, anchor, alt=False):
    return f'''<section id="{anchor}" class="section{' alt' if alt else ''}">
    <div class="wrap">
      <div class="section-head">
        <div class="section-kicker">{c.ICONS['pin']}{kicker}</div>
        <h2>{heading} <span class="italic-accent">{accent_word}</span></h2>
        <p>{lede}</p>
        <div class="divider"></div>
      </div>
      <p style="max-width:760px;margin:0 auto 28px;color:var(--muted);text-align:center;">{intro}</p>
      <div class="tip-box">
        <div class="star">{c.ICONS['star']}</div>
        <div><h4>Insider Tip</h4><p>{tip}</p></div>
      </div>
      {card_grid(items, img_dir)}
    </div>
  </section>'''

def guest_tips_section(p=None):
    cards = "".join(f'<div class="rule-card"><h4>{t["h"]}</h4><p>{t["p"]}</p></div>' for t in val(p, "GUEST_TIPS"))
    return f'''<section id="tips" class="section alt">
    <div class="wrap">
      <div class="section-head">
        <div class="section-kicker">{c.ICONS['star']}Before You Go</div>
        <h2>Guest <span class="italic-accent">Tips</span></h2>
        <p>Everything else worth knowing to make the most of your stay in Sedona.</p>
        <div class="divider"></div>
      </div>
      <div class="rules-grid">{cards}</div>
    </div>
  </section>'''

def footer(p=None):
    b = val(p, "BRAND")
    return f'''<footer>
    <div class="wrap">
      <div class="brand"><span class="brand-mark">{b["mark"]}</span>{b["name"]}</div>
      <p>{val(p, "ADDRESS")}</p>
      <p>Questions about your stay? Email <a href="mailto:{c.CONTACT_EMAIL}">{c.CONTACT_EMAIL}</a></p>
      <p class="legal">An independently published guest guide for {val(p, "GUIDE_FOR")}. Not affiliated with Airbnb. Hours, prices, and details for third-party businesses are approximate and may change — please confirm directly before visiting. Updated June 2026.</p>
      <p class="legal">Local-guide photos courtesy of Wikimedia Commons contributors, used under their respective free licenses.</p>
    </div>
  </footer>'''

def property_home_section(p):
    stats = "".join(f'<div class="stat-box"><div class="label">{l}</div><div class="value">{v}</div></div>' for l, v in p["stats"])
    amenities = "".join(f"<li>{a}</li>" for a in p["amenities"])
    rules = "".join(f'<div class="rule-card"><h4>{r["h"]}</h4><p>{r["p"]}</p></div>' for r in val(p, "PROPERTY_RULES"))
    if p.get("photos"):
        photos = "".join(ph(url, label, label) for url, label in p["photos"])
    else:
        photos = "".join([
            ph(f"../assets/img/{p['slug']}/exterior.jpg", "Add exterior.jpg", f"{p['name']} exterior"),
            ph(f"../assets/img/{p['slug']}/living-room.jpg", "Add living-room.jpg", f"{p['name']} living room"),
            ph(f"../assets/img/{p['slug']}/hot-tub.jpg", "Add hot-tub.jpg", f"{p['name']} hot tub"),
            ph(f"../assets/img/{p['slug']}/bedroom.jpg", "Add bedroom.jpg", f"{p['name']} bedroom"),
            ph(f"../assets/img/{p['slug']}/kitchen.jpg", "Add kitchen.jpg", f"{p['name']} kitchen"),
        ])
    wifi_net, wifi_pw = val(p, "WIFI_NETWORK"), val(p, "WIFI_PASSWORD")
    wifi = (f'''<div class="row"><b>WiFi Network:</b> <code>{wifi_net}</code></div>
        <div class="row"><b>WiFi Password:</b> <code>{wifi_pw}</code></div>''' if wifi_net else "")
    return f'''<section id="stay" class="section">
    <div class="wrap">
      <div class="section-head">
        <div class="section-kicker">{c.ICONS['home']}Your Home</div>
        <h2>About <span class="italic-accent">{p['name']}</span></h2>
        <p>{p['tagline']}</p>
        <div class="divider"></div>
      </div>
      <div class="photo-grid">{photos}</div>
      <p style="max-width:760px;margin:0 auto 32px;color:var(--ink);">{p['overview']}</p>
      <div class="stat-grid">{stats}</div>
      <div class="info-card" id="entry">
        {wifi}
        <div class="row"><b>Check-in:</b> {p['checkin']} &nbsp;·&nbsp; <b>Check-out:</b> {p['checkout']}</div>
        <div class="row"><b>Entry:</b> {p['entry']}</div>
        <div class="row"><b>Sleeping arrangements:</b> {p['rooms_note']}</div>
      </div>
      <div class="amenities-box" style="margin-bottom:24px;">
        <h4>Amenities Highlights</h4>
        <ul class="amenities-list">{amenities}</ul>
      </div>
      <div class="parking-box" id="parking" style="margin-bottom:32px;">
        <div class="parking-spot">{p['parking_spot']}</div>
        <p><b>Parking:</b> {p['parking_note']}</p>
      </div>{walk_map_box(p)}
      <div class="section-head" style="margin-bottom:24px;">
        <h3 style="font-size:1.3rem;">House Rules</h3>
      </div>
      <div class="rules-grid">{rules}</div>
    </div>
  </section>'''

def walk_map_box(p):
    """Optional card with a map of places within walking distance: an embedded
    Google My Maps map if walk_map has "embed", plus a button to open it in Google Maps."""
    m = p.get("walk_map")
    if not m:
        return ""
    frame = f'''
        <div class="walk-map-frame">
          <iframe src="{m['embed'].replace('&', '&amp;')}" title="{m['title']} map" loading="lazy" allowfullscreen referrerpolicy="no-referrer-when-downgrade"></iframe>
        </div>''' if m.get("embed") else ""
    return f'''
      <div class="walk-map{' has-embed' if frame else ''}" id="walk-map">
        <div class="walk-map-head">
          <div class="walk-map-ico">{c.ICONS['pin']}</div>
          <div class="walk-map-text">
            <h4>{m['title']}</h4>
            <p>{m['text']}</p>
          </div>
        </div>{frame}
        <a class="btn" href="{m['url']}" target="_blank" rel="noopener">{c.ICONS['directions']}Open in Google Maps</a>
      </div>'''

def quick_card(p):
    """Stay essentials right under the hero: times, WiFi, and one-tap actions."""
    from urllib.parse import quote
    addr = val(p, "ADDRESS").replace(" · ", ", ")
    maps = "https://www.google.com/maps/search/?api=1&query=" + quote(addr)
    wifi_net, wifi_pw = val(p, "WIFI_NETWORK"), val(p, "WIFI_PASSWORD")
    wifi = f'''<div class="qc-wifi">
        <div class="ico">{c.ICONS['wifi']}</div>
        <div class="qc-wifi-text"><div class="qc-label">WiFi · {wifi_net}</div><code>{wifi_pw}</code></div>
        <button class="qc-copy" type="button" data-copy="{wifi_pw}">Copy</button>
      </div>''' if wifi_net else ""
    def action(href, icon, label, ext=False):
        target = ' target="_blank" rel="noopener"' if ext else ""
        return f'<a href="{href}"{target}><span class="ico">{c.ICONS[icon]}</span>{label}</a>'
    actions = "".join([
        action(maps, "directions", "Directions", ext=True),
        action("#entry", "key", "Entry"),
        action("#parking", "car", "Parking"),
        action(f"mailto:{c.CONTACT_EMAIL}", "mail", "Email Host"),
    ])
    return f'''<section class="quick" aria-label="House essentials">
    <div class="wrap">
      <div class="quick-card">
        <div class="qc-title">{c.ICONS['home']}House Essentials</div>
        <div class="qc-times">
          <div><div class="qc-label">Check-in from</div><div class="qc-value">{p['checkin']}</div></div>
          <div class="qc-sep"></div>
          <div><div class="qc-label">Check-out by</div><div class="qc-value">{p['checkout']}</div></div>
        </div>
        {wifi}
        <div class="qc-actions">{actions}</div>
      </div>
    </div>
  </section>'''

def page_head(title, desc, theme=None):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Playfair+Display:ital,wght@0,700;1,600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/css/style.css">
</head>
<body{f' class="theme-{theme}"' if theme else ''}>'''

def build_property_page(p):
    hero = f'''<section class="hero">
    <div class="hero-inner">
      <div class="hero-badge">{val(p, "ADDRESS")}</div>
      <h1>Your Sedona <span class="italic-accent">{p['title_word']}</span></h1>
      <p class="lede">{p['tagline']}</p>
      <a class="btn" href="#stay">{c.ICONS['arrow']}Explore Your Guide</a>
    </div>
  </section>'''
    body = "\n".join([
        nav(active_root=True, rel="../", p=p),
        hero,
        quick_card(p),
        property_home_section(p),
        section("Eat &amp; Drink", "Local", "Dining", "Where to eat, from walkable cafes to the best reservation in town.", val(p, "DINING_INTRO"), val(p, "DINING_TIP"), val(p, "DINING"), "dining", "dining", alt=True),
        section("On Foot", "Sedona", "Hikes", "Red rock trails for every energy level, all within a short drive.", val(p, "HIKES_INTRO"), val(p, "HIKES_TIP"), val(p, "HIKES"), "hikes", "hikes"),
        section("Sacred Ground", "Vortexes &amp;", "Spiritual Sites", "Four famous energy vortexes, plus two quieter places for reflection.", val(p, "SPIRITUAL_INTRO"), val(p, "SPIRITUAL_TIP"), val(p, "SPIRITUAL"), "spiritual", "spiritual", alt=True),
        section("Worth The Detour", "Points of", "Interest", "State parks, ancient ruins, and only-in-Sedona experiences.", val(p, "POI_INTRO"), val(p, "POI_TIP"), val(p, "POI"), "poi", "poi"),
        section("Behind The Wheel", "Scenic", "Drives", "Big views without leaving the car — from a quick loop to a half-day out-and-back.", val(p, "DRIVES_INTRO"), val(p, "DRIVES_TIP"), val(p, "DRIVES"), "drives", "drives", alt=True),
        section("Browse &amp; Buy", "Sedona", "Shopping", "Art villages, crystal shops, and Native American trading posts.", val(p, "SHOPPING_INTRO"), val(p, "SHOPPING_TIP"), val(p, "SHOPPING"), "shopping", "shopping"),
        guest_tips_section(p),
        footer(p),
        '<script src="../assets/js/main.js"></script>',
        "</body></html>",
    ])
    html = page_head(f"{p['name']} Guest Guide | Sedona, AZ", f"Guest guide for {p['name']} in Sedona, Arizona — house info, dining, hikes, spiritual sites, points of interest, scenic drives, and shopping.", p.get("theme")) + "\n" + body
    out_dir = os.path.join(ROOT, p["slug"])
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "index.html"), "w") as f:
        f.write(html)
    print("wrote", p["slug"] + "/index.html", len(html), "bytes")

def build_landing():
    def pcard(p):
        cover = p["photos"][0][0] if p.get("photos") else f"assets/img/{p['slug']}/exterior.jpg"
        theme = f" theme-{p['theme']}" if p.get("theme") else ""
        return f'''<div class="property-card{theme}">
        <div class="ph" style="border-radius:0;">
          <div class="ph-fallback">{c.ICONS['camera']}<div>{p['name']}</div></div>
          <img src="{cover}" alt="{p['name']}" loading="lazy">
        </div>
        <div class="pc-body">
          <h3>{p['name']}</h3>
          <div class="pc-meta">{p['stats'][0][1]} Bedroom · {p['stats'][1][1]} Bath · Sleeps {p['stats'][2][1]}</div>
          <p class="desc">{p['tagline']}</p>
          <a class="btn" href="{p['slug']}/index.html">{c.ICONS['arrow']}View Guide</a>
        </div>
      </div>'''
    nav_html = f'''<header class="nav">
    <div class="wrap">
      {brand_html(c.LANDING)}
    </div>
  </header>'''
    hero = f'''<section class="hero landing-hero">
    <div class="hero-inner">
      <div class="hero-badge">{val(c.LANDING, "ADDRESS")}</div>
      <h1>Welcome To <span class="italic-accent">Sedona</span></h1>
      <p class="lede">{c.LANDING["lede"]}</p>
      <a class="btn ghost" href="#properties">{c.ICONS['arrow']}Choose Your Guide</a>
    </div>
  </section>'''
    body = "\n".join([
        nav_html, hero,
        f'''<section id="properties" class="section">
        <div class="wrap">
          <div class="section-head">
            <div class="section-kicker">{c.ICONS['home']}Your Stay</div>
            <h2>Which <span class="italic-accent">Casa</span> Is Yours?</h2>
            <p>Each home has its own dedicated guide with check-in details, WiFi, amenities, and the full Sedona local guide.</p>
            <div class="divider"></div>
          </div>
        </div>
        <div class="property-grid">{"".join(pcard(p) for p in c.LANDING["properties"])}</div>
      </section>''',
        footer(c.LANDING),
        '<script src="assets/js/main.js"></script>',
        "</body></html>",
    ])
    html = page_head(f"{val(c.LANDING, 'BRAND')['name']} | Guest Guide", f"Guest guide hub for {c.LANDING['guide_names']} in Sedona, Arizona.").replace('href="../assets', 'href="assets') + "\n" + body
    with open(os.path.join(ROOT, "index.html"), "w") as f:
             f.write(html)
    print("wrote index.html", len(html), "bytes")

if __name__ == "__main__":
    build_landing()
    build_property_page(c.CASITA)
    build_property_page(c.CASA)
    build_property_page(c.CASAVERDE)
