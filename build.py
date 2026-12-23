# -*- coding: utf-8 -*-
import os, sys, re, json, html, math
import xml.etree.ElementTree as ET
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
      <button class="nav-search" type="button" aria-label="Search this guide" aria-controls="search">{c.ICONS['search']}<span>Search</span></button>
      <nav class="navlinks">
        <a class="home-link active" href="{home_href}">Your Stay</a>
        {links}
      </nav>
    </div>
  </header>'''

def brand_html(p=None, rel=""):
    b = val(p, "BRAND")
    href = b.get("href") or f"{rel}index.html"
    mark = (f'<img class="brand-logo" src="{rel}{b["logo"]}" alt="">' if b.get("logo")
            else f'<span class="brand-mark">{b["mark"]}</span>')
    return f'<a class="brand" href="{href}">{mark}{b["name"]}</a>'

def slugify(text):
    text = re.sub(r"<[^>]+>", "", html.unescape(text)).lower().replace("&", "and").replace("'", "")
    return "-".join(filter(None, "".join(ch if ch.isalnum() else "-" for ch in text).split("-")))

def plain(text):
    """Text without HTML tags, for the search index."""
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", text))).strip()

def card_grid(items, img_dir):
    cards = []
    for it in items:
        slug = it["name"].lower().replace("&","and").replace("'","")
        slug = "".join(ch if ch.isalnum() else "-" for ch in slug)
        slug = "-".join(filter(None, slug.split("-")))
        tags = "".join(f'<span class="tag">{t}</span>' for t in it["tags"])
        img_src = it.get("img") or f"../assets/img/sedona/{img_dir}/{slug}.jpg"
        cards.append(f'''<div class="card" id="{img_dir}-{slugify(it['name'])}">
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
    cards = "".join(f'<div class="rule-card" id="tip-{slugify(t["h"])}">{card_link("tip-" + slugify(t["h"]))}<h4>{t["h"]}</h4><p>{t["p"]}</p></div>' for t in val(p, "GUEST_TIPS"))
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

def footer(p=None, rel=""):
    b = val(p, "BRAND")
    host = (f'''
      <a class="host" href="{rel}index.html"><img src="{rel}{c.VEEDU_LOGO}" alt="Veedu Stays" width="64" height="64"><span>Hosted by Veedu Stays</span></a>'''
            if p is not c.LANDING else "")
    # Home pages show the Veedu logo once, in the "Hosted by" line; the home keeps its own mark here.
    mark = (f'<img class="brand-logo" src="{rel}{b["logo"]}" alt="">' if b.get("logo") and not host
            else f'<span class="brand-mark">{b["mark"]}</span>')
    return f'''<footer>
    <div class="wrap">
      <div class="brand">{mark}{b["name"]}</div>{host}{'<p class="signoff">Enjoy your stay! &mdash; Veedu</p>' if host else ""}
      <p>{val(p, "ADDRESS")}</p>
      <p>Questions about your stay? Text us at <a href="sms:{c.CONTACT_TEL}">{c.CONTACT_PHONE}</a> (preferred) or email <a href="mailto:{c.CONTACT_EMAIL}">{c.CONTACT_EMAIL}</a></p>
      <p class="legal">An independently published guest guide for {val(p, "GUIDE_FOR")}. Not affiliated with Airbnb. Hours, prices, and details for third-party businesses are approximate and may change — please confirm directly before visiting. Updated June 2026.</p>
      <p class="legal">Local-guide photos courtesy of Wikimedia Commons contributors, used under their respective free licenses.</p>
    </div>
  </footer>'''

def property_home_section(p):
    stats = "".join(f'<div class="stat-box"><div class="label">{l}</div><div class="value">{v}</div></div>' for l, v in p["stats"])
    amenities = "".join(f"<li>{a}</li>" for a in p["amenities"])
    rules = "".join(f'<div class="rule-card" id="rule-{slugify(r["h"])}">{card_link("rule-" + slugify(r["h"]))}<h4>{r["h"]}</h4><p>{r["p"]}</p></div>' for r in val(p, "PROPERTY_RULES"))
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
    wifi_net, wifi_pw, wifi_backup = val(p, "WIFI_NETWORK"), val(p, "WIFI_PASSWORD"), val(p, "WIFI_BACKUP")
    backup = (f'''
        <div class="row"><b>Backup WiFi Network:</b> <code>{wifi_backup}</code> (same password)</div>''' if wifi_backup else "")
    wifi = (f'''<div class="row"><b>WiFi Network:</b> <code>{wifi_net}</code></div>
        <div class="row"><b>WiFi Password:</b> <code>{wifi_pw}</code></div>{backup}''' if wifi_net else "")
    lockbox = f'''
        <div class="row" id="lockbox"><b>Lockbox:</b> {p['lockbox']}</div>''' if p.get("lockbox") else ""
    lock = ""
    if p.get("lock_steps"):
        note = f'<p class="steps-note">{p["lock_note"]}</p>' if p.get("lock_note") else ""
        lock = f'\n        <ol class="steps">{"".join(f"<li>{s}</li>" for s in p["lock_steps"])}</ol>{note}'
    checkout = ""
    if p.get("checkout_steps"):
        checkout = f'''
      <div class="checkout-box" id="checkout">
        <h4>{c.ICONS['check']}Check-out by {p['checkout']}</h4>
        <ol class="steps">{"".join(f"<li>{s}</li>" for s in p["checkout_steps"])}</ol>
      </div>'''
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
        <div class="row"><b>Entry:</b> {p['entry']}</div>{lock}{lockbox}
        <div class="row"><b>Sleeping arrangements:</b> {p['rooms_note']}</div>
      </div>{checkout}
      <div class="amenities-box" id="amenities" style="margin-bottom:24px;">
        <h4>Amenities Highlights</h4>
        <ul class="amenities-list">{amenities}</ul>
      </div>
      <div class="parking-box" id="parking" style="margin-bottom:32px;">
        <div class="parking-spot">{p['parking_spot']}</div>
        <p><b>Parking:</b> {p['parking_note']}</p>
      </div>{walk_map_box(p)}{howtos_box(p)}
      <div class="section-head" style="margin-bottom:24px;">
        <h3 style="font-size:1.3rem;">House Rules</h3>
      </div>
      <div class="rules-grid">{rules}</div>
    </div>
  </section>'''

def card_link(cid):
    """Small button that copies a direct link to this card (guide URL + #id)."""
    return (f'<button class="card-link" type="button" data-link="{cid}" aria-label="Copy a link to this card" '
            f'title="Copy link">{c.ICONS["link"]}</button>')

def howtos_box(p):
    """'How do I...' cards for the house: hot tub, coffee maker, A/C, TV, ..."""
    if not p.get("howtos"):
        return ""
    cards = []
    for h in p["howtos"]:
        steps = f'<ol class="steps">{"".join(f"<li>{s}</li>" for s in h["steps"])}</ol>' if h.get("steps") else ""
        note = f'<p>{h["p"]}</p>' if h.get("p") else ""
        intro = f'<p>{h["intro"]}</p>' if h.get("intro") else ""
        if h.get("photos"):
            intro += '<div class="howto-photos">' + "".join(
                f'<figure><img src="../{src}" alt="{cap}" loading="lazy"><figcaption>{cap}</figcaption></figure>'
                for src, cap in h["photos"]) + '</div>'
        alert = f'<div class="howto-alert">{h["alert"]}</div>' if h.get("alert") else ""
        if h.get("fix"):
            title, fix_steps = h["fix"]
            alert += (f'<div class="howto-fix"><h5>{title}</h5>'
                      f'<ol class="steps">{"".join(f"<li>{x}</li>" for x in fix_steps)}</ol></div>')
        wide = " wide" if h.get("wide") else ""
        cid = "howto-" + slugify(h["h"])
        cards.append(f'<div class="howto-card{wide}" id="{cid}">{card_link(cid)}<h4><span class="ico">{c.ICONS[h["icon"]]}</span>{h["h"]}</h4>{intro}{steps}{alert}{note}</div>')
    return f'''
      <div class="section-head" id="howto" style="margin-bottom:24px;">
        <h3 style="font-size:1.3rem;">Around the House</h3>
        <p>Quick how-tos for the things guests ask about most.</p>
      </div>
      <div class="howto-grid" style="margin-bottom:40px;">{"".join(cards)}</div>'''

# Pin colours for the walking map, by KML folder (category) name.
WALK_COLORS = {
    "Restaurants": "#D9502F", "Food Trucks & Casual": "#E8912D", "Bars & Wine": "#8E44AD",
    "Coffee & Treats": "#8B5E34", "Shopping & Gear": "#2E7FD1", "Groceries & Essentials": "#159AA8",
    "Wellness & Spas": "#C2367A", "Hikes & Parks": "#4E8A1F", "Points of Interest": "#475569",
}

# Walk-time estimate: straight-line distance from the house, plus WALK_DETOUR for
# following streets, at WALK_M_PER_MIN (80 m/min is an easy ~3 mph). Places over
# LONG_WALK_MIN minutes are tagged "Longer walk".
WALK_DETOUR = 1.3
WALK_M_PER_MIN = 80
LONG_WALK_MIN = 25

def walk_estimate(home, lat, lng):
    """(miles, minutes) for an approximate walk from home to lat/lng."""
    p1, p2 = math.radians(home["lat"]), math.radians(lat)
    dp, dl = p2 - p1, math.radians(lng - home["lng"])
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    meters = 2 * 6371000 * math.asin(math.sqrt(a)) * WALK_DETOUR
    mins = meters / WALK_M_PER_MIN
    mins = max(1, round(mins)) if mins < 10 else int(5 * round(mins / 5))  # 1-min steps up to 10, then 5s
    return meters / 1609.344, mins

def load_walk_places(kml_path, home, notes=None):
    """Read places from a KML file (e.g. a Google My Maps export).
    Each <Folder> is a category; Home/Property folders are skipped (the house pin comes from walk_map["home"])."""
    ns = {"k": "http://www.opengis.net/kml/2.2"}
    root = ET.parse(os.path.join(ROOT, kml_path)).getroot()
    places = []
    for folder in root.iter("{%s}Folder" % ns["k"]):
        cat = re.sub(r"\s*\(\d+\)\s*$", "", folder.findtext("k:name", "", ns)).strip()
        if cat.lower().startswith("home"):
            continue
        for pm in folder.findall("k:Placemark", ns):
            coords = (pm.findtext(".//k:coordinates", "", ns) or "").strip()
            if not coords:
                continue
            lng, lat = [float(x) for x in coords.split(",")[:2]]
            fields = {k.strip(): html.unescape(v).strip() for k, v in
                      re.findall(r"<b>(.*?):</b>\s*(.*?)(?:<br\s*/?>|$)", pm.findtext("k:description", "", ns) or "")}
            miles, mins = walk_estimate(home, lat, lng)
            places.append({
                "name": pm.findtext("k:name", "", ns).strip(),
                "cat": cat,
                "kind": fields.get("Category", "").split("—")[-1].strip(),
                "miles": round(miles, 1),
                "dist": miles,
                "mins": mins,
                "long": mins > LONG_WALK_MIN,
                "note": (notes or {}).get(pm.findtext("k:name", "", ns).strip(), fields.get("Notes", "")),
                "address": (pm.findtext("k:address", "", ns) or fields.get("Address", "")).strip(),
                "lat": lat, "lng": lng,
            })
    places.sort(key=lambda x: x["dist"])
    for i, pl in enumerate(places):
        pl["id"] = i
    return places

def walk_map_box(p):
    """Optional card with an interactive OpenStreetMap (Leaflet) map of the places
    in walk_map["kml"], with category filters and a list sorted by walking time."""
    m = p.get("walk_map")
    if not m:
        return ""
    places = load_walk_places(m["kml"], m["home"], m.get("notes"))
    cats = [k for k in WALK_COLORS if any(pl["cat"] == k for pl in places)]
    cats += sorted({pl["cat"] for pl in places} - set(cats))
    color = lambda cat: WALK_COLORS.get(cat, "#64748B")
    esc = html.escape
    chips = [f'<button type="button" class="wm-chip active" data-cat="">All <span>{len(places)}</span></button>']
    chips += [f'<button type="button" class="wm-chip" data-cat="{esc(k)}"><i style="background:{color(k)}"></i>{esc(k)} '
              f'<span>{sum(pl["cat"] == k for pl in places)}</span></button>' for k in cats]
    items = "".join(
        f'''<li data-cat="{esc(pl['cat'])}"><button type="button" data-id="{pl['id']}">
            <i style="background:{color(pl['cat'])}"></i>
            <span class="wm-name">{esc(pl['name'])}<small>{esc(pl['kind'] or pl['cat'])}{'<em class="wm-long">Longer walk</em>' if pl['long'] else ''}</small></span>
            <span class="wm-walk">~{pl['mins']} min<small>{pl['miles']:.1f} mi</small></span>
          </button></li>''' for pl in places)
    data = {"home": m["home"], "colors": {k: color(k) for k in cats},
            "places": [{k: pl[k] for k in ("id", "name", "cat", "kind", "miles", "mins", "long", "note", "address", "lat", "lng")} for pl in places]}
    return f'''
      <link rel="stylesheet" href="../assets/vendor/leaflet/leaflet.css">
      <div class="walk-map has-map" id="walk-map">
        <div class="walk-map-head">
          <div class="walk-map-ico">{c.ICONS['pin']}</div>
          <div class="walk-map-text">
            <h4>{m['title']}</h4>
            <p>{m['text']}</p>
          </div>
        </div>
        <div class="wm-chips" role="group" aria-label="Show places by type">{"".join(chips)}</div>
        <div class="wm-map-wrap">
          <div class="wm-map" id="wm-map" role="region" aria-label="Map of places within walking distance"></div>
          <div class="wm-hint">Tap the map to move around</div>
        </div>
        <ul class="wm-list">{items}</ul>
        <p class="wm-note">Walk times are estimates: straight-line distance plus about 30% for streets, at an easy 3&nbsp;mph. Your route may be longer, and some trails climb.</p>
        <script>window.WALK_MAP = {json.dumps(data, ensure_ascii=False).replace("</", "<\\/")};</script>
      </div>'''

def quick_card(p):
    """Stay essentials right under the hero: times, WiFi, and one-tap actions."""
    from urllib.parse import quote
    addr = val(p, "ADDRESS").replace(" · ", ", ")
    maps = "https://www.google.com/maps/search/?api=1&query=" + quote(addr)
    wifi_net, wifi_pw, wifi_backup = val(p, "WIFI_NETWORK"), val(p, "WIFI_PASSWORD"), val(p, "WIFI_BACKUP")
    backup = f'<div class="qc-sub">Backup network: {wifi_backup} (same password)</div>' if wifi_backup else ""
    lockbox = f'''<div class="qc-wifi qc-lockbox">
        <div class="ico">{c.ICONS['key']}</div>
        <div class="qc-wifi-text"><div class="qc-label">Lockbox</div><div class="qc-text">{p['lockbox']}</div></div>
      </div>''' if p.get("lockbox") else ""
    wifi = f'''<div class="qc-wifi">
        <div class="ico">{c.ICONS['wifi']}</div>
        <div class="qc-wifi-text"><div class="qc-label">WiFi · {wifi_net}</div><code>{wifi_pw}</code>{backup}</div>
        <button class="qc-copy" type="button" data-copy="{wifi_pw}">Copy</button>
      </div>''' if wifi_net else ""
    def action(href, icon, label, ext=False):
        target = ' target="_blank" rel="noopener"' if ext else ""
        return f'<a href="{href}"{target}><span class="ico">{c.ICONS[icon]}</span>{label}</a>'
    actions = "".join([
        action(maps, "directions", "Directions", ext=True),
        action("#entry", "key", "Entry"),
        action("#parking", "car", "Parking"),
        action("#howto", "spa", "How-Tos") if p.get("howtos") else "",
        action(f"sms:{c.CONTACT_TEL}", "message", "Text Host"),
        action(f"mailto:{c.CONTACT_EMAIL}", "mail", "Email Host"),
    ])
    return f'''<section class="quick" id="essentials" aria-label="House essentials">
    <div class="wrap">
      <div class="quick-card">
        <div class="qc-title">{c.ICONS['home']}House Essentials</div>
        <div class="qc-times">
          <div><div class="qc-label">Check-in from</div><div class="qc-value">{p['checkin']}</div></div>
          <div class="qc-sep"></div>
          <div><div class="qc-label">Check-out by</div><div class="qc-value">{p['checkout']}</div></div>
        </div>
        {wifi}
        {lockbox}
        <div class="qc-actions">{actions}</div>
        <div class="qc-save" hidden>
          <button class="qc-save-btn" type="button">{c.ICONS['download']}Save this guide to your home screen</button>
          <button class="qc-save-close" type="button" aria-label="Hide this tip">&times;</button>
          <div class="qc-save-help" hidden>
            <p class="ios">Tap <b>Share</b> {c.ICONS['share']} in your browser, then <b>Add to Home Screen</b>.</p>
            <p class="android">Open your browser menu <b>&#8942;</b>, then tap <b>Add to Home screen</b> or <b>Install app</b>.</p>
            <p>The guide then opens like an app and works without signal on the trail.</p>
          </div>
        </div>
      </div>
    </div>
  </section>'''

# Home-screen app settings by page theme: (icon file stem, theme colour, background colour).
APP_THEMES = {None: ("traumeri", "#BD5B3A", "#FBF5EC"), "verde": ("casaverde", "#1E7A52", "#F7F9F6"),
              "blue": ("casa", "#2B6CB0", "#F6F8FB"), "landing": ("veedu", "#D72D18", "#FBF5EC")}

def app_head(p, rel):
    """Manifest, icons, and theme colour so the guide can be saved to a phone's home screen.
    p is a property, or None for the landing page (icons only, no manifest)."""
    stem, color, _ = APP_THEMES[p.get("theme") if p else "landing"]
    manifest = f'\n<link rel="manifest" href="manifest.webmanifest">' if p else ""
    title = p["short_name"] if p else val(c.LANDING, "BRAND")["name"]
    return f'''<meta name="theme-color" content="{color}">{manifest}
<link rel="icon" type="image/png" sizes="192x192" href="{rel}assets/icons/{stem}-192.png">
<link rel="apple-touch-icon" href="{rel}assets/icons/{stem}-180.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="{title}">'''

def write_manifest(p):
    stem, color, bg = APP_THEMES[p.get("theme")]
    manifest = {
        "name": f"{p['name']} Guest Guide",
        "short_name": p["short_name"],
        "description": p["tagline"],
        "start_url": "./",
        "scope": "./",
        "display": "standalone",
        "theme_color": color,
        "background_color": bg,
        "icons": [{"src": f"../assets/icons/{stem}-{s}.png", "sizes": f"{s}x{s}", "type": "image/png",
                   "purpose": "any maskable"} for s in (192, 512)],
    }
    with open(os.path.join(ROOT, p["slug"], "manifest.webmanifest"), "w") as f:
        json.dump(manifest, f, indent=2)

# Files every page needs, saved for offline use when the service worker installs.
OFFLINE_FILES = ["index.html", "casita/index.html", "casa/index.html", "casaverde/index.html",
                 "assets/css/style.css", "assets/js/main.js", "assets/js/walkmap.js", "assets/js/pwa.js", "assets/js/search.js",
                 "assets/vendor/leaflet/leaflet.js", "assets/vendor/leaflet/leaflet.css",
                 "assets/icons/traumeri-192.png", "assets/icons/casaverde-192.png",
                 "assets/icons/veedu-192.png", "assets/icons/casa-192.png", "assets/img/veedu-logo.svg"]

def bust_cache(html):
    """Add ?v=<hash> to our CSS and JS links, so browsers fetch them again after a change
    instead of using a copy GitHub Pages told them to keep for 10 minutes."""
    import hashlib
    for path in ("assets/css/style.css", "assets/js/main.js", "assets/js/pwa.js", "assets/js/walkmap.js", "assets/js/search.js"):
        with open(os.path.join(ROOT, path), "rb") as f:
            v = hashlib.sha256(f.read()).hexdigest()[:8]
        html = html.replace(path + '"', f'{path}?v={v}"')
    return html

def write_service_worker():
    """sw.js at the site root, versioned by a hash of the offline files so phones pick up changes."""
    import hashlib
    h = hashlib.sha256()
    for path in OFFLINE_FILES:
        with open(os.path.join(ROOT, path), "rb") as f:
            h.update(f.read())
    with open(os.path.join(ROOT, "assets", "js", "sw.template.js")) as f:
        sw = f.read()
    sw = sw.replace("__VERSION__", h.hexdigest()[:12]).replace("__FILES__", json.dumps(OFFLINE_FILES))
    with open(os.path.join(ROOT, "sw.js"), "w") as f:
        f.write(sw)
    print("wrote sw.js")

# Guide sections with place cards: (label, content key, card id prefix).
CARD_SECTIONS = [("Dining", "DINING", "dining"), ("Hikes", "HIKES", "hikes"), ("Spiritual Sites", "SPIRITUAL", "spiritual"),
                 ("Points of Interest", "POI", "poi"), ("Scenic Drives", "DRIVES", "drives"), ("Shopping", "SHOPPING", "shopping")]

def search_index(p):
    """Everything the search box can find on a home's page. t: title, c: category, k: extra
    words to match, x: text (matched, and shown as a snippet), h: element id to jump to,
    b: walking-map place id, s: shown as a suggestion before the guest types."""
    E = []
    def add(t, c, x="", h=None, k="", s=0, b=None):
        E.append({k2: v for k2, v in dict(t=t, c=c, x=plain(x), h=h, k=k, s=s, b=b).items() if v not in (None, "", 0)})
    net, pw, backup = val(p, "WIFI_NETWORK"), val(p, "WIFI_PASSWORD"), val(p, "WIFI_BACKUP")
    if net:
        add("WiFi password", "Essentials", f"Network {net} · Password {pw}"
            + (f" · Backup network {backup} (same password)" if backup else ""),
            "essentials", "wifi wi-fi internet network password backup hotspot", 1)
    add("Check-in and check-out times", "Essentials", f"Check-in from {p['checkin']} · Check-out by {p['checkout']}",
        "essentials", "time arrive arrival leave departure early late", 1)
    add("Door code and smart lock", "Essentials", p["entry"] + " " + " ".join(p.get("lock_steps", [])),
        "entry", "door code lock keypad key entry get in red x", 1)
    if p.get("lockbox"):
        add("Lockbox", "Essentials", "Lockbox: " + p["lockbox"], "lockbox", "lockbox lock box key spare backup", 1)
    add("Parking", "Essentials", p["parking_note"], "parking", "car park parking spot space vehicle driveway", 1)
    if p.get("checkout_steps"):
        add("Check-out steps", "Essentials", " ".join(p["checkout_steps"]), "checkout", "checkout leaving departure dishes towels beds", 1)
    add("Sleeping arrangements", "Essentials", p["rooms_note"], "entry", "beds bed bedroom sleep sleeper sofa guests")
    add("Amenities", "Essentials", ", ".join(p["amenities"]), "amenities", "features included provided")
    if p.get("walk_map"):
        add("Walking map", "Essentials", p["walk_map"]["text"], "walk-map", "walk walkable nearby map distance", 1)
    add("Text the host", "Essentials", f"Text Veedu Stays at {c.CONTACT_PHONE} — the quickest way to reach us", "sms:" + c.CONTACT_TEL,
        "phone call text sms number contact help host emergency")
    add("Email the host", "Essentials", f"Questions about your stay? Email {c.CONTACT_EMAIL}", "mailto:" + c.CONTACT_EMAIL,
        "contact help message host problem issue")
    for h in p.get("howtos", []):
        add(h["h"], "How-To", " ".join([h.get("intro", "")] + h.get("steps", []) + [h.get("alert", ""), h.get("p", "")]
                     + ([h["fix"][0]] + h["fix"][1] if h.get("fix") else [])),
            "howto-" + slugify(h["h"]), "how to use instructions", 1 if "Hot Tub" in h["h"] else 0)
    for r in val(p, "PROPERTY_RULES"):
        add(r["h"], "House Rules", r["p"], "rule-" + slugify(r["h"]), "rule policy")
    for t in val(p, "GUEST_TIPS"):
        add(t["h"], "Guest Tips", t["p"], "tip-" + slugify(t["h"]), "tip")
    for label, key, prefix in CARD_SECTIONS:
        for it in val(p, key):
            add(it["name"], label, " ".join([it["tag"], it["time"], it["desc"]] + it["tags"]), f"{prefix}-{slugify(it['name'])}")
    m = p.get("walk_map")
    if m:
        for pl in load_walk_places(m["kml"], m["home"], m.get("notes")):
            add(pl["name"], f"Walking map · ~{pl['mins']} min", " ".join(filter(None, [pl["kind"], pl["cat"], pl["note"]])),
                k="walk walkable", b=pl["id"])
    return E

def search_overlay(p):
    data = json.dumps(search_index(p), ensure_ascii=False).replace("</", "<\\/")
    return f'''<div class="search" id="search" hidden role="dialog" aria-modal="true" aria-label="Search this guide">
    <div class="search-panel">
      <div class="search-field">
        {c.ICONS['search']}
        <input type="search" placeholder="Search WiFi, hot tub, tacos, trails…" autocomplete="off" enterkeyhint="search" aria-label="Search this guide">
        <button class="search-close" type="button">Cancel</button>
      </div>
      <div class="search-label">Popular</div>
      <div class="search-results" role="listbox"></div>
      <p class="search-empty" hidden>No matches. Try another word, or <a href="mailto:{c.CONTACT_EMAIL}">email your host</a>.</p>
    </div>
  </div>
  <script>window.GUIDE_SEARCH = {data};</script>'''

def page_head(title, desc, theme=None, extra=""):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Playfair+Display:ital,wght@0,700;1,600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/css/style.css">{extra}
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
    body = "\n".join(filter(None, [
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
        footer(p, "../"),
        search_overlay(p),
        '<script src="../assets/js/main.js"></script>',
        '<script src="../assets/js/search.js"></script>',
        '<script src="../assets/js/pwa.js"></script>',
        ('<script src="../assets/vendor/leaflet/leaflet.js"></script>\n<script src="../assets/js/walkmap.js"></script>'
         if p.get("walk_map") else ""),
        "</body></html>",
    ]))
    html = page_head(f"{p['name']} Guest Guide | Sedona, AZ", f"Guest guide for {p['name']} in Sedona, Arizona — house info, dining, hikes, spiritual sites, points of interest, scenic drives, and shopping.", p.get("theme"), app_head(p, "../")) + "\n" + body
    out_dir = os.path.join(ROOT, p["slug"])
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "index.html"), "w") as f:
        f.write(bust_cache(html))
    write_manifest(p)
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
    guide_links = "".join(f'<a href="{p["slug"]}/index.html">{p.get("short_name", p["name"])}</a>' for p in c.LANDING["properties"])
    nav_html = f'''<header class="nav landing-nav">
    <div class="wrap">
      {brand_html(c.LANDING)}
      <a class="nav-search nav-text" href="sms:{c.CONTACT_TEL}" aria-label="Text Veedu Stays">{c.ICONS['message']}<span>Text Us</span></a>
      <nav class="navlinks" aria-label="Home guides">
        <a class="home-link active" href="#properties">Our Homes</a>
        {guide_links}
      </nav>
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
        '<script src="assets/js/pwa.js"></script>',
        "</body></html>",
    ])
    html = page_head(f"{val(c.LANDING, 'BRAND')['name']} | Guest Guide", f"Guest guide hub for {c.LANDING['guide_names']} in Sedona, Arizona.", extra=app_head(None, "")).replace('href="../assets', 'href="assets') + "\n" + body
    with open(os.path.join(ROOT, "index.html"), "w") as f:
             f.write(bust_cache(html))
    print("wrote index.html", len(html), "bytes")

if __name__ == "__main__":
    build_landing()
    build_property_page(c.CASITA)
    build_property_page(c.CASA)
    build_property_page(c.CASAVERDE)
    write_service_worker()
