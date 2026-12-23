# -*- coding: utf-8 -*-
"""Structured content for the Traumeri Sedona guest guides."""

ICONS = {
    "search": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>',
    "bed": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 19V6M3 13h18v6M21 13v-2a3 3 0 0 0-3-3h-7v5"/><circle cx="7" cy="10" r="2"/></svg>',
    "flame": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22c4 0 7-2.7 7-6.6 0-3.6-2.5-5.7-4-8.4-.5 2-1.6 3-2.7 3.4C12.6 7 11 4.2 8.5 2.5 8.8 6 5 8.6 5 15.4 5 19.3 8 22 12 22z"/></svg>',
    "drop": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2.5s7 7.6 7 12.5a7 7 0 0 1-14 0c0-4.9 7-12.5 7-12.5z"/></svg>',
    "download": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="2" width="12" height="20" rx="2.5"/><path d="M12 7v7M9 11l3 3 3-3M10 18h4"/></svg>',
    "share": '<svg class="inline" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v12M8 7l4-4 4 4"/><path d="M6 11H5a1 1 0 0 0-1 1v8a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-8a1 1 0 0 0-1-1h-1"/></svg>',
    "spa": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M3 14h18v3a3 3 0 0 1-3 3H6a3 3 0 0 1-3-3z"/><path d="M8 10c0-1.5 1-1.5 1-3s-1-1.5-1-3M12 10c0-1.5 1-1.5 1-3s-1-1.5-1-3M16 10c0-1.5 1-1.5 1-3s-1-1.5-1-3"/></svg>',
    "coffee": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 9h13v5a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5z"/><path d="M17 10h1.5a2.5 2.5 0 0 1 0 5H17M8 3v3M12 3v3"/></svg>',
    "snow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 2v20M4.9 6.5l14.2 11M4.9 17.5l14.2-11M9 4l3 2 3-2M9 20l3-2 3 2"/></svg>',
    "tv": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><rect x="3" y="5" width="18" height="12" rx="2"/><path d="M8 21h8M12 17v4"/></svg>',
    "sun": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>',
    "trash": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 7h16"/><path d="M10 3h4l1 4H9z"/><path d="M6 7l1 13h10l1-13"/><path d="M10 11v6M14 11v6"/></svg>',
    "link": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M10 13a5 5 0 0 0 7.5.5l3-3a5 5 0 0 0-7-7l-1.7 1.7"/><path d="M14 11a5 5 0 0 0-7.5-.5l-3 3a5 5 0 0 0 7 7l1.7-1.7"/></svg>',
    "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.5 2.5L16 9.5"/></svg>',
    "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 21s-7-7.2-7-12a7 7 0 1 1 14 0c0 4.8-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/></svg>',
    "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 3"/></svg>',
    "star": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2l2.9 6.6 7.1.6-5.4 4.7 1.7 7-6.3-3.8L5.7 21l1.7-7-5.4-4.7 7.1-.6z"/></svg>',
    "home": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 11l9-8 9 8"/><path d="M5 10v10h14V10"/></svg>',
    "arrow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    "camera": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7l1.5-3h5L16 7"/><circle cx="12" cy="13.5" r="3.5"/></svg>',
    "wifi": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M2 8.5a15 15 0 0 1 20 0"/><path d="M5.5 12a10 10 0 0 1 13 0"/><path d="M9 15.5a5 5 0 0 1 6 0"/><circle cx="12" cy="19" r="1" fill="currentColor"/></svg>',
    "directions": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M12 2.5l9.5 9.5-9.5 9.5L2.5 12z"/><path d="M9 14v-2.5a1.5 1.5 0 0 1 1.5-1.5H15"/><path d="M13 8l2 2-2 2"/></svg>',
    "key": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="8" cy="15" r="4"/><path d="M11 12l9-9"/><path d="M17 6l3 3"/><path d="M15 8l2 2"/></svg>',
    "car": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M5 11l1.6-4.2A2 2 0 0 1 8.5 5.5h7a2 2 0 0 1 1.9 1.3L19 11"/><rect x="3" y="11" width="18" height="6" rx="2"/><path d="M6 17v2M18 17v2"/><circle cx="7.5" cy="14" r=".8" fill="currentColor"/><circle cx="16.5" cy="14" r=".8" fill="currentColor"/></svg>',
    "message": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20.5l1.4-4.6A8 8 0 1 1 21 12z"/><path d="M8.5 12h.01M12 12h.01M15.5 12h.01"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3.5 6.5L12 13l8.5-6.5"/></svg>',
}

CONTACT_EMAIL = "veedu.stays@gmail.com"
CONTACT_PHONE = "(561) 907-7476"
CONTACT_TEL = "+15619077476"
VEEDU_LOGO = "assets/img/veedu-logo.svg"  # host logo: every page header, landing footer, and "Hosted by" in home footers

# ---------------------------------------------------------------- DINING ----
DINING_INTRO = ("Sedona's dining scene punches well above its size — red-rock-view "
    "patios, chef-driven Latin and regional Mexican kitchens, and easy walkable cafes "
    "around West Sedona. Almost everything below is a 10-minute drive or less from the casitas.")
DINING_TIP = ("<b>Elote Cafe and Canyon Echo don't take phone reservations" 
    " far in advance</b> — Elote opens at 5pm and doesn't seat large parties without a wait, "
    "so arrive right at open or be ready to wait at the bar. For West Sedona walkable options, "
    "ChocolaTree and Vespa Cafe (both near Whole Foods) are a 5–10 minute walk from the casitas — "
    "no car needed.")
DINING = [
    {"name":"Mariposa Latin Inspired Grill","img":"https://upload.wikimedia.org/wikipedia/commons/f/fc/Ceviche_del_Per%C3%BA.jpg","tag":"Fine Dining · Latin American","time":"~5 min drive",
     "desc":"Chef Lisa Dahl's flagship room perched above the red rocks — Latin-inspired steaks, ceviche, and a sunset view that rivals the food. Reservations strongly recommended.",
     "tags":["Red Rock Views","Latin Cuisine","Reservations Recommended"]},
    {"name":"Elote Cafe","img":"https://upload.wikimedia.org/wikipedia/commons/c/cb/Elote_as%C3%A1ndose.jpg","tag":"Regional Mexican","time":"~5 min drive",
     "desc":"A Sedona institution serving inventive, deeply flavorful regional Mexican dishes (the smoked-pork elote is the namesake order). No reservations — arrive at 5pm open or expect a wait.",
     "tags":["Local Favorite","No Reservations","Bold Flavors"]},
    {"name":"Cress on Oak Creek","img":"https://upload.wikimedia.org/wikipedia/commons/f/fb/DZ6_2628_Cozy_candlelit_dinner_for_two_elegant_Thai_restaurant_setting_with_twinkling_lights_and_a_delicate_orchid_centerpiece.jpg","tag":"Fine Dining · Creekside","time":"~10 min drive",
     "desc":"L'Auberge de Sedona's creekside restaurant — candlelit tables right on Oak Creek, refined seasonal New American cooking, and one of the most romantic settings in town.","tags":["Creekside","Romantic","Upscale"]},
    {"name":"Canyon Echo","img":"https://upload.wikimedia.org/wikipedia/commons/6/6a/Fall_colors_in_Boynton_Canyon.jpg","tag":"New Southwest · Indigenous Ingredients","time":"~12 min drive",
     "desc":"At the base of Boynton Canyon, this is currently the hardest reservation in the Verde Valley — a menu built on tepary beans, prickly pear, and mesquite flour, with standouts like blue-corn-crusted trout and slow-roasted bison rib.","tags":["Book Ahead","Indigenous Ingredients","Boynton Canyon"]},
    {"name":"The Golden Goose","img":"https://upload.wikimedia.org/wikipedia/commons/0/04/Steak_at_restaurant_Vltava.jpg","tag":"Steak & Seafood","time":"~8 min drive",
     "desc":"A longtime local awards favorite — Best Steak, Best Seafood, Best Prime Rib, and Best Dessert in Sedona reader polls, in a cozy dining-room setting.","tags":["Local Awards","Steakhouse","Date Night"]},
    {"name":"Hideaway House","img":"https://upload.wikimedia.org/wikipedia/commons/6/65/Pork_tagliatelle_pasta_dish_at_restaurant_in_Rome%2C_Italy.jpg","tag":"Italian · Patio Views","time":"~9 min drive",
     "desc":"Italian comfort food on a patio overlooking Oak Creek — one of the best sunset-dinner views in Sedona, and a longtime favorite with locals.","tags":["Italian","Patio","Oak Creek Views"]},
    {"name":"Coffee Pot Restaurant","img":"https://upload.wikimedia.org/wikipedia/commons/b/be/Liat_Portal_for_Foodie_Disorder_-_Israeli_Breakfast_Plate_with_Herb_Omelet_Sandwich.jpg","tag":"Breakfast · Diner","time":"~6 min drive",
     "desc":"A Sedona breakfast legend sitting in the shadow of Coffee Pot Rock — the menu famously offers 101 different omelet combinations.","tags":["Breakfast","101 Omelets","Local Classic"]},
    {"name":"ChocolaTree Organic Eatery","img":"https://upload.wikimedia.org/wikipedia/commons/6/62/Tasty_Buddha_Bowl_with_Falafel_-_Dyke_Road_Park_Cafe_2025-05-09.jpg","tag":"Vegan & Vegetarian","time":"Walkable","desc":"A community-run vegan/vegetarian cafe with a big boho patio, counter service, and house-made chocolate. One of the few true walk-to spots from the casitas.","tags":["Walkable","Vegan","Outdoor Patio"]},
    {"name":"Vino di Sedona","img":"https://upload.wikimedia.org/wikipedia/commons/8/8d/Yerevan_Wine_Days_Tasting_Package.jpg","tag":"Wine Bar · Tapas","time":"~7 min drive",
     "desc":"Family-owned tasting room pouring from a list of nearly 1,000 bottles, with tapas-style small plates and live music on weekends.","tags":["Wine Bar","Live Music","Tapas"]},
    {"name":"Mesa Grill Sedona","img":"https://upload.wikimedia.org/wikipedia/commons/0/04/Burger_%2B_French_Fries%2C_Tamrah_Restaurant_%28Voi%29%2C_2025_%2801%29.jpg","tag":"American · Sunday Brunch","time":"~5 min drive",
     "desc":"A diverse, good-value menu — steak, burgers, seafood, salads — with great views and a popular Sunday brunch. Book a day ahead in season or be ready to wait for a walk-in table.","tags":["Sunday Brunch","Good Value","Family Friendly"]},
]

# ----------------------------------------------------------------- HIKES ----
HIKES_INTRO = ("From a flat half-mile stroll to a strenuous summit push, Sedona's trail "
    "system has something for every energy level — and several of the best trailheads are "
    "a 10–15 minute drive from the casitas. A $5 Red Rock Pass (or America the Beautiful pass) "
    "is required to park at most Forest Service trailheads.")
HIKES_TIP = ("<b>Start early.</b> Devil's Bridge, Cathedral Rock, and Soldier Pass fill their "
    "trailhead lots by 8–9am most of the year. Download the <b>AllTrails</b> app before you go for "
    "live difficulty ratings, water-crossing conditions, and closure alerts — and carry more water "
    "than you think you'll need; the high desert air is deceptively dry.")
HIKES = [
    {"name":"Devil's Bridge","img":"https://upload.wikimedia.org/wikipedia/commons/c/c3/Devil%27s_Bridge_Trail%2C_Sedona%2C_Arizona_-_panoramio_%2838%29.jpg","tag":"Easy–Moderate · 4.2 mi RT","time":"~12 min drive",
     "desc":"Sedona's most photographed trail — a natural sandstone arch you can walk out onto. Extremely popular; the rough access road needs high clearance or add 1.6 mi by parking at Dry Creek Vista.","tags":["Iconic","Crowded","High-Clearance Road"]},
    {"name":"Cathedral Rock Trail","img":"https://upload.wikimedia.org/wikipedia/commons/b/b0/Cathedral_Rock_-_Sedona_AZ-1.jpg","tag":"Moderate–Strenuous · 1.2 mi RT","time":"~10 min drive",
     "desc":"Short but steep, with hand-over-foot slickrock scrambling near the top — and one of the most rewarding 360° views in Sedona. Vortex site. Red Rock Pass required at Back O'Beyond trailhead.","tags":["Vortex Site","Scrambling","Big Views"]},
    {"name":"Bell Rock & Courthouse Butte Loop","img":"https://upload.wikimedia.org/wikipedia/commons/e/e6/Sedona_Arizona-27527-6.jpg","tag":"Easy–Moderate · 3.9 mi loop","time":"~15 min drive",
     "desc":"A mostly flat loop around two of Sedona's signature formations, with the option to scramble partway up Bell Rock itself. Family-friendly and a vortex site.","tags":["Vortex Site","Family Friendly","Flat Loop Option"]},
    {"name":"Boynton Canyon Trail","img":"https://upload.wikimedia.org/wikipedia/commons/6/6a/Fall_colors_in_Boynton_Canyon.jpg","tag":"Moderate · 6.1 mi RT","time":"~15 min drive",
     "desc":"A red-rock box canyon hike past the Kachina Woman formation, sacred to the Yavapai and Hopi. One of Sedona's four major vortex sites, with a peaceful, shaded second half.","tags":["Vortex Site","Sacred Site","Shaded"]},
    {"name":"West Fork Oak Creek Trail","img":"https://upload.wikimedia.org/wikipedia/commons/d/de/Man_Hiking_Along_The_West_Fork_Trail_In_Sedona_AZ.jpg","tag":"Easy · 6 mi RT","time":"~25 min drive",
     "desc":"Sedona's most beloved canyon walk — multiple creek crossings beneath towering cliff walls. Cool and shaded even in summer; a $12 day-use fee applies at the trailhead.","tags":["Shaded","Creek Crossings","Day-Use Fee"]},
    {"name":"Bear Mountain Trail","img":"https://upload.wikimedia.org/wikipedia/commons/9/96/Bear_Mountain%2C_Sedona%2C_Arizona_-_panoramio_%2845%29.jpg","tag":"Strenuous · 5 mi RT, 1,800 ft gain","time":"~18 min drive",
     "desc":"Steep switchbacks lead to sweeping summit views toward the San Francisco Peaks. One of the toughest — and most rewarding — day hikes in the area.","tags":["Strenuous","Summit Views","Switchbacks"]},
    {"name":"Soldier Pass Trail","img":"https://upload.wikimedia.org/wikipedia/commons/0/07/Devil%27s_Kitchen_Sedona.jpg","tag":"Moderate · 4.5 mi RT","time":"~10 min drive",
     "desc":"Passes the Seven Sacred Pools and the Devil's Kitchen sinkhole. Trailhead parking is extremely limited — the Soldier Pass trolley/shuttle is the easiest way in during busy season.","tags":["Sinkhole","Limited Parking","Shuttle Recommended"]},
    {"name":"Doe Mountain Trail","img":"https://upload.wikimedia.org/wikipedia/commons/1/10/Aerie_Trail%2C_Sedona%2C_Arizona_-_panoramio_%285%29.jpg","tag":"Moderate · ~1 mi to rim + mesa loop","time":"~14 min drive",
     "desc":"A short, lung-busting set of switchbacks opens onto a flat mesa-top loop with wide-open views — a quieter sunset alternative to the bigger-name trails.","tags":["Sunset Spot","Less Crowded","Mesa-Top Loop"]},
    {"name":"Airport Mesa Loop","img":"https://upload.wikimedia.org/wikipedia/commons/c/c5/Sedona_Arizona_1.jpg","tag":"Easy · 3.2 mi loop","time":"~8 min drive",
     "desc":"An easy loop trail right next to the Airport Mesa vortex and overlook — sweeping views with comparatively little elevation gain.","tags":["Vortex Site","Easy","Sunset Views"]},
    {"name":"Vultee Arch Trail","img":"https://upload.wikimedia.org/wikipedia/commons/e/ec/Sterling_Pass_Trail_To_Vultee_Arch_Trail%2C_Sedona%2C_Arizona%2C_Coconino_County_-_panoramio.jpg","tag":"Moderate · 3.6 mi RT","time":"~20 min drive (4WD road)",
     "desc":"A quieter alternative to Devil's Bridge — a natural sandstone arch reached via a shaded canyon trail off Sterling Pass Road. The access road requires a high-clearance vehicle.","tags":["Quiet Alternative","Natural Arch","4WD Access"]},
]

# ------------------------------------------------------------ SPIRITUAL ----
SPIRITUAL_INTRO = ("Long before Sedona became a New Age destination, the Yavapai and Hopi "
    "considered this red-rock landscape sacred, using it for healing, ceremony, and vision quests. "
    "Today the area is best known for its four vortex sites — places where many visitors report a "
    "noticeable shift in energy, mood, or clarity — along with a few quieter spots built for reflection.")
SPIRITUAL_TIP = ("<b>Vortex etiquette:</b> stay on marked trails, never remove rocks or build cairns, "
    "and skip the urge to light candles, burn sage, or leave offerings — these sites are sacred to "
    "Indigenous communities and the National Forest prohibits open flame and disturbing natural features. "
    "Sunrise and sunset are the quietest, most powerful times to visit any of the four vortexes.")
SPIRITUAL = [
    {"name":"Airport Mesa Vortex","img":"https://upload.wikimedia.org/wikipedia/commons/c/c5/Sedona_Arizona_1.jpg","tag":"Masculine Energy","time":"~8 min drive",
     "desc":"The most accessible of the four vortexes — a short walk from the parking area to an overlook said to carry strong, motivating, 'masculine' energy. Also Sedona's best sunset and stargazing spot.","tags":["Easy Access","Sunset","Stargazing"]},
    {"name":"Cathedral Rock Vortex","img":"https://upload.wikimedia.org/wikipedia/commons/a/af/Cathedral_Rock%2C_Sedona_%2846131198634%29.jpg","tag":"Feminine Energy","time":"~10 min drive",
     "desc":"Reached via a steep scramble partway up Cathedral Rock, this vortex is associated with nurturing, emotional-healing 'feminine' energy and some of the most photographed views in Arizona.","tags":["Emotional Healing","Scramble Required","Iconic Views"]},
    {"name":"Bell Rock Vortex","img":"https://upload.wikimedia.org/wikipedia/commons/e/e6/Sedona_Arizona-27527-6.jpg","tag":"Balanced Energy","time":"~15 min drive",
     "desc":"Considered both masculine and feminine in nature — a balanced site that's also the easiest vortex to reach, with a flat approach and the option to climb partway up the formation.","tags":["Balanced","Easiest Access","Family Friendly"]},
    {"name":"Boynton Canyon Vortex","img":"https://upload.wikimedia.org/wikipedia/commons/6/6a/Fall_colors_in_Boynton_Canyon.jpg","tag":"Harmonizing Energy","time":"~15 min drive",
     "desc":"A peaceful, balanced energy site inside a red-rock box canyon near the Kachina Woman formation — sacred to the Yavapai and Hopi, who used the canyon for ceremony.","tags":["Sacred Site","Peaceful","Shaded Canyon"]},
    {"name":"Chapel of the Holy Cross","img":"https://upload.wikimedia.org/wikipedia/commons/a/af/2021_Chapel_of_the_Holy_Cross_from_right_below.jpg","tag":"Interfaith Chapel","time":"~10 min drive",
     "desc":"A striking 1956 chapel built directly into a red-rock butte, open to all faiths. Free admission, open daily — many visitors describe a noticeable calm inside, vortex or not.","tags":["Free Entry","Architecture","Open Daily"]},
    {"name":"Amitabha Stupa & Peace Park","img":"https://upload.wikimedia.org/wikipedia/commons/0/0c/Amitabha_Chorten_in_Sedona_-_538813921.jpg","tag":"Buddhist Meditation Site","time":"~12 min drive",
     "desc":"A hillside Buddhist stupa and walking meditation trail tucked into a quiet residential canyon — prayer wheels, a labyrinth, and benches for sitting. Free, donation-based, open dawn to dusk.","tags":["Meditation","Free / Donation","Quiet"]},
]

# ----------------------------------------------------------------- POI -----
POI_INTRO = ("Beyond the trailheads, Sedona's red-rock setting holds state parks, ancient "
    "cliff dwellings, classic photo stops, and a couple of only-in-Sedona experiences worth "
    "building a day around.")
POI_TIP = ("<b>Slide Rock State Park</b> fills its parking lot by mid-morning in summer — go right "
    "at opening (8am) or after 4pm. <b>Palatki and Honanki Heritage Sites</b> require a free advance "
    "reservation through the Forest Service — book a few days ahead. If you're visiting Tuzigoot or "
    "Montezuma Castle too, an <b>America the Beautiful annual pass</b> ($80) pays for itself fast.")
POI = [
    {"name":"Red Rock State Park","img":"https://upload.wikimedia.org/wikipedia/commons/a/a3/Red_Rock_State_Park%2C_AZ.jpg","tag":"286-Acre Nature Preserve","time":"~15 min drive",
     "desc":"A quieter, less crowded park than the famous trailheads — five miles of interconnecting trails along Oak Creek, ranger-led programs, and excellent birding.","tags":["Nature Preserve","Ranger Programs","Oak Creek"]},
    {"name":"Slide Rock State Park","img":"https://upload.wikimedia.org/wikipedia/commons/b/bc/Slide_Rock%2C_Oak_Creek_Canyon%2C_AZ_9-15_%2821721214731%29.jpg","tag":"Natural Waterslide","time":"~25 min drive",
     "desc":"A natural rock waterslide in Oak Creek Canyon set in a historic apple orchard — Sedona's classic summer swimming hole. Arrives at capacity early on hot days.","tags":["Swimming","Historic Orchard","Summer Favorite"]},
    {"name":"Crescent Moon Picnic Site (Red Rock Crossing)","img":"https://upload.wikimedia.org/wikipedia/commons/b/b8/Crescent_Moon_Ranch_%28October_24%2C_2017%29_%2837926047431%29.jpg","tag":"Classic Photo Spot","time":"~12 min drive",
     "desc":"The postcard view of Cathedral Rock reflected in Oak Creek — shallow wading, shaded picnic areas, and arguably the most photographed angle in Sedona.","tags":["Photo Spot","Picnic Area","Wading"]},
    {"name":"Tlaquepaque Arts & Shopping Village","img":"https://upload.wikimedia.org/wikipedia/commons/5/55/Sedona_Tlaquepaque_%2836369258821%29.jpg","tag":"Arts Village","time":"~8 min drive",
     "desc":"A meticulously recreated Spanish-colonial village of courtyards and fountains, packed with 40+ galleries, boutiques, and restaurants. As much a sight to see as a place to shop.","tags":["Arts Village","Architecture","Dining"]},
    {"name":"Palatki & Honanki Heritage Sites","img":"https://upload.wikimedia.org/wikipedia/commons/5/5f/Palatki_doorway_Sedona_Arizona.jpg","tag":"Ancient Cliff Dwellings","time":"~25 min drive",
     "desc":"Sinagua cliff dwellings and some of the best-preserved rock art in the Southwest, tucked into red-rock alcoves. Free, advance reservation required through the Coconino National Forest.","tags":["Reservation Required","Rock Art","History"]},
    {"name":"Pink Jeep & Off-Road Tours","img":"https://upload.wikimedia.org/wikipedia/commons/3/36/Pink_Jeep_Sedona_4863.jpg","tag":"Signature Sedona Experience","time":"Depart Uptown",
     "desc":"The classic Sedona thrill ride — guided open-air Jeep tours bouncing over slickrock backroads to viewpoints most rental cars can't reach.","tags":["Guided Tour","Off-Road","Family Friendly"]},
    {"name":"Sunrise Hot Air Balloon Ride","img":"https://upload.wikimedia.org/wikipedia/commons/5/5e/Hot-air_balloon%2C_Wanderlust_Balloons%2C_Lake_Havasu_City%2C_Arizona%2C_USA.jpg","tag":"Sunrise Flight","time":"Pickup from Sedona",
     "desc":"Drift silently over the red rocks at sunrise — several local operators run dawn launches with champagne toasts on landing. Book a few days ahead, especially in spring and fall.","tags":["Sunrise","Bucket List","Book Ahead"]},
    {"name":"Tuzigoot National Monument","img":"https://upload.wikimedia.org/wikipedia/commons/e/e5/Tuzigoot_December_2013_1.JPG","tag":"Sinagua Pueblo Ruins","time":"~30 min drive",
     "desc":"A 1,000-year-old hilltop pueblo of 110 rooms overlooking the Verde River floodplain — one of the best-preserved prehistoric sites in the Southwest, easily paired with Jerome.","tags":["History","Easy Walk","Pairs with Jerome"]},
]

# --------------------------------------------------------- SCENIC DRIVES ---
DRIVES_INTRO = ("Some of Sedona's best scenery doesn't require leaving the car. These routes "
    "range from a quick 20-minute loop to a full half-day out-and-back, and several of the "
    "biggest views in Arizona are visible right from the pull-offs.")
DRIVES_TIP = ("<b>Schnebly Hill Road</b> requires a high-clearance (ideally 4WD) vehicle past the "
    "first mile or so — a standard sedan should turn around at the first overlook. For the easiest "
    "big payoff with zero off-roading, drive the <b>Red Rock Scenic Byway (SR-179)</b> at golden hour, "
    "when the rock formations turn deep red-orange.")
DRIVES = [
    {"name":"Red Rock Scenic Byway (SR-179)","img":"https://upload.wikimedia.org/wikipedia/commons/b/b2/Sedona_AZ_%288405081725%29.jpg","tag":"All-American Road · 7.5 mi","time":"South of town",
     "desc":"Arizona's only 'All-American Road' — a designation given to just a few dozen routes nationwide. Passes Bell Rock, Courthouse Butte, Cathedral Rock turnoffs, and the Chapel of the Holy Cross.","tags":["All-American Road","Easy Drive","Multiple Viewpoints"]},
    {"name":"Oak Creek Canyon (SR-89A North)","img":"https://upload.wikimedia.org/wikipedia/commons/a/ac/Oak_Creek_Canyon_02.jpg","tag":"Switchback Canyon Drive · 14 mi","time":"North of town",
     "desc":"A dramatic climb beneath towering canyon walls toward Flagstaff, with hairpin turns, creekside pull-offs, and the famous Oak Creek Vista overlook. Stunning in fall foliage season.","tags":["Fall Foliage","Switchbacks","Creekside Pull-offs"]},
    {"name":"Schnebly Hill Road","img":"https://upload.wikimedia.org/wikipedia/commons/6/64/Sedona_Arizona.jpg","tag":"High-Clearance 4WD Road","time":"Departs Uptown",
     "desc":"A rugged unpaved climb from Uptown Sedona up to Schnebly Hill Vista and Munds Mountain — one of the most sweeping panoramic overlooks in the region. High-clearance vehicle required.","tags":["4WD Required","Panoramic Overlook","Adventurous"]},
    {"name":"Dry Creek Road & Boynton Pass Loop","img":"https://upload.wikimedia.org/wikipedia/commons/b/ba/Dry_Creek_Road%2C_Sedona%2C_United_States_%28Unsplash%29.jpg","tag":"Backroad Loop","time":"West Sedona","desc":"A quieter back way to the Devil's Bridge and Boynton Canyon trailheads, winding past red-rock formations with a fraction of the SR-179 traffic.","tags":["Less Traffic","Trailhead Access","Red Rock Views"]},
    {"name":"Red Rock Loop Road","img":"https://upload.wikimedia.org/wikipedia/commons/1/1d/View_from_Red_Rock_Loop_road_%283879564434%29.jpg","tag":"8-Mile Loop","time":"West of Uptown",
     "desc":"A relaxed loop through high-desert neighborhoods and open red-rock country, passing the entrance to Red Rock State Park along the way.","tags":["Relaxed Pace","8 Miles","Passes State Park"]},
    {"name":"Jerome & Mingus Mountain Drive (SR-89A South)","img":"https://upload.wikimedia.org/wikipedia/commons/7/74/Jerome_Ghost_Town%2C_Arizona%2C_USA_-_2024_30.jpg","tag":"Mountain Switchbacks","time":"~40 min drive",
     "desc":"A climbing mountain road to the historic ghost-town-turned-arts-colony of Jerome at 5,000 ft, with wide Verde Valley overlooks on the way up.","tags":["Ghost Town","Mountain Overlooks","Day Trip"]},
]

# ------------------------------------------------------------- SHOPPING ----
SHOPPING_INTRO = ("From a Spanish-colonial arts village to crystal shops and Native American "
    "trading posts, Sedona's shopping leans art and craft over big-box — most of it concentrated "
    "in two walkable pockets, Uptown and Tlaquepaque.")
SHOPPING_TIP = ("<b>Parking in Uptown</b> fills up fast midday — the free lots at the south end near "
    "the Sedona Visitor Center are usually the easiest bet, and it's a short, scenic walk from there. "
    "Tlaquepaque has its own free parking lot just off SR-179.")
SHOPPING = [
    {"name":"Tlaquepaque Arts & Shopping Village","img":"https://upload.wikimedia.org/wikipedia/commons/9/9f/Sedona_Tlaquepaque_%2836369262001%29.jpg","tag":"40+ Galleries & Boutiques","time":"~8 min drive",
     "desc":"Sedona's signature shopping destination — a recreated Spanish-colonial village of cobbled courtyards and fountains, home to high-end art galleries, jewelry, and a working pottery studio.","tags":["Art Galleries","Architecture","Restaurants Onsite"]},
    {"name":"Uptown Sedona","img":"https://upload.wikimedia.org/wikipedia/commons/8/86/Deer_Gathering_in_Uptown%2C_Sedona%2C_Arizona.jpg","tag":"Historic Walkable District","time":"~10 min drive",
     "desc":"The original heart of town — Southwestern boutiques, jewelry, t-shirt shops, and several crystal stores lining a walkable strip with red-rock views at every turn.","tags":["Walkable","Souvenirs","Crystal Shops"]},
    {"name":"Sedona Crystal Vortex","img":"https://upload.wikimedia.org/wikipedia/commons/1/14/Quartz%2C_Tibet.jpg","tag":"Healing Crystals & Readings","time":"Uptown (3 locations)",
     "desc":"Sedona's best-known crystal shop, with three Uptown locations offering crystal jewelry, aura photography, and psychic readings alongside a huge raw-crystal selection.","tags":["Crystals","Aura Photos","Readings"]},
    {"name":"Hillside Sedona","img":"https://upload.wikimedia.org/wikipedia/commons/8/8f/Uptown%2C_Sedona%2C_AZ_7-30-13a_%289546440907%29.jpg","tag":"Open-Air Gallery Complex","time":"~9 min drive",
     "desc":"A multi-level open-air complex of galleries and boutiques just south of Tlaquepaque, with patio dining and some of the best red-rock views from any shopping center in town.","tags":["Galleries","Patio Dining","Red Rock Views"]},
    {"name":"Garland's Navajo Rugs","img":"https://upload.wikimedia.org/wikipedia/commons/2/24/RUG-WEAVING_AT_HUBBARD_TRADING_POST._THIS_WAS_THE_FIRST_SUCH_POST_ON_THE_NAVAJO_RESERVATION_-_NARA_-_544360.jpg","tag":"Native American Art","time":"~25 min drive (Oak Creek Canyon)",
     "desc":"One of the Southwest's most respected dealers of antique and contemporary Navajo rugs, set in a historic Oak Creek Canyon trading post — worth the drive even just to browse.","tags":["Navajo Rugs","Native American Art","Oak Creek Canyon"]},
    {"name":"Sedona Farmers Market","img":"https://upload.wikimedia.org/wikipedia/commons/f/f0/Farmer%27s_Market_Produce_%28Unsplash%29.jpg","tag":"Seasonal · Fridays","time":"Posse Grounds Park",
     "desc":"A seasonal Friday-morning market with local produce, baked goods, and handmade crafts — a relaxed way to spend an hour before a hike.","tags":["Seasonal","Local Produce","Friday Mornings"]},
]

# --------------------------------------------------------- GUEST TIPS ------
GUEST_TIPS = [
    {"h":"Getting Around","p":"A car is recommended for trailheads and day trips, though West Sedona (ChocolaTree, Vespa Cafe, Whole Foods) is genuinely walkable from the casitas. Download the AllTrails app before hiking for real-time conditions and closures."},
    {"h":"Trailhead Parking &amp; Red Rock Pass","p":"Most Forest Service trailheads (Devil's Bridge, Cathedral Rock, Bell Rock, Boynton Canyon, and more) need a Red Rock Pass displayed on your dashboard. Buy a daily or weekly pass at trailhead kiosks, the Sedona Chamber of Commerce visitor center, or many local stores &mdash; an America the Beautiful pass also works. Popular lots fill by mid-morning, so start early or take the free trailhead shuttle. <a href=\"https://www.fs.usda.gov/r03/coconino/passes\" target=\"_blank\" rel=\"noopener\">Current pass details &rarr;</a>"},
    {"h":"Free Trailhead Shuttle","p":"The free Sedona Shuttle runs from park-and-ride lots to the Cathedral Rock, Soldier Pass, Little Horse, Dry Creek Vista, and Mescal trailheads. Dry Creek Vista and Mescal are the easiest ways to reach Devil's Bridge without hunting for parking. Days and hours change with the season. <a href=\"https://www.sedonashuttle.com\" target=\"_blank\" rel=\"noopener\">Check the current schedule &rarr;</a>"},
    {"h":"Verde Shuttle Around Town","p":"The Verde Shuttle runs along SR 89A through West Sedona, Uptown, and Tlaquepaque, and on to Cottonwood &mdash; handy for dinner in Uptown without looking for parking. Fares are a couple of dollars. <a href=\"https://www.verdeshuttle.com\" target=\"_blank\" rel=\"noopener\">Stops and hours &rarr;</a>"},
    {"h":"Best Time to Visit","p":"March–May and September–November bring the most comfortable hiking temperatures. Summer days run hot (90s°F) but evenings cool off pleasantly at Sedona's ~4,500 ft elevation — start hikes by 7am in summer."},
    {"h":"Quiet Hours","p":"In line with City of Sedona ordinances, please keep noise to a minimum between 9:00 PM and 8:00 AM — both casitas sit in a residential compound shared with neighbors."},
    {"h":"Wildlife Note","p":"Javelina, coyotes, and the occasional rattlesnake are present in the area, especially around dusk — keep a respectful distance and keep pets leashed outdoors."},
    {"h":"Emergency &amp; Medical","p":"In an emergency, call <b>911</b>. The nearest emergency room is the Sedona Emergency Department at Verde Valley Medical Center's Sedona campus, 3700 W State Route 89A in West Sedona (open 24/7, 928-204-4100). The main hospital is Verde Valley Medical Center, 269 S Candy Lane in Cottonwood. Sedona Fire &amp; Police (non-emergency): 928-282-3100. For anything about the home, text Veedu Stays at <a href=\"sms:+15619077476\">(561) 907-7476</a> (the quickest way to reach us) or email <a href=\"mailto:veedu.stays@gmail.com\">veedu.stays@gmail.com</a>."},
]

# Standard wording shared by every guide (smoking, visitors, pets, stay policies).
SMOKING_RULE = {"h":"Smoking","p":"No smoking or vaping inside the home or on the patios. Smoking is allowed elsewhere outside."}
VISITORS_RULE = {"h":"Visitors &amp; Events","p":"Visitors are welcome as long as the total number of people stays within the maximum guest count. No events or parties."}
PETS_TEXT = ("Pets are welcome with a pet fee. No approval is needed within the pet limit; if you'd like to bring more pets, "
             "please reach out first. Pets may never be left alone in the home.")
CAMERAS_TEXT = "Exterior cameras overlook the driveway, plus doorbell cameras. There are no cameras inside the home."
STAY_RULES = [
    {"h":"Early Check-in &amp; Late Check-out","p":"Early check-in is free, subject to availability. Just ask. Late check-out usually isn't possible, but if the next night is free, you're welcome to book it."},
    {"h":"Supplies","p":"We provide a starter supply of household essentials, toiletries, coffee and basic cooking staples. Pantry foods such as rice and pasta aren't provided."},
    {"h":"Spare Bedding","p":"Spare bedding is in the closets or in nearby storage benches or coffee tables. All sofa beds are queen size."},
    {"h":"Lost Items","p":"If you leave something behind, we'll gladly mail it back. Just send us a prepaid UPS label."},
]
BREAKAGES_RULE = {"h":"Breakages","p":"Accidents happen — if something breaks, just let your host know. Minor issues are rarely charged; for anything larger, the cost will always be agreed with you first."}

PROPERTY_RULES = [
    {"h":"Quiet Hours","p":"This is a friendly residential compound — please keep noise to a minimum between 9 PM and 8 AM out of respect for neighbors and the other Traumeri home onsite."},
    SMOKING_RULE,
    VISITORS_RULE,
    {"h":"Your Home, Your Spaces","p":"The lot holds two separate homes and there are no shared facilities. Traumeri Casita has its own mostly fenced backyard, outdoor dining area, and bistro seating; Traumeri Casa has the back patio with its hot tub, and the paver patio in the middle of the property with the dining area, fire pit, and grill. Please use only the outdoor areas and amenities of the home you booked."},
    {"h":"Extra Vehicles","p":"Please park only in your assigned space and keep the open area between the spots clear so everyone can get in and out. If you're bringing more cars than your home has spots, please plan on parking off the property nearby."},
    {"h":"Home Safety","p":"For your peace of mind, the home has smoke and carbon monoxide alarms, and a fire extinguisher and first aid kit in the kitchen area and bathroom vanity. " + CAMERAS_TEXT + " In an emergency, call 911."},
    {"h":"Pets","p":PETS_TEXT + " Please clean up after them."},
] + STAY_RULES + [BREAKAGES_RULE]

# Casita: the backyard fence has a gap near the hot tub.
CASITA_RULES = [dict(r, p=r["p"] + " The backyard is mostly fenced, but there's a 15-foot gap near the hot tub, so please keep pets on a leash outside.")
                if r["h"] == "Pets" else r for r in PROPERTY_RULES]

# ------------------------------------------------------------ HOW-TOS ----
# Short "how do I..." cards for the house. Each property picks the ones it has
# in its "howtos" list; "intro" renders above the numbered "steps", "p" below.
SMARTLOCK_STEPS = [
    "<b>Wake it up:</b> tap the home button logo at the bottom left of the keypad.",
    "<b>Enter your code:</b> just type it — no need to press the checkmark, it unlocks automatically.",
    "<b>Listen:</b> you'll hear the motor whir as the green light flashes.",
]
SMARTLOCK_NOTE = "See a red X? Tap the Home button to reset and try again."

# Casa: Schlage Encode deadbolt.
SCHLAGE_ENCODE_STEPS = [
    "<b>Wake it up:</b> press the Schlage button (the logo at the bottom of the keypad).",
    "<b>Enter your code:</b> the deadbolt unlocks on its own.",
    "<b>Lock it when you leave:</b> press the Schlage button once.",
]
SCHLAGE_ENCODE_NOTE = "See a red X? Press the Schlage button and enter your code again."

HOWTO_HOT_TUB = {"h": "Hot Tub Basics", "icon": "spa", "steps": [
    "Unclip the cover and fold it back off the tub.",
    "Rinse off before you get in, and keep glass, food, soap, and pets out of the water.",
    "We look after the water, so please don't add any chemicals or change the heater settings.",
    "Put the cover back on and clip it closed after every soak. It keeps the water hot and clean, and keeps critters out.",
], "p": "Keep soaks to about 15 minutes, supervise children at all times, and skip the tub if you've been drinking."}

# The Traumeri tubs are professionally cleaned on Tuesdays and Thursdays.
TRAUMERI_HOT_TUB = dict(HOWTO_HOT_TUB, p=HOWTO_HOT_TUB["p"] + " It's professionally cleaned on Tuesdays and Thursdays.")

# Hot tub control panels. "alert" renders as a highlighted warning.
# Casita: the panel with the display in the middle and red/blue arrows.
HOWTO_HOT_TUB_CASITA = {"h": "Hot Tub Controls", "icon": "spa", "wide": True,
    "intro": "The control panel is on the edge of the tub, with the display in the middle.", "steps": [
    "<b>Jets:</b> the two buttons with wavy lines each turn a set of jets on and off.",
    "<b>Bubbles:</b> the button with dots turns the air bubbles on and off.",
    "<b>Light:</b> the light-bulb button.",
    "<b>Temperature:</b> the red arrow makes it warmer and the blue arrow makes it cooler. It's already set to a comfortable temperature, so most guests never need to change it.",
    "<b>Upside-down numbers?</b> The button with an eye flips the display so you can read it from inside the tub.",
], "alert": ("<b>Please leave the four buttons along the top of the panel alone.</b> They change the tub's settings and "
             "heating mode, and the wrong setting can leave the water cold. The one exception is the fix below."),
   "fix": ("Water not hot? Switch it back to Standard mode", [
       "Look at the right side of the screen. If the word <b>STANDARD</b> is missing, the tub is in Economy mode and only heats "
       "for a few hours a day.",
       "Press the <b>Mode</b> button once &mdash; it's the third button in the top row. <b>STANDARD</b> appears on the screen.",
       "Put the cover back on. It can take several hours to heat back up.",
   ]),
   "p": "Still not warming after a few hours? Text us and we'll take a look."}

# Casa: the Dr. Wellness panel with Pump, Light, Cool, and Warm.
HOWTO_HOT_TUB_CASA = {"h": "Hot Tub Controls", "icon": "spa", "wide": True,
    "intro": "The Dr. Wellness panel on the edge of the tub has four buttons. The number on the display is the water temperature.", "steps": [
    "<b>Pump:</b> turns the jets on. Press it again to change the jet speed or turn them off.",
    "<b>Light:</b> turns the tub light on and off.",
    "<b>Warm</b> and <b>Cool:</b> raise or lower the temperature. It's already set to a comfortable temperature, so most guests never need to change it.",
], "alert": ("<b>Please press one button at a time, and don't hold buttons down.</b> Holding a button or pressing two together "
             "switches the heater to Economy or Sleep mode. In those modes the tub only heats for short stretches, and the water "
             "slowly goes cold."),
   "fix": ("Water not hot? Switch it back to Standard mode", [
       "Look at the display. If it shows <b>EC</b> (Economy) or <b>SL</b> (Sleep), on its own or taking turns with the temperature, "
       "the heater is in a saving mode.",
       "Press <b>Cool</b>, then right away press <b>Light</b>. The display shows the current mode.",
       "Repeat <b>Cool</b> then <b>Light</b> until the display shows <b>ST</b> (Standard). Stop there &mdash; it keeps the last mode shown.",
       "Put the cover back on. It can take several hours to heat back up.",
   ]),
   "p": "Still not warming after a few hours? Text us and we'll take a look."}

# Casa Verde: Caldera Cantabria (Utopia series). General until we have a photo of its panel,
# since the Utopia panel changed between model years.
HOWTO_HOT_TUB_CASAVERDE = {"h": "Hot Tub Controls", "icon": "spa", "wide": True,
    "intro": "Casa Verde's hot tub is a Caldera Cantabria. The main control panel is on the edge of the tub.", "steps": [
    "<b>Jets:</b> press the Jets button to turn the jets on. Press it again to change or turn them off.",
    "<b>Light:</b> press the Light button to turn the tub light on and off.",
    "<b>Temperature:</b> use the up and down arrows to make it warmer or cooler. It's already set to a comfortable temperature, so most guests never need to change it.",
], "alert": ("<b>Please stick to the jets, light, and temperature buttons.</b> The Options menu and settings change how the "
             "tub heats, and the wrong setting can leave the water cold."),
   "fix": ("Water not warm?", [
       "Caldera tubs don't have Economy or Sleep modes. The setting that stops it heating is the <b>Summer Timer</b>, which "
       "switches the heater off for 8 hours a day.",
       "Open the panel's <b>Options</b> (or <b>Settings</b>) menu, find <b>Summer Timer</b>, and make sure it's <b>Off</b>.",
       "Check the set temperature with the up arrow, then put the cover back on. It can take several hours to heat back up.",
   ]),
   "p": "Still not warming after a few hours? Text us and we'll take a look."}

def howto_trash(where):
    """where: a sentence saying where the bins are."""
    return {"h": "Trash", "icon": "trash", "p": (
        f"{where} There's no recycling here, so everything goes in the trash bins. Please bag kitchen trash and drop it "
        "in the bins whenever it fills up, and keep the lids closed &mdash; javelinas and other wildlife will go after an open bin.")}

FIRE_RESTRICTIONS = (
    "<b>Fire restrictions:</b> when Sedona Fire District has Stage I or Stage II fire restrictions in place "
    "(usually late spring through summer), wood and charcoal fires are not allowed &mdash; that includes wood-burning "
    "fire pits. Propane grills are still fine. Check the current stage at "
    "<a href=\"https://www.sedonafire.org/fire-restrictions/\" target=\"_blank\" rel=\"noopener\">sedonafire.org</a> before you light a fire.")
PROPANE_STEPS = [
    "Open the grill lid, then open the propane tank valve by turning it counter-clockwise.",
    "Turn a burner knob to high and press the igniter. Light the other burners the same way.",
    "Let it heat for about 10 minutes with the lid closed before you start cooking.",
    "When you're done, turn every burner knob off, then close the tank valve (clockwise).",
    "Give the grates a quick brush while they're still warm so the grill is ready for the next guests.",
]
PROPANE_NOTE = "Propane is on us &mdash; if the tank runs low, just let us know and we'll replace it."

HOWTO_GRILL_CASITA = {"h": "Propane BBQ", "icon": "flame", "steps": PROPANE_STEPS, "p": PROPANE_NOTE}
HOWTO_GRILL_CASA = {"h": "Propane Grill &amp; Fire Pit", "icon": "flame", "wide": True,
    "intro": "The propane grill and the propane fire pit are on the paved patio and are yours to use.",
    "steps": PROPANE_STEPS + [
        "<b>Fire pit:</b> grab the long lighter from the kitchen drawer, turn the fire pit's control knob on, and light it. "
        "Turn the knob fully off when you head inside.",
    ],
    "p": PROPANE_NOTE + " Never leave the fire pit burning unattended, and keep it off when it's windy."}
HOWTO_GRILL_CASAVERDE = {"h": "Propane BBQ &amp; Wood Fire Pit", "icon": "flame", "wide": True,
    "intro": "Casa Verde has a propane BBQ and a wood-burning fire pit with a grill grate you can cook over.",
    "steps": PROPANE_STEPS + [
        "<b>Fire pit:</b> use only dry firewood &mdash; no trash, paper plates, or yard waste. There may be some firewood "
        "left from earlier guests; more is sold at local grocery stores and gas stations.",
        "Keep an adult with the fire the whole time, and skip it on windy evenings.",
        "Before you go to bed, drown the fire with water and stir the ashes until they're cool to the touch.",
    ],
    "alert": FIRE_RESTRICTIONS,
    "p": PROPANE_NOTE}

# Casa Verde: TOTO WASHLET KC2 bidet seat (side control panel). Labels from TOTO's SW3024 owner's manual.
HOWTO_BIDET_KC2 = {"h": "Bidet Toilet Seat", "icon": "drop", "wide": True,
    "intro": "The toilet has a TOTO Washlet bidet seat with a control panel on the side of the seat.",
    "steps": [
        "Sit all the way back on the seat &mdash; the wash buttons only work while someone is seated.",
        "Press <b>REAR</b> for a rear wash or <b>FRONT</b> for a front (bidet) wash. Press the same button again "
        "and the spray moves gently back and forth.",
        "Adjust as you like: <b>PRESSURE &minus; / +</b> for a softer or stronger spray, <b>POSITION &#9664; &#9654;</b> to move it "
        "forward or back, and <b>PULSATE</b> to alternate soft and strong.",
        "Press <b>STOP</b> to end the wash, then <b>DRYER</b> for warm air if you'd like, and <b>STOP</b> again when you're done.",
    ],
    "p": ("The seat and water warm up on their own, so there's no need to change the temperature or Energy Saver settings. "
          "A little water around the wand after use is normal &mdash; it rinses itself. Please don't hold down the power "
          "button; that switches the seat off.")}

# Casa: DeerValley smart waterfall workstation sink.
HOWTO_SMART_SINK = {"h": "Smart Kitchen Sink", "icon": "drop",
    "intro": "The kitchen sink has four water modes, chosen with the piano-style buttons on the sink.", "steps": [
    "<b>Faucet</b> for everyday washing, <b>Waterfall</b> for a wide sheet of water into the sink, and <b>Rainfall</b> for a gentle spray to rinse produce.",
    "<b>Cup Washer:</b> turn a glass or mug upside down and press it onto the rinser to clean the inside.",
    "Turn the knob to set the water temperature. The digital display shows how warm the water is.",
    "Press the button again to switch that mode off when you're done.",
]}

# Casa: LG induction range.
HOWTO_INDUCTION = {"h": "Induction Cooktop", "icon": "flame",
    "intro": "The LG range has an induction cooktop. It heats the pan itself, so it's fast and the glass stays cooler.", "steps": [
    "Use the pots and pans in the kitchen; they all work on induction. Induction only heats magnetic cookware, so glass, aluminum, and copper pans won't heat.",
    "Set the pan on a cooking zone, touch that zone's control, and set the heat level.",
    "Turn the zone off when you're done. The glass stays hot for a while after cooking, so give it a few minutes before wiping it.",
], "p": "Buttons not responding? The controls may be locked. Press and hold <b>Lock</b> for about 3 seconds to unlock them. A soft hum while cooking is normal for induction."}

# Casita and Casa: Lon sectional that turns into a queen bed. It's two L-shaped
# sections; one is turned around and pushed up against the other.
HOWTO_SLEEPER = {"h": "Queen Sleeper Sofa", "icon": "bed", "wide": True,
    "intro": "The living room sectional turns into a queen bed. It's made of two sections that fit together side by side.",
    "photos": [("assets/img/howto/sleeper-sofa.jpg", "As a sofa"),
               ("assets/img/howto/sleeper-bed.jpg", "As a queen bed"),
               ("assets/img/howto/sleeper-bed-front.jpg", "As a queen bed, from the front")],
    "steps": [
    "Take the back cushions off and set them aside.",
    "Gently pull the two sections apart. Lift them slightly as you move them rather than dragging, to protect the floor and the legs. It's easiest with two people.",
    "Turn one section around so its seat lines up alongside the other one.",
    "Push the two seats together so they meet evenly, with no gap in the middle. The low back and arm form the headboard.",
    "Add the back cushions at the head, then sheets, pillows, and a blanket.",
], "p": "To turn it back into a sofa, take off the bedding and reverse the steps."}

# Casita: Keurig K-Mini Plus (single serve).
HOWTO_COFFEE_KMINI = {"h": "Coffee Maker", "icon": "coffee", "steps": [
    "Fill the water reservoir with just the amount you want to brew, 6 to 12 oz. The K-Mini brews all the water in the tank.",
    "Lift the handle, drop a K-Cup pod into the holder, and close the handle firmly.",
    "Set your mug on the drip tray (remove the tray for a tall travel mug) and press the brew button.",
    "Toss the used pod when it's done.",
], "p": "This Keurig takes K-Cup pods only. You'll find a starter supply in the coffee nook."}

# Casa and Casa Verde: Keurig K-Duo (single cup + carafe).
HOWTO_COFFEE_KDUO = {"h": "Coffee Maker", "icon": "coffee", "intro": (
    "The Keurig K-Duo brews a single cup from a K-Cup pod or a full carafe from ground coffee. "
    "Both sides share the water reservoir at the back, so keep it filled with fresh water."), "steps": [
    "<b>Single cup:</b> lift the handle, add a K-Cup pod, and close it. Place your mug, choose a cup size, and press brew.",
    "<b>Carafe:</b> open the lid on the carafe side and add a filter and ground coffee to the brew basket.",
    "Set the carafe on the warming plate, choose how many cups, and press brew.",
    "Toss used pods and grounds when you're done. The warming plate turns itself off after a while.",
]}

# Casita: Mitsubishi Electric wall-mounted split unit and its remote.
HOWTO_SPLIT_AC = {"h": "Split A/C &amp; Heat", "icon": "snow", "steps": [
    "Point the Mitsubishi remote at the wall-mounted unit and press the red <b>OFF/ON</b> button.",
    "Press <b>MODE</b> to pick Cool (snowflake), Heat (sun), Dry (drop), or Auto. The mode shows on the remote's screen.",
    "Use <b>TOO WARM ▼</b> to lower the temperature and <b>TOO COOL ▲</b> to raise it.",
    "<b>FAN</b> changes the fan speed and <b>VANE</b> changes the airflow direction.",
], "p": "Keep doors and windows closed while it runs, and turn it off with OFF/ON when you head out for the day."}

# Casa Verde: Google Nest Thermostat (touch bar on the right edge).
HOWTO_NEST = {"h": "Nest Thermostats", "icon": "snow", "wide": True,
    "intro": ("Casa Verde has two Google Nest thermostats: a newer flat one with a touch bar on its right edge, and an older "
              "round one with a dial. The screen wakes up when you walk up to it."), "steps": [
    "<b>Newer (touch bar):</b> slide your finger up the touch bar to make it warmer, or down to make it cooler. To switch "
    "between heating and cooling, tap the touch bar, choose <b>Mode</b>, then pick <b>Heat</b>, <b>Cool</b>, or "
    "<b>Heat &bull; Cool</b>.",
    "<b>Older (round dial):</b> turn the outer ring to the right for warmer or to the left for cooler. To switch between "
    "heating and cooling, press the ring to open the menu, turn to <b>Mode</b>, press, then turn to <b>Heat</b>, "
    "<b>Cool</b>, or <b>Heat &bull; Cool</b> and press to select.",
    "<b>Leaf on the screen?</b> That's Eco mode, which saves energy and lets the home drift warmer or cooler. On the newer "
    "one, tap the touch bar and choose Heat or Cool. On the older one, press the ring, turn to <b>Eco</b>, and choose "
    "<b>Stop Eco</b>.",
], "p": ("<b>Heat &bull; Cool</b> keeps the home between two temperatures. Please keep doors and windows closed while it's "
         "running, and keep settings moderate. If a setting won't change, the thermostat may be locked to a range; text us "
         "and we'll adjust it.")}

HOWTO_THERMOSTAT = {"h": "A/C &amp; Heat", "icon": "snow", "steps": [
    "Use the wall thermostat to choose <b>Cool</b> or <b>Heat</b>.",
    "Set the temperature with the up and down arrows.",
    "Keep doors and windows closed while it runs, and please keep settings moderate.",
]}

HOWTO_TV = {"h": "TV &amp; Streaming", "icon": "tv", "p": (
    "You're welcome to use the smart TV — the remote is on the coffee table or TV console. "
    "If you sign in to any streaming apps, please sign out before you leave.")}

HOWTO_UMBRELLAS = {"h": "Patio Umbrellas", "icon": "sun", "p": (
    "Enjoy the shaded seating outside — but please close the umbrellas whenever it gets windy and when "
    "you're done for the day. Sedona gusts come up fast and can tip them over.")}

# ----------------------------------------------------------- PROPERTIES ----
ADDRESS = "1580 W State Route 89A, Lot 6 · Sedona, AZ 86336"
WIFI_NETWORK = "Traumeri_WiFi"
WIFI_BACKUP = "Traumeri_HotSpot"  # backup network, same password
WIFI_PASSWORD = "5edon@123"
BRAND = {"name": "Traumeri Sedona", "mark": "T", "logo": VEEDU_LOGO}
GUIDE_FOR = "Traumeri Casita &amp; Traumeri Casa"

# Walking map for the Traumeri lot: same places file as Casa Verde, with walk
# times from the Traumeri lot. "notes" replaces KML notes written from Casa
# Verde's point of view.
TRAUMERI_WALK_MAP = {
    "title": "Walkable from Traumeri",
    "text": ("Restaurants, coffee, groceries, parks, and trailheads within a short walk of the house. "
             "Tap a pin or a name for details and walking directions."),
    "kml": "assets/maps/west-sedona-walking.kml",
    "home": {"name": "Traumeri Casita & Casa", "address": "1580 W State Route 89A, Sedona, AZ 86336",
             "lat": 34.8655567, "lng": -111.7881266},  # from OwnerRez
    "notes": {
        "Spa of Sedona": "Full-service day spa on 89A for post-hike massages and facials.",
        "Northview Park / Northview Road": "Quiet neighborhood green space just south of 89A for easy morning or sunset strolls.",
        "Starbucks Coffee Company (89A)": "Early-opening coffee stop for pre-sunrise hikes.",
        "Walgreens": "Late-night pharmacy, toiletries, snacks, and travel essentials.",
    },
}

CASITA = {
    "slug": "casita",
    "short_name": "Casita",  # name under the home-screen icon
    "name": "Traumeri Casita",
    "walk_map": dict(TRAUMERI_WALK_MAP, home=dict(TRAUMERI_WALK_MAP["home"], name="Traumeri Casita")),
    "title_word": "Hideaway",
    "tagline": "A cozy 1-bedroom casita with a private hot tub, steps from West Sedona's restaurants and trails.",
    "overview": ("Traumeri Casita is the smaller of two independent homes on a quiet, gated Sedona "
        "compound — a stylish 1-bedroom retreat built for couples, small families, or solo travelers who want "
        "to be walking distance from West Sedona's restaurants, coffee shops, and trailheads without giving up "
        "privacy. The queen bedroom and a sectional that turns into a queen bed sleep up to 3 guests, "
        "and a private side patio holds a hot tub for five beneath open red-rock-and-mountain views."),
    "stats": [("Bedrooms","1"), ("Bathrooms","1"), ("Max Guests","3"),
              ("To Uptown Sedona","~10 min"), ("To Tlaquepaque","~8 min"), ("To Devil's Bridge","~12 min")],
    "checkin": "4:00 PM", "checkout": "11:00 AM",
    "entry": "Self check-in with a smart lock — your door code is sent about 24 hours before arrival. Enter through the patio.",
    "parking_spot": "3", "parking_note": "1 dedicated spot — Space #3. Please keep the open area between spots clear for the other home's guests.",
    "amenities": ["Private hot tub (seats 5)","Queen bed + queen sleeper sofa",
        "Sleeper sofa & smart TV","Kitchenette with a 2-burner electric cooktop and a microwave that doubles as an air fryer (no full-size oven)",
        "Coffee nook","Front patio seating","Side patio dining area",
        "In-unit washer/dryer","High-speed WiFi","Free parking (1 spot)","Pet friendly (pet fee applies)"],
    "rooms_note": "1 queen bed plus a sectional in the living room that turns into a queen bed (see Around the House).",
    "lockbox": "Attached to the hot tub, on the side patio.",
    "lock_steps": SMARTLOCK_STEPS, "lock_note": SMARTLOCK_NOTE,
    "checkout_steps": ["Leave beds and used towels where they are.", "There's no dishwasher here, so leave used dishes in the sink.",
                       "Turn off the lights.", "Lock all doors and windows."],
    "howtos": [TRAUMERI_HOT_TUB, HOWTO_HOT_TUB_CASITA, HOWTO_SLEEPER, HOWTO_COFFEE_KMINI, HOWTO_SPLIT_AC, HOWTO_GRILL_CASITA,
               howto_trash("There are two shared trash bins by the mailbox."),
               HOWTO_TV, HOWTO_UMBRELLAS],
    "photos": [
        ("https://a0.muscache.com/im/pictures/hosting/Hosting-U3RheVN1cHBseUxpc3Rpbmc6MTQ4MjA1MjUzMjkyOTA4MjM1NA==/original/322dcd9c-a460-4a1b-92de-258159199cc4.jpeg?im_w=1440", "Traumeri Casita exterior"),
        ("https://a0.muscache.com/im/pictures/hosting/Hosting-U3RheVN1cHBseUxpc3Rpbmc6MTQ4MjA1MjUzMjkyOTA4MjM1NA==/original/d818c5af-fb22-44e9-b802-e8aae62e1bfb.jpeg?im_w=1440", "Living room"),
        ("https://a0.muscache.com/im/pictures/hosting/Hosting-U3RheVN1cHBseUxpc3Rpbmc6MTQ4MjA1MjUzMjkyOTA4MjM1NA==/original/a71d581c-ee22-4e17-ad41-51e6e0d5d69f.jpeg?im_w=1440", "Private hot tub"),
        ("https://a0.muscache.com/im/pictures/hosting/Hosting-U3RheVN1cHBseUxpc3Rpbmc6MTQ4MjA1MjUzMjkyOTA4MjM1NA==/original/9addbf9e-3ebc-42ab-9ee9-43671a1622b1.jpeg?im_w=1440", "Bedroom"),
        ("https://a0.muscache.com/im/pictures/hosting/Hosting-U3RheVN1cHBseUxpc3Rpbmc6MTQ4MjA1MjUzMjkyOTA4MjM1NA==/original/f66d6687-8f8e-4cf8-9d88-aa1db793d1a6.jpeg?im_w=1440", "Kitchen"),
    ],
    "overrides": {"PROPERTY_RULES": CASITA_RULES},
}

CASA = {
    "slug": "casa",
    "theme": "blue",  # desert-sky blue palette, see .theme-blue in style.css
    "short_name": "Casa",  # name under the home-screen icon
    "name": "Traumeri Casa",
    "walk_map": dict(TRAUMERI_WALK_MAP, home=dict(TRAUMERI_WALK_MAP["home"], name="Traumeri Casa")),
    "title_word": "Retreat",
    "tagline": "A spacious 2-bedroom home with two patios, a hot tub, and a fire pit — sleeps up to 6.",
    "overview": ("Traumeri Casa is the larger of two independent homes on the same quiet Sedona compound — "
        "a fully remodeled 2-bedroom retreat with a king bedroom, a queen bedroom, and a sleeper sofa, "
        "comfortably sleeping up to six. Soak in the hot tub on the back patio, then gather in the paved outdoor "
        "living area in the middle of the property, with a fire pit, a BBQ grill, and a long dining table set "
        "against red rock and mountain views. Two dedicated parking spots are just steps from the door."),
    "stats": [("Bedrooms","2"), ("Bathrooms","2"), ("Max Guests","6"),
              ("To Uptown Sedona","~10 min"), ("To Tlaquepaque","~8 min"), ("To Devil's Bridge","~12 min")],
    "checkin": "4:00 PM", "checkout": "11:00 AM",
    "entry": "Self check-in with a Schlage Encode smart lock — your door code is sent about 24 hours before arrival. Enter through the patio.",
    "parking_spot": "1–2", "parking_note": "2 dedicated spots — Spaces #1 and #2. Please keep the open area between spots clear for the other home's guests.",
    "amenities": ["Private hot tub on the back patio","Fire pit on the paved patio","BBQ grill","King bed + queen bed + queen sleeper sofa",
        "Fully remodeled kitchen with coffee nook","Dining seats up to 6","Front patio seating","In-unit washer/dryer",
        "High-speed WiFi","Free parking (2 spots)","Pet friendly (pet fee applies)"],
    "rooms_note": "1 king bedroom, 1 queen bedroom, plus a sectional in the living room that turns into a queen bed (see Around the House) — comfortably sleeps up to 6.",
    "lockbox": "On the front patio, attached to the railing.",
    "lock_steps": SCHLAGE_ENCODE_STEPS, "lock_note": SCHLAGE_ENCODE_NOTE,
    "checkout_steps": ["Leave beds and used towels where they are.", "Put used dishes in the dishwasher.",
                       "Turn off the lights.", "Lock all doors and windows."],
    "howtos": [TRAUMERI_HOT_TUB, HOWTO_HOT_TUB_CASA, HOWTO_SLEEPER, HOWTO_INDUCTION, HOWTO_SMART_SINK, HOWTO_COFFEE_KDUO,
               HOWTO_THERMOSTAT, HOWTO_GRILL_CASA, howto_trash("There are two shared trash bins by the mailbox."), HOWTO_TV, HOWTO_UMBRELLAS],
    "photos": [
        ("https://a0.muscache.com/im/pictures/hosting/Hosting-U3RheVN1cHBseUxpc3Rpbmc6MTQ3NjQwODgyNzUzODIzNzEzNQ==/original/43e0a778-5d90-4fd0-9310-42700ad99d88.jpeg?im_w=1440", "Traumeri Casa exterior"),
        ("https://a0.muscache.com/im/pictures/hosting/Hosting-U3RheVN1cHBseUxpc3Rpbmc6MTQ3NjQwODgyNzUzODIzNzEzNQ==/original/8ea11539-f9f7-4f28-8037-215eea4c2a53.jpeg?im_w=1440", "Living room"),
        ("https://a0.muscache.com/im/pictures/hosting/Hosting-U3RheVN1cHBseUxpc3Rpbmc6MTQ3NjQwODgyNzUzODIzNzEzNQ==/original/aaf065f1-c3d2-405b-8638-1440b4edfab8.jpeg?im_w=1440", "Private hot tub & patio"),
        ("https://a0.muscache.com/im/pictures/hosting/Hosting-U3RheVN1cHBseUxpc3Rpbmc6MTQ3NjQwODgyNzUzODIzNzEzNQ==/original/e9ba9029-95fd-4056-aa0f-acd777cfed7b.jpeg?im_w=1440", "Bedroom"),
        ("https://a0.muscache.com/im/pictures/hosting/Hosting-U3RheVN1cHBseUxpc3Rpbmc6MTQ3NjQwODgyNzUzODIzNzEzNQ==/original/1b2b63d5-0825-4899-b727-047395939421.jpeg?im_w=1440", "Kitchen"),
    ],
}


# ------------------------------------------------- CASA VERDE (50 View Dr) ---
# A separate home, not on the Traumeri compound. "overrides" replaces any of
# the shared values above for this page only; everything else is shared.
CASAVERDE = {
    "slug": "casaverde",
    "short_name": "Casa Verde",  # name under the home-screen icon
    "theme": "verde",  # modern green palette, see .theme-verde in style.css
    "name": "Casa Verde @West Sedona",
    "title_word": "Getaway",
    "tagline": "A pet-friendly 3-bedroom, 3-bath West Sedona home with an 8-person hot tub, a grill, and a fenced yard.",
    "overview": ("Casa Verde is a pet-friendly 3-bedroom, 3-bath home in West Sedona, minutes from the shops, "
        "restaurants, and trailheads along SR 89A. Spend the day on the red rock trails, then fire up the grill, "
        "eat outside, and finish the evening in the 8-person hot tub under Sedona's dark skies. There's room for "
        "families, friend groups, two couples traveling together — and your dog."),
    "stats": [("Bedrooms","3"), ("Bathrooms","3"), ("Max Guests","8"),
              ("To Uptown Sedona","~10 min"), ("To Tlaquepaque","~8 min"), ("To Devil's Bridge","~12 min")],
    "checkin": "4:00 PM", "checkout": "11:00 AM",
    "entry": "Self check-in with a Yale smart lock — your door code is sent before arrival.",
    "lockbox": "At the end of the driveway, on the wall next to the water heater.",
    "lock_steps": [
        "<b>Wake it up:</b> tap the Yale logo at the top of the keypad.",
        "<b>Enter your code:</b> type your door code, then press the checkmark (✓).",
        "<b>Unlock:</b> you'll hear the motor engage and the keypad light will flash as the door unlocks.",
    ],
    "checkout_steps": ["Leave beds and used towels where they are.", "Put used dishes in the dishwasher.",
                       "Turn off the lights.", "Lock all doors and windows."],
    "howtos": [HOWTO_HOT_TUB, HOWTO_HOT_TUB_CASAVERDE, HOWTO_GRILL_CASAVERDE, HOWTO_BIDET_KC2, HOWTO_COFFEE_KDUO, HOWTO_NEST,
               howto_trash("The trash bins are at the end of the driveway."), HOWTO_TV],
    "parking_spot": "4", "parking_note": ("The driveway fits up to 4 standard-sized cars in a 2×2 layout (two side by side, "
        "with room for two more directly behind them). When you arrive, pull right into the driveway. A larger vehicle or trailer "
        "fits too, but it may leave room for fewer than 4 vehicles."),
    "amenities": ["8-person Caldera Cantabria hot tub","Outdoor grill & outdoor dining","Fire pit","Fenced private yard with lawn & play area",
        "Sun loungers","King, Queen, and Twin XL-over-Queen bunk + sleeper sofa",
        "3 full bathrooms (two with electric bidets)","Full kitchen with dishwasher and Keurig K-Duo coffee maker",
        "Washer & dryer","Central A/C & heating","Smart TV & board games","Pack 'n Play & kids' dinnerware",
        "High-speed WiFi","Free driveway parking (4 cars)","Pet friendly (up to 2, pet fee applies)"],
    "walk_map": {
        "title": "Walkable from Casa Verde",
        "text": ("Restaurants, coffee, groceries, parks, and trailheads within a short walk of the house. "
                 "Tap a pin or a name for details and walking directions."),
        # Places come from a KML file, e.g. exported from Google My Maps
        # (Export to KML/KMZ > "Export to a .KML file"). Replace the file to update the map.
        "kml": "assets/maps/west-sedona-walking.kml",
        "home": {"name": "Casa Verde", "address": "50 View Dr, Sedona, AZ 86336",
                 "lat": 34.8621673, "lng": -111.7892974},  # from OwnerRez
    },
    "rooms_note": ("Primary bedroom with a King bed, a second bedroom with a Queen bed, a bunk room with a Twin XL over a "
        "Queen bunk bed, plus a sleeper sofa in the living room."),
    "photos": [
        ("https://uc.orez.io/i/1bf29ee0e4594b96bb8643ce6ee1e822-Large", "Casa Verde @West Sedona"),
        ("https://uc.orez.io/i/b8469a8a33e6401baed437d67b1b415d-Large", "Casa Verde @West Sedona"),
        ("https://uc.orez.io/i/300a544dc92640c49242a3ba28020ff8-Large", "Casa Verde @West Sedona"),
        ("https://uc.orez.io/i/c5ad070a49aa4263997c7cdc464d9fd5-Large", "Casa Verde @West Sedona"),
        ("https://uc.orez.io/i/ad212a4fd25b4403932eba8e7db5ff91-Large", "Casa Verde @West Sedona"),
    ],
    "overrides": {
        "BRAND": {"name": "Casa Verde Sedona", "mark": "C", "href": "#stay", "logo": VEEDU_LOGO},
        "GUIDE_FOR": "Casa Verde @West Sedona",
        "ADDRESS": "50 View Dr · Sedona, AZ 86336",
        "WIFI_NETWORK": "CasaVerde_WIFI",
        "WIFI_PASSWORD": "5edon@123",
        "DINING_INTRO": DINING_INTRO.replace("from the casitas", "from Casa Verde"),
        "DINING_TIP": DINING_TIP.replace("For West Sedona walkable options, ", "Close to home, ")
                                .replace(" are a 5–10 minute walk from the casitas — no car needed.",
                                         " are just a few minutes away in West Sedona."),
        "DINING": [dict(d, time="West Sedona", tags=["Nearby"] + d["tags"][1:],
                        desc=d["desc"].replace("One of the few true walk-to spots from the casitas.",
                                               "Just a few minutes away in West Sedona."))
                   if d["name"] == "ChocolaTree Organic Eatery" else d for d in DINING],
        "HIKES_INTRO": HIKES_INTRO.replace("from the casitas", "from Casa Verde"),
        "GUEST_TIPS": [
            {"h":"Getting Around","p":"A car is recommended for trailheads and day trips. Groceries, cafés, and restaurants along SR 89A in West Sedona are just a few minutes away. Download the AllTrails app before hiking for real-time conditions and closures."}
            if t["h"] == "Getting Around" else
            {"h":"Quiet Hours","p":"In line with City of Sedona ordinances, please keep noise to a minimum between 9:00 PM and 8:00 AM — Casa Verde is on a residential street with neighbors close by."}
            if t["h"] == "Quiet Hours" else t
            for t in GUEST_TIPS],
        "PROPERTY_RULES": [
            {"h":"Quiet Hours","p":"Casa Verde is in a residential neighborhood — please keep noise to a minimum between 9 PM and 8 AM. The home has a noise monitor. " + CAMERAS_TEXT},
            VISITORS_RULE,
            SMOKING_RULE,
            {"h":"Fireplace","p":"Please don't use the fireplace."},
            {"h":"Pets","p":"Up to 2 pets are welcome with a pet fee. No approval is needed within that limit; if you'd like to bring more pets, please reach out first. Pets may never be left alone in the home. Please keep pets off the beds and out of the hot tub, and clean up after them in the yard."},
        ] + STAY_RULES + [BREAKAGES_RULE],
        "WIFI_BACKUP": None,
    },
}


# --------------------------------------------------------- LANDING PAGE ----
# The homes listed on index.html, in order, plus the landing page's own copy.
LANDING = {
    "properties": [CASITA, CASA, CASAVERDE],
    "guide_names": "Traumeri Casita, Traumeri Casa, and Casa Verde",
    "lede": ("Three private red-rock homes in West Sedona, each with its own hot tub, and a full local guide "
             "to the trails, restaurants, vortexes, and views nearby."),
    "overrides": {
        "BRAND": {"name": "Veedu Stays Sedona", "mark": "V", "logo": VEEDU_LOGO},
        "ADDRESS": "West Sedona · Sedona, Arizona",
        "GUIDE_FOR": "Traumeri Casita, Traumeri Casa &amp; Casa Verde",
    },
}
