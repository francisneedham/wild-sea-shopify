"""Build destination metaobject templates from legacy content (data/legacy_website).

Writes templates/metaobject/destinations.{suffix}.json for the six non-Socotra
destinations plus data/destinations/legacy-content/files.json (photos to upload to
Shopify Files as shopify://shop_images/<filename>). Copy is condensed from the
legacy detail pages and 2025/2026 brochures; prices are deliberately omitted.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = ROOT / 'data/legacy_website/pages'
OUT = ROOT / 'data/destinations/legacy-content'
SOURCES = {
    'djibouti': '9346c0427bd444d8', 'gabon': '7b61a8c31739b987', 'los-roques': 'b0429eab8c3144c6',
    'socotra-fly': '506fea21be0066ea', 'nubian-reef': '9b068baa285b7186', 'nubian-flat': '20c33697ce4d674a',
    'nubian-reef-gallery': 'a5753c3c4aed3223',
}


def legacy_images(key):
    page = json.loads((PAGES / f'{SOURCES[key]}.json').read_text())
    urls = []
    for image in page['images']:
        url = re.sub(r'\?.*', '', image['url'])
        if 'squarespace' in url and url not in urls:
            urls.append(url)
    return urls


FILES = {}
JOURNAL_PATH = OUT / 'files-journal.json'
JOURNAL = json.loads(JOURNAL_PATH.read_text()) if JOURNAL_PATH.exists() else {}


def img(dest, n, alt):
    """Register legacy photo n (1-based, page order) and return its shop_images reference."""
    source = 'nubian-reef-gallery' if dest == 'nubian-reef' and isinstance(n, str) else dest
    index = int(str(n).lstrip('g'))
    name = f'wildsea-{dest}-{str(n) if isinstance(n, str) else f"{n:02d}"}.jpg'
    FILES[name] = {'url': legacy_images(source)[index - 1] + '?format=2500w', 'alt': alt}
    uploaded = JOURNAL.get(name, {}).get('filename')  # actual Shopify filename after upload (may be .webp)
    return f'shopify://shop_images/{uploaded or name}'


def blocks(prefix, items):
    keys = [f'{prefix}-{i + 1}' for i in range(len(items))]
    return {'blocks': dict(zip(keys, items)), 'block_order': keys}


def point(icon, text):
    return {'type': 'point', 'settings': {'icon': icon, 'text': text}}


def spec(label, value):
    return {'type': 'spec', 'settings': {'label': label, 'value': value}}


def button(label, target='booking', style='dark', icon='arrow-right'):
    return {'type': 'button', 'settings': {'label': label, 'target': target, 'style': style, 'icon': icon}}


def card(**settings):
    return {'type': 'card', 'settings': settings}


def photo(dest, n, group, caption, featured=False):
    return {'type': 'photo', 'settings': {'image': img(dest, n, caption), 'group': group, 'caption': caption, 'featured': featured}}


def question(q, a):
    return {'type': 'question', 'settings': {'question': q, 'answer': a}}


def nav(links):
    return {'type': 'destination-nav', 'settings': {'label': 'Explore this fishing trip'},
            **blocks('link', [{'type': 'link', 'settings': {'label': l, 'anchor': a}} for l, a in links])}


def news(handles, kicker='Reports from the water'):
    return {'type': 'home-news', 'settings': {'kicker': kicker, 'heading': 'Latest news.', 'link': 'shopify://blogs/news',
                                              'link_label': 'All news', 'color_scheme': 'scheme-1'},
            **blocks('story', [{'type': 'story', 'settings': {'article': f'news/{h}'}} for h in handles])}


def template(sections):
    return {'sections': sections, 'order': list(sections)}


NAV_DEFAULT = [('The fishing', 'the-fishing'), ('Seasons', 'seasons'), ('Trip options', 'trip-options'),
               ('Boats & camp', 'boats-camp'), ('Gallery', 'trip-gallery'), ('Equipment', 'equipment'),
               ('What’s included', 'inclusions')]
GUARANTEE = question('Are catches and fishing spots guaranteed?', '<p>No. Fishing depends on wind, sea conditions, currents and fish activity. Our guides adjust the daily plan around the conditions. Gallery photographs show past experiences, not guaranteed results.</p>')
CONFIRM = question('How are dates and prices confirmed?', '<p>Send a booking enquiry with your preferred window. Our team personally confirms departures, space, pricing and terms before anything is booked.</p>')
CLOSED = question('Can I book this trip now?', '<p>Not at the moment. Sudan expeditions are temporarily closed. Register your interest and our team will contact you as soon as departures reopen.</p>')
SUDAN_SAFETY = question('What about safety and travel advice?', '<p>Departures stay closed until conditions allow. Before any trip reopens, our team reviews current travel advice. Travel, medical and evacuation insurance are required, and fishing guides are trained in emergency first response.</p>')
SUDAN_TRAVEL = question('How do I get to Port Sudan?', '<p>The expedition starts and ends in Port Sudan. The original itinerary recommends Ethiopian Airlines via Addis Ababa; our team helps find the best flight for your departure once trips reopen.</p>')
SUDAN_VISA = question('What about the visa?', '<p>We arrange the tourist visa with a copy of your passport by email. Your passport must be valid for at least six months and contain no Israeli visas. Allow about one month, so send your passport as soon as you book. No vaccinations are required.</p>')


def callout(text='Want help choosing your tackle? Our guides can check your setup and recommend expedition-ready gear.'):
    return {'callout_text': text, 'callout_link_label': 'Explore the lure selection', 'callout_link': 'shopify://collections/all',
            'callout_button_label': 'Request equipment checklist', 'callout_button_target': 'brochure'}


def enquiry(heading, text, kicker='Your next fishing story', primary='Book your fishing trip'):
    return {'type': 'destination-cta', 'settings': {'kicker': kicker, 'heading': heading, 'text': text,
                                                    'primary_label': primary, 'secondary_label': 'Request the brochure'}}


def booking(title, summary, book='Book now'):
    return {'type': 'destination-booking-bar', 'settings': {'title': title, 'summary': summary, 'brochure_label': 'Brochure', 'book_label': book}}


def hero(dest, n, alt, tagline, intro, button_label='Book your fishing trip'):
    return {'type': 'destination-hero', 'settings': {'image': img(dest, n, alt), 'image_alt': alt, 'kicker': 'Guided fishing expedition',
                                                     'tagline': tagline, 'intro': intro, 'button_label': button_label,
                                                     'scroll_label': 'Explore the fishing', 'scroll_anchor': 'the-fishing'}}


def editorial(dest, n, alt, caption, anchor=None, reverse=False, flush=False, background='none', items=(), **settings):
    section = {'type': 'destination-editorial', 'settings': {**({'anchor': anchor} if anchor else {}), 'background': background,
                                                             **({'flush_top': True} if flush else {}), **settings,
                                                             'image': img(dest, n, alt), 'image_alt': alt, 'caption': caption, 'reverse': reverse}}
    if items:
        prefix = items[0]['type']
        section.update(blocks(prefix, list(items)))
    return section


def cards(style, items, anchor=None, background='none', **settings):
    return {'type': 'destination-cards', 'settings': {'style': style, **({'anchor': anchor} if anchor else {}), 'background': background, **settings},
            **blocks('card', items)}


def gallery(dest, intro, photos):
    return {'type': 'destination-gallery', 'settings': {'anchor': 'trip-gallery', 'background': 'sage', 'kicker': 'Actual expedition photographs',
                                                        'heading': 'This is why we go.', 'intro': intro, 'all_label': 'All photos',
                                                        'note': 'Open any photograph to view it in full. Catch photographs show past experiences, not guaranteed results.'},
            **blocks('photo', [photo(dest, *p) for p in photos])}


def inclusions(included, extras, note='Your personal quotation confirms the final itinerary, price, accommodation and all inclusions before booking.'):
    return cards('inclusions', [
        card(kicker='Services during the trip', heading='Included in the trip', list='\n'.join(included), list_icon='check'),
        card(kicker='Quoted separately', heading='Plan for these extras', list='\n'.join(extras), list_icon='plus'),
    ], anchor='inclusions', background='stone', kicker='Know what you’re booking', heading='The package, clearly.', note=note)


def faq(heading, questions):
    return {'type': 'destination-faq', 'settings': {'kicker': 'From first enquiry to first cast', 'heading': heading}, **blocks('question', questions)}


D = 'djibouti'
djibouti = template({
    'hero': hero(D, 8, 'An angler holding a giant trevally on the rocks in Djibouti', 'The last frontier.',
                 'Strong currents. Remote islands. Giant trevally.\nEight full fishing days from a liveaboard, with GT from the rocks.'),
    'nav': nav([('The fishing', 'the-fishing'), ('Seasons', 'seasons'), ('Trip schedule', 'trip-options'), ('Liveaboard', 'boats-camp'),
                ('Gallery', 'trip-gallery'), ('Equipment', 'equipment'), ('What’s included', 'inclusions')]),
    'fishing': editorial(D, 4, 'Powerful tidal currents in the Strait of Goubet', 'The Strait of Goubet: a channel between two seas, with currents like a river.',
                         anchor='the-fishing', kicker='Where the Red Sea meets the Gulf of Aden', heading='One of the last\nfrontiers for\nGT hunters.',
                         text='<p>Djibouti sits between the Gulf of Aden and the Red Sea. Nutrients, strong currents and pelagic fish moving between the Indian Ocean and the Red Sea make it an exceptional fishery. With no human structures along much of the coast, the sea remains pristine.</p><p>Wildsea was the first operator to offer a liveaboard trip here. The mothership lets us fish the best spots at the best times and change area with the weather and fishing conditions.</p>',
                         items=[point('fish', 'Giant trevally as the primary target'), point('compass', 'Liveaboard that moves with the conditions'),
                                point('waves-horizontal', 'Popping, jigging, shore & light casting'), button('Plan my fishing trip')]),
    'techniques': cards('techniques', [
        card(number='01', heading='The Strait of Goubet', kicker='Currents & pelagics', text='<p>A small, very tidal channel between two seas. Big GTs fight in a river of current, alongside huge mahi mahi, kingfish and sailfish. Night popping is a highlight when conditions allow.</p>'),
        card(number='02', heading='The Seven Brothers', kicker='GT from the rocks', text='<p>Flat, easy-to-wade rocky coast and one of the best places in the world to target big GT from the shore. Big queenfish on ultra-light tackle too.</p>'),
        card(number='03', heading='Mucha & Maskali', kicker='Islands & reef', text='<p>Island reefs on the liveaboard route. Light tackle is productive for reef species and pelagics, with mangrove mouths for queenfish, small GT and barracuda.</p>'),
    ], background='sage', kicker='Where you’ll fish', heading='Three grounds. One liveaboard.',
        intro='The main fishing areas on the liveaboard route: the Strait of Goubet, Mucha and Maskali Islands, and the Seven Brothers.',
        strip_label='Also in these waters', strip_text='Sailfish · Mahi mahi · Kingfish · Queenfish · Red snapper · Groupers · Emperors · Barracuda'),
    'seasons': cards('seasons', [
        card(kicker='Spring window', heading='April — May', text='<p>Our recent spring seasons ran weekly trips from early April to late May.</p>'),
        card(kicker='Autumn window', heading='October — November', text='<p>The autumn season opens in October and runs into November.</p>'),
    ], anchor='seasons', kicker='Timing matters', heading='Choose your fishing window.',
        intro='Djibouti is fished in spring and autumn. Your guides plan each day around wind, tide and current.',
        note='Windows reflect our recent 2025–2026 seasons. Exact departures are confirmed by our team.'),
    'options': cards('options', [
        card(kicker='The classic Djibouti trip', heading='Liveaboard expedition.', text='<p>Eight full days of fishing from the liveaboard, moving between areas during the trip. The boat leaves Djibouti port early on day two.</p>',
             specs='Day 1 | Arrival, hotel night or straight to the boat\nDays 2–9 | 8 full fishing days\nDay 10 | Breakfast & lunch on board, airport transfer\nBase | Liveaboard schooner', button_label='Enquire about the liveaboard', button_target='booking'),
        card(kicker='The ultimate land-based challenge', heading='Shore fishing.', text='<p>A trip built around landing GT from the rocks. Our head guide opens with a full briefing on technique, positioning, drag settings and safety, then stays with you on the rocks.</p>',
             specs='Focus | Giant trevally from the shore\nGrounds | Seven Brothers rocks\nBriefing | Technique, drag & safety\nPricing | Personal quotation', dark=True, button_label='Ask about shore fishing', button_target='booking'),
    ], anchor='trip-options', background='stone', kicker='Trip schedule', heading='Ten days. Eight on the water.',
        note='Trip pricing, confirmed departures and package details are supplied personally. Choose a preferred window in the enquiry form.', note_subtle=True),
    'boats': editorial(D, 16, 'The MSY Elegante schooner at anchor off Djibouti', 'The liveaboard follows the weather and the fish.',
                       anchor='boats-camp', kicker='Your home on the water', heading='MSY Elegante.\nA wooden schooner\nfor the long run.',
                       text='<p>Elegante is a beautiful wooden double-mast schooner. Generous interior and exterior space make it comfortable at sea and perfect for ending the day at a sheltered mooring.</p><p>Guest cabins have private bathrooms, showers and air conditioning. Italian management and crew bring 25 years of Red Sea experience.</p>',
                       items=[spec('Boat', 'Wooden double-mast schooner'), spec('Length', '25 metres'), spec('Width', '6.5 metres'),
                              spec('Speed', '10 knots cruise'), spec('Cabins', '3 double-bed and 4 twin, each with bathroom')]),
    'shore': editorial(D, 9, 'An angler casting from a wave-washed rock in Djibouti', 'GT from the rocks: the pinnacle of land-based fishing.',
                       reverse=True, flush=True, kicker='Djibouti shore fishing', heading='Land a GT\nfrom the rocks.',
                       text='<p>Catching a GT from the shore takes the challenge to an entirely new level. It demands skill, endurance and the right preparation to handle these apex predators in their own habitat.</p><p>Years of GT fishing across the Indian Ocean shaped this approach. When a GT smashes your lure, you feel the brute force that makes the species legendary, with our team beside you every step of the way.</p>',
                       items=[button('Get the full trip details', target='brochure', style='text', icon='download')]),
    'gallery': gallery(D, 'Catches, fishing grounds and life on board from our Djibouti expeditions.', [
        (8, 'Catches', 'A giant trevally landed on the rocks.', True), (3, 'Catches', 'GT from the shore, Djibouti style.'),
        (7, 'Catches', 'A sailfish brought alongside the boat.'), (17, 'Catches', 'A heavy GT taken on the popper.'),
        (5, 'Catches', 'A Napoleon wrasse from the reef.'), (20, 'Catches', 'Mahi mahi from the strong currents.'),
        (24, 'Catches', 'A red snapper on the boat.'), (19, 'Catches', 'Night popping can produce big GT.'),
        (13, 'Catches', 'A grouper from the shallows.'), (12, 'From the rocks', 'Releasing a GT among the rocks.'),
        (9, 'From the rocks', 'Casting into the surf from the Seven Brothers.'), (14, 'From the rocks', 'Another GT from the shore.'),
        (4, 'On the water', 'Current boiling through the Strait of Goubet.'), (28, 'On the water', 'One of Djibouti’s remote islands from above.'),
        (29, 'On the water', 'Sunset session in the shallows.'), (2, 'On the water', 'The volcanic coastline.'),
        (16, 'Liveaboard', 'The MSY Elegante at anchor.'), (1, 'Liveaboard', 'Djibouti’s flag in the rigging.'),
    ]),
    'equipment': cards('equipment', [
        card(kicker='Heavy & light popping', heading='Popping', specs='Heavy rod | 100–180 g · PE 8–10\nLight rod | 60–120 g · PE 4–5\nLine & leader | 80–100 lb braid · 150–170 lb leader\nLures | Poppers 70–130 g · stickbaits 15–24 cm'),
        card(kicker='Fast water, big fish', heading='Jigging', specs='Medium rod | Around 300 g jigs · PE 4\nHeavy rod | 400–500 g jigs · PE 6\nDepth | Usually 30–50 m in strong current\nJigs | 180–500 g'),
        card(kicker='Rocks & mangroves', heading='Shore & light tackle', specs='Shore GT | Same setup as heavy popping\nLight casting | PE 2 rod · 30–40 lb line\nLures | Small minnows & topwater\nKit | Sport shoes and a light backpack'),
    ], anchor='equipment', kicker='Arrive with the right setup', heading='Built for this kind of fishing.',
        intro='Heavy GT fishing in strong current demands tackle you can trust. Discuss your equipment with our guides before travelling.', **callout()),
    'inclusions': inclusions(['Single-cabin accommodation, full board', 'Cruise from and back to Djibouti', 'Airport transfers', 'Mineral water, tea, coffee and juice'],
                             ['Soft and alcoholic drinks', 'Visa', 'International flights', 'Tips and personal expenses']),
    'faq': faq('Plan your trip with our team.', [
        question('How do I get to Djibouti?', '<p>Djibouti is very well connected, with daily flights on Turkish Airlines, Qatar Airways, Ethiopian Airlines and flydubai. On day one you transfer to a hotel or straight to the boat, depending on your flight.</p>'),
        question('Do I need a visa?', '<p>Yes. The visa is not included in the trip. Ask our team to confirm current entry rules and passport requirements before you travel.</p>'),
        question('Is Djibouti safe?', '<p>Djibouti is considered one of the safest countries in Africa. Its strategic position means international navies patrol the sea. Confirm current travel advice before travelling.</p>'),
        question('Is this trip right for my fishing experience?', '<p>GT popping in strong current is physically demanding and requires strong tackle. Shore fishing adds a briefing and close guide support. Tell us your experience and goals so we can recommend the right trip.</p>'),
        GUARANTEE, CONFIRM]),
    'enquiry': enquiry('Make Djibouti\nyour next cast.', 'Tell us what you want to fish for. We’ll help shape the expedition.'),
    'news': news(['djibouti-a-week-of-shore-fishing-amp-explosive-gt-action', 'djibouti-autumn-fishing-report-non-stop-action-in-the-currents']),
    'booking': booking('Djibouti · GT popping', '8 fishing days · Liveaboard · Guided expedition'),
})

G = 'gabon'
gabon = template({
    'hero': hero(G, 1, 'An angler casting into the surf at sunset in Gabon', 'Tarpon in the surf.',
                 'Where rainforest meets ocean.\nFish the beaches and estuary of Loango National Park.'),
    'nav': nav([('The fishing', 'the-fishing'), ('Seasons', 'seasons'), ('Trip options', 'trip-options'), ('Lodge', 'boats-camp'),
                ('Gallery', 'trip-gallery'), ('Equipment', 'equipment'), ('What’s included', 'inclusions')]),
    'fishing': editorial(G, 4, 'An angler holding a tarpon in the surf at night', 'Actual catches from our Gabon trips. Fishing results vary.',
                         anchor='the-fishing', kicker='Loango National Park', heading='Fish barefoot\nfor fish over\n100 kg.',
                         text='<p>In Gabon you chase fish over 100 kg barefoot on the beach, especially at sunset and through the night. Conditions change with the weather, the tides and the shape of the estuary. It takes some fitness and skill with long rods in the surf, and that is what makes it unforgettable.</p><p>Loango is renowned for tarpon. Elephants walk the beach, hippos play in the surf, and more than 10% of Gabon’s marine territory is protected. Tourism is still undeveloped: a rare, untamed tropical coast.</p>',
                         items=[point('fish', 'Tarpon, threadfin, cubera & jacks'), point('waves-horizontal', 'Surf casting from the beach, day & night'),
                                point('compass', 'Lodge 100 m from the fishing'), button('Plan my fishing trip')]),
    'techniques': cards('techniques', [
        card(number='01', heading='Heavy spinning', kicker='Tarpon, threadfin & cubera', text='<p>Long rods and long casts into the waves from the beach, at sunset and overnight. Less brutal than GT popping, but it rewards perseverance with real trophy fish.</p>'),
        card(number='02', heading='Light jigging', kicker='Lagoon variety', text='<p>Small 30–80 g jigs in the river lagoon for large threadfin, powerful jacks and cubera. Tons of action and a big variety of species.</p>'),
        card(number='03', heading='Light casting', kicker='Mangroves & topwater', text='<p>Light rods in the mangroves for snapper, small jacks and barracuda, plus topwater poppers and walk-the-dog lures in the lagoon.</p>'),
    ], background='sage', kicker='What you’ll fish for', heading='Surf, lagoon and mangrove.',
        intro='Beach, estuary and lagoon fishing around the river mouth. The right lures and long casts make the difference.',
        strip_label='Common catches', strip_text='Tarpon · Threadfin · Jacks · Cubera snapper · Kob · Barracuda'),
    'seasons': cards('seasons', [
        card(kicker='Fishing season', heading='October — April', text='<p>The full beach and estuary season for the whole range of species.</p>'),
        card(kicker='Big tarpon peak', heading='Mid-November — January', text='<p>Tarpon are present all year, but these weeks bring the most encounters with big fish.</p>'),
    ], anchor='seasons', kicker='Timing matters', heading='Choose your fishing window.',
        intro='The season unfolds from October to April, with a statistical peak for big tarpon.',
        note='Conditions change with the weather, the tides and the shape of the estuary. Exact departures are confirmed by our team.'),
    'options': cards('options', [
        card(kicker='The classic Loango trip', heading='Six-day trip.', text='<p>Six days and six nights at the lodge on the river mouth, fishing the beach, estuary and lagoon.</p>',
             specs='Duration | 6 days, 6 nights\nLodge | On the river mouth\nFishing | Beach, estuary & lagoon\nLibreville | 1 hotel night included', button_label='Enquire about six days', button_target='booking'),
        card(kicker='More time for trophies', heading='Eight-day trip.', text='<p>Two extra days to work the tides and target big tarpon. Longer trips are quoted on request.</p>',
             specs='Duration | 8 days, 8 nights\nFocus | Trophy tarpon & threadfin\nExtended trips | On request\nPricing | Personal quotation', dark=True, button_label='Build my Gabon trip', button_target='booking'),
    ], anchor='trip-options', background='stone', kicker='Two ways to fish Gabon', heading='Choose your trip length.',
        note='Trip pricing, confirmed departures and package details are supplied personally. Choose a preferred window in the enquiry form.', note_subtle=True),
    'lodge': editorial(G, 5, 'The Gabon lodge raised among the trees at dusk', 'Eco-friendly comfort beside the river mouth.',
                       anchor='boats-camp', kicker='Your lodge on the river mouth', heading='Eco-lodge comfort.\nFishing at\nthe doorstep.',
                       text='<p>Air-conditioned bungalows with private showers and toilets offer a cool, restful base after the surf. Laundry is handled with an eco-conscious approach, part of our commitment to responsible tourism.</p><p>A talented chef prepares meals from the finest local ingredients, so you are full and rested for the next session. From the bar, watch the river meet the ocean.</p>',
                       items=[spec('Rooms', 'Air-conditioned double bungalows'), spec('Bathroom', 'Private shower and toilet'),
                              spec('Meals', 'Full board, chef-prepared'), spec('Location', 'About 100 m from the fishing')]),
    'travel': editorial(G, 8, 'Aerial view of the river and forest near Loango', 'From Libreville to the river mouth in two short hops.',
                        reverse=True, flush=True, kicker='Getting there', heading='Libreville.\nPort Gentil.\nLoango.',
                        text='<p>Fly Turkish Airlines or Air France to Libreville. Our team meets you at the airport and takes you to the hotel for one night.</p><p>The next day you take a short domestic flight to Port Gentil, then a scenic road transfer to the lodge on the river mouth.</p>',
                        items=[button('Get the full trip details', target='brochure', style='text', icon='download')]),
    'gallery': gallery(G, 'Catches, beaches and lodge life from our Gabon trips.', [
        (4, 'Catches', 'A tarpon in the surf at night.', True), (2, 'Catches', 'A threadfin from the beach at dusk.'),
        (3, 'Catches', 'Shared joy over a big threadfin.'), (9, 'Catches', 'A cubera snapper after dark.'),
        (10, 'Catches', 'Cubera snapper on the beach.'), (11, 'Catches', 'Another powerful cubera.'),
        (12, 'Catches', 'A threadfin in the shallows.'), (14, 'Catches', 'A kob from the surf.'),
        (13, 'Catches', 'A guitarfish on the sand.'), (1, 'Beach & estuary', 'Casting into the sunset.'),
        (16, 'Beach & estuary', 'Fighting a fish through the breaking waves.'), (17, 'Beach & estuary', 'Miles of empty beach.'),
        (15, 'Beach & estuary', 'Night falls over the Atlantic.'), (8, 'Beach & estuary', 'The river and forest from above.'),
        (5, 'Lodge', 'The lodge among the trees.'), (6, 'Lodge', 'A bungalow veranda.'), (7, 'Lodge', 'An air-conditioned bungalow room.'),
    ]),
    'equipment': cards('equipment', [
        card(kicker='Beach & surf', heading='Heavy spinning', specs='Main rod | 70–140 g · about 3 m\nReel | 6000–8000 size · PE 3–4\nLeader | 60–80 lb\nBig tarpon | 14000 reel · 80 lb braid · 250 lb leader'),
        card(kicker='River lagoon', heading='Light jigging', specs='Rod | PE 1.5–2\nJigs | 30–80 g\nAlso | Paddle tails on jig heads\nMangroves | 4000–5000 reel · 20 lb braid'),
        card(kicker='What to pack', heading='Lures', specs='Surf | Heavy 90–110 g stickbaits, sinking minnows\nTarpon | Plugs 70–90 g\nLagoon | Poppers 100–120 mm, walk-the-dog\nHooks | BKK Viper 41 or Raptor Z, 1/0–4/0'),
    ], anchor='equipment', kicker='Arrive with the right setup', heading='Built for the surf.',
        intro='Long casts, the right line and the right lure selection are vital. On request we can supply custom lures designed for Gabon.', **callout()),
    'inclusions': inclusions(['Double bungalow at the lodge, full board', 'One night in Libreville, bed and breakfast', 'Transfers and return Afrijet flight to Port Gentil',
                              'Road transfers between Port Gentil and Loango', 'Park entry and fishing fees'],
                             ['International flights', 'Visa', 'Alcoholic drinks', 'Meals and drinks in Libreville', 'Tips']),
    'faq': faq('Plan your trip with our team.', [
        question('How do I get to Gabon?', '<p>Fly to Libreville, usually with Turkish Airlines or Air France from major European cities. After a night in Libreville, a short domestic flight to Port Gentil and a road transfer take you to the lodge.</p>'),
        question('What about the visa?', '<p>Apply online: it is quick and simple. We provide the invitation letter, and the visa is paid on arrival. Ask our team for current fees and entry rules.</p>'),
        question('Do I need vaccinations?', '<p>Yellow fever vaccination is mandatory. Malaria prophylaxis is not required by law, but we strongly recommend it. Check with your doctor before travelling.</p>'),
        question('Is this trip right for my fishing experience?', '<p>Surf fishing needs some fitness and confidence casting long rods into the waves, often at night. Tell us your experience and goals so we can help you prepare.</p>'),
        GUARANTEE, CONFIRM]),
    'enquiry': enquiry('Make Gabon\nyour next cast.', 'Tell us what you want to fish for. We’ll help shape the trip.'),
    'news': news(['gabon-season-opener-week-3-fishing-report-1', 'gabon-season-opener-week-1-fishing-report'], kicker='Reports from the beach'),
    'booking': booking('Gabon · Tarpon in the surf', '6 or 8 days · Beach & estuary · Guided trip'),
})

L = 'los-roques'
los_roques = template({
    'hero': hero(L, 9, 'An angler wading with a permit on the Los Roques flats', 'Caribbean flats.',
                 'Bonefish, permit and tarpon on the fly.\nSix full fishing days across more than 350 islands and cays.'),
    'nav': nav([('The fishing', 'the-fishing'), ('Seasons', 'seasons'), ('Trip schedule', 'trip-options'), ('Posada', 'boats-camp'),
                ('Gallery', 'trip-gallery'), ('Tackle', 'equipment'), ('What’s included', 'inclusions')]),
    'fishing': editorial(L, 3, 'An angler kneeling in shallow water with a bonefish', 'Actual catches from our Los Roques trips. Fishing results vary.',
                         anchor='the-fishing', kicker='Over 350 islands and cays', heading='The essence of\nshallow-water\nfly fishing.',
                         text='<p>Los Roques offers more wading and stalking opportunities than almost any other saltwater destination. Some flats are vast, some are small “pancakes”, others are idyllic beach flats where bonefish hunt for crustaceans and baitfish.</p><p>Bonefish average 3–5 lb, and double figures are not unusual. Tarpon up to 100–120 lb are caught in growing numbers, and permit tail along the edges of the flats. A National Park since 1972, the archipelago has rested, and the fish act as if they have never seen a fly.</p>',
                         items=[point('fish', 'Bonefish, permit & tarpon on the fly'), point('users-round', 'Hosted by a Wildsea guide'),
                                point('sun', 'South of the hurricane track'), button('Plan my fishing trip')]),
    'techniques': cards('techniques', [
        card(number='01', heading='Bonefish', kicker='Flats & beach flats', text='<p>Catch more bonefish than you can count, sight-fishing transparent turquoise flats over white coral sand.</p>'),
        card(number='02', heading='Permit & tarpon', kicker='Specimen hunting', text='<p>Permit cruise and tail with almost zero fishing pressure. Big tarpon roam the flats, and baby tarpon live in the mangrove lagoons.</p>'),
        card(number='03', heading='Parrotfish & triggerfish', kicker='The new challenge', text='<p>Coral-feeding parrotfish are as hard as permit on the fly. Triggerfish, snook, jacks and barracuda add variety.</p>'),
    ], background='sage', kicker='What you’ll fish for', heading='The traditional three. And more.',
        intro='Ideal for avid anglers and novices alike. Chase numbers, or hunt one special fish.',
        strip_label='Also in these waters', strip_text='Snook · Horse-eye jack · Barracuda · Triggerfish · Sharks · Mackerel'),
    'seasons': cards('seasons', [
        card(kicker='Cooler months', heading='October — March', text='<p>Often higher numbers of large tarpon. If the baitfish are in, big tarpon are there in any season.</p>'),
        card(kicker='Low water', heading='March — September', text='<p>The best bonefishing, in super-skinny water, with tailing triggerfish and parrotfish.</p>'),
    ], anchor='seasons', kicker='Timing matters', heading='Good all year round.',
        intro='Fishing for all species is good year-round. The seasons shift the odds.',
        note='At the far south of the Caribbean, Los Roques sits off the track of the hurricanes that hit other islands.', note_icon='wind'),
    'options': cards('options', [
        card(kicker='Hosted fly fishing week', heading='Standard trip.', text='<p>A ground team meets you in Caracas. An early, short flight takes you to Gran Roque, and a full day of fishing awaits as soon as you are ready.</p>',
             specs='Fishing | 6 full guided days\nNights | 7 at the posada\nOn the water | Boat, driver & guide\nFlights | Caracas – Los Roques return', button_label='Enquire about the standard trip', button_target='booking'),
        card(kicker='More time for bucket-list species', heading='Extended stay.', text='<p>Daily Caracas – Los Roques flights make a longer stay easy. Add days for permit, monster tarpon or that record triggerfish.</p>',
             specs='Duration | On request\nFocus | Specimen hunting\nFlights | Daily connections\nPricing | Personal quotation', dark=True, button_label='Build my extended stay', button_target='booking'),
    ], anchor='trip-options', background='stone', kicker='Trip schedule', heading='Six days on the flats.',
        note='Every trip is accompanied by a Wildsea host and guide. Pricing and confirmed departures are supplied personally.', note_subtle=True),
    'posada': editorial(L, 11, 'The entrance of Posada Movida on Gran Roque', 'Your posada, a few metres from the water’s edge.',
                        anchor='boats-camp', kicker='Your base on Gran Roque', heading='Posada Movida.\nSimple comfort,\nsteps from the water.',
                        text='<p>Gran Roque is a tiny village with no cars, pastel-painted buildings and sandy streets. Life moves slowly, and the atmosphere is friendly and laid-back.</p><p>Our preferred lodge, Posada Movida, blends simple comfort with extraordinary attention, exquisite food and refreshing drinks. Each room has air conditioning, a private bathroom and hot water.</p>',
                        items=[spec('Rooms', 'Air-conditioned, private bathroom'), spec('Meals', 'Full board, packed lunch when fishing'),
                               spec('Extras', 'Laundry service and Wi-Fi'), spec('Location', 'Gran Roque village, by the water')]),
    'park': editorial(L, 15, 'Aerial view of Los Roques cays and reefs', 'A National Park since 1972, 80 miles from Caracas.',
                      reverse=True, flush=True, kicker='A protected archipelago', heading='Slow down.\nThe flats are\nwaiting.',
                      text='<p>Los Roques has some of the most breathtaking, unspoiled scenery in the Caribbean. More than 350 islands and cays rise from translucent water and coral beaches.</p><p>National Park protection since 1972 has kept the islands and reefs in their natural, pristine state.</p>',
                      items=[button('Get the full trip details', target='brochure', style='text', icon='download')]),
    'gallery': gallery(L, 'Fish, flats and posada life from our Los Roques trips.', [
        (9, 'Catches', 'A permit on the flats.', True), (1, 'Catches', 'A tarpon in shallow water.'),
        (8, 'Catches', 'A big tarpon landed on the beach.'), (19, 'Catches', 'Permit, the prize of the flats.'),
        (7, 'Catches', 'A parrotfish on the fly.'), (6, 'Catches', 'A triggerfish from the reef edge.'),
        (5, 'Catches', 'A barracuda in the shallows.'), (22, 'Catches', 'Tarpon from the mangroves.'),
        (3, 'Catches', 'A bonefish from the flats.'), (25, 'Catches', 'A double of jacks.'),
        (2, 'The flats', 'The archipelago from above.'), (17, 'The flats', 'Wading turquoise water.'),
        (21, 'The flats', 'Working the edge of the reef.'), (16, 'The flats', 'Sunset over Gran Roque.'),
        (11, 'Posada', 'Posada Movida.'), (12, 'Posada', 'A posada bedroom.'), (13, 'Posada', 'The posada dining room.'),
    ]),
    'equipment': cards('equipment', [
        card(kicker='Flats', heading='Bonefish', specs='Rod | #7–8\nLeader | 9 ft tapered 20 lb fluorocarbon\nTippet | 12–20 lb fluorocarbon\nFlies | Gotcha, Crazy Charlie, crabs · size 8–4'),
        card(kicker='Permit, trigger & parrotfish', heading='Precision casting', specs='Rod | #9–10\nTippet | 16–20 lb · parrotfish 25–30 lb\nFlies | Avalon Shrimp, Flexo Crab, EP Shrimp\nSizes | 6–2'),
        card(kicker='Tarpon & snook', heading='Heavy flats', specs='Rod | #11–12\nBaby tarpon | 50–60 lb fluorocarbon, 70 lb butt\nBig tarpon | 80–100 lb fluorocarbon\nFlies | Black Death, Deceivers, Tarpon Slider 2/0–4/0'),
    ], anchor='equipment', kicker='Arrive with the right setup', heading='Fly tackle for the flats.',
        intro='Use saltwater rods and reels with 250 m+ of backing, tropical fly lines and only high-quality hooks and components.',
        **callout('Want help choosing your flies and tackle? Our guides can check your setup before you travel.')),
    'inclusions': inclusions(['Meet and greet in Caracas, domestic airport assistance', 'Domestic flights Caracas – Los Roques – Caracas', 'Six days of guided fishing with boat, driver and guide',
                              'Seven nights at the posada, air-conditioned room', 'All meals, snacks and non-alcoholic drinks', 'Laundry and Wi-Fi'],
                             ['International flights', 'Caracas airport hotel night if needed', 'Meals in Caracas and bar drinks',
                              'Marine park fee and fishing licence, paid on arrival', 'Tips and personal expenses'],
                             note='We arrange all extra services. Their prices vary slightly, so they are quoted at the time of booking.'),
    'faq': faq('Plan your trip with our team.', [
        question('How do I get to Los Roques?', '<p>Fly to Caracas. Our ground team helps with the terminal change to your flight to Los Roques, or a hotel transfer depending on the schedule. A charter or domestic flight takes you to Gran Roque in the early morning.</p>'),
        question('Do I need a visa?', '<p>Many nationalities do not need a visa for Venezuela. Check the current requirements for your passport before travelling.</p>'),
        question('Do I need vaccinations?', '<p>No vaccinations are required for a trip to Los Roques.</p>'),
        question('Is travelling via Caracas safe?', '<p>Travel through Caracas has improved a lot in recent years, and our ground assistance welcomes you on arrival. Confirm current travel advice before travelling.</p>'),
        GUARANTEE, CONFIRM]),
    'enquiry': enquiry('Make Los Roques\nyour next cast.', 'Tell us which fish you dream of. We’ll help shape the trip.'),
    'news': news(['los-roques-trip-with-my-best-friend'], kicker='Reports from the flats'),
    'booking': booking('Los Roques · Fly fishing', '6 fishing days · 7 nights · Hosted trip'),
})

F = 'socotra-fly'
socotra_fly = template({
    'hero': hero(F, 9, 'A fly angler holding a parrotfish in clear shallow water on Socotra', 'Fly fishing frontier.',
                 'Parrotfish, trevally and GT on a single #9 rod.\nA pioneering fly expedition to Socotra’s remote coast.'),
    'nav': nav([('The fishing', 'the-fishing'), ('Seasons', 'seasons'), ('Trip schedule', 'trip-options'), ('Camp', 'boats-camp'),
                ('Gallery', 'trip-gallery'), ('Tackle', 'equipment'), ('What’s included', 'inclusions')]),
    'fishing': editorial(F, 1, 'A fly angler on a remote Socotra beach beneath the mountains', 'Remote beaches, cliffs and dunes. Fishing results vary.',
                         anchor='the-fishing', kicker='The Galápagos of the Indian Ocean', heading='25 species.\nOne rod.\nNo easy fish.',
                         text='<p>Socotra’s biodiversity makes it a true last frontier for fly fishing. Almost everything is fished on an #8 or #9 rod, whatever the species: simpler, but far more challenging when the same rod can meet 25 different fish.</p><p>This is still a pioneering trip. We have only started to explore the island’s fly potential, and we expect new discoveries. To give the best fishing, we take only a few anglers during the best moon phase.</p>',
                         items=[point('fish', 'Around 25 species on #8–9 rods'), point('users-round', 'Few anglers, best moon phase'),
                                point('compass', 'Remote, camp-based exploration'), button('Plan my fishing trip')]),
    'techniques': cards('techniques', [
        card(number='01', heading='Parrotfish', kicker='Beach & reef', text='<p>Four species of parrotfish, often found in schools while walking the beach. Strong tippet pulls them clear of the structure.</p>'),
        card(number='02', heading='Trevally & GT', kicker='Bluefin to giant', text='<p>Bluefin, yellow-spotted, big-eye and blue-barred trevally, plus GT for anglers ready for the toughest fight on a fly.</p>'),
        card(number='03', heading='Permit, bonefish & triggers', kicker='Sight fishing', text='<p>Permit, bonefish, milkfish, titan and blue triggerfish from the beaches. Fish here are selective: accuracy and finesse win.</p>'),
    ], background='sage', kicker='What you’ll fish for', heading='One island. Endless variety.',
        intro='Possible species from the beach on a #9 rod, from parrotfish to GT.',
        strip_label='Also in these waters', strip_text='Bohar snapper · Emperors · Green jobfish · Indian threadfin · Queenfish · Spanish mackerel · Pompano'),
    'seasons': cards('seasons', [
        card(kicker='Autumn window', heading='October', text='<p>Good fly fishing success as the winds drop after the summer.</p>'),
        card(kicker='Spring window', heading='March — April', text='<p>The second fly window, timed with the best moon phase.</p>'),
    ], anchor='seasons', kicker='Timing matters', heading='Choose your fishing window.',
        intro='Socotra can be fished safely for a little under four months a year.',
        note='Strong winds make the most productive spots impassable for about seven months a year. Exact departures are confirmed by our team.', note_icon='wind'),
    'options': cards('options', [
        card(kicker='Remote fly expedition', heading='Two weeks out there.', text='<p>We currently offer two-week fly trips to the most remote areas, with time to target the most uncommon and trophy species in this ocean.</p>',
             specs='Format | Two-week expedition\nGroup | Few anglers, best moon phase\nBoats | 2 local fishing boats\nBase | Coastal tented camp', button_label='Enquire about the fly expedition', button_target='booking'),
        card(kicker='Still pioneering', heading='An exploration mindset.', text='<p>Socotra’s fly fishing is still being discovered. Expect new spots, new species and the chance to try dredging for something big.</p>',
             specs='Beach rods | #8–9\nOffshore | #12, fast sinking line\nFocus | Sight fishing on foot\nPricing | Personal quotation', dark=True, button_label='Talk to our guides', button_target='booking'),
    ], anchor='trip-options', background='stone', kicker='Trip schedule', heading='Built for the remote coast.',
        note='Trip pricing, confirmed departures and package details are supplied personally. Choose a preferred window in the enquiry form.', note_subtle=True),
    'camp': editorial(F, 7, 'Sleeping tents on the sand at the Socotra fly fishing camp', 'A tented camp, not a hotel. The coast is part of the experience.',
                      anchor='boats-camp', kicker='Your coastal base camp', heading='Sleep by the sea.\nWake up to fish.',
                      text='<p>On Socotra the only way to fish is from a camp we run. Each angler has a double tent with mattress, sheets and pillows. Large dining and kitchen tents bring the group together.</p><p>A cook prepares simple, local food: fresh bread, rice, pasta, fish, eggs and, in season, lobster. Soft drinks are included. Alcohol is not sold on the island, but you may bring your own from other airports.</p>',
                      items=[spec('Tents', 'Individual double tent per angler'), spec('Water', '2,000-litre fresh-water tank & shower'),
                             spec('Support', 'Cook, interpreter and jeep'), spec('Comms', 'Satellite phones available')]),
    'boats': editorial(F, 3, 'A fly angler fighting a fish from the rocks on Socotra', 'Local boats reach beaches that are otherwise out of reach.',
                       reverse=True, flush=True, kicker='Small groups. Local boats.', heading='Four anglers.\nTwo boats.\nOne wild island.',
                       text='<p>We fish from local fibreglass boats, about eight metres long with 40 hp engines. Standard trips are based on four anglers fishing from two boats.</p><p>Fishing villages are few and far apart, sometimes reachable only by boat, beneath high cliffs, sand dunes and uninhabited islands.</p>',
                       items=[button('Get the full camp & trip details', target='brochure', style='text', icon='download')]),
    'gallery': gallery(F, 'Fish, beaches and camp life from our Socotra fly expeditions.', [
        (9, 'Catches', 'A parrotfish on the fly.', True), (2, 'Catches', 'Parrotfish and reel on the rocks.'),
        (4, 'Catches', 'A reef fish from the beach.'), (6, 'Catches', 'A triggerfish on the fly.'),
        (5, 'Catches', 'Triggerfish teeth, up close.'), (3, 'On the coast', 'Fighting a fish from the rocks.'),
        (1, 'On the coast', 'A remote beach beneath the mountains.'), (13, 'On the coast', 'Turquoise water and white sand from above.'),
        (12, 'On the coast', 'Waves over the reef at dusk.'), (10, 'On the coast', 'Sunset on the rocky shore.'),
        (11, 'On the coast', 'A local fisherman on the rocks.'), (7, 'Base camp', 'The camp’s sleeping tents.'),
        (8, 'Base camp', 'The dining table, set beside the sea.'),
    ]),
    'equipment': cards('equipment', [
        card(kicker='Bonefish & trevally', heading='Beach #8', specs='Rod | 9 ft #8\nReel | Saltwater disc drag · 200 m+ 50 lb braid\nLine | Tropical weight-forward floating\nTippet | 16–30 lb fluorocarbon'),
        card(kicker='Parrotfish & reef species', heading='Reef #9–10', specs='Rod | 9 ft #9–10\nReel | 200 m+ 50 lb braid\nTippet | 25–30 lb fluorocarbon, 70 lb butt\nFlies | Spawning Shrimp, Flexo Crab, Gotcha'),
        card(kicker='GT & offshore', heading='Offshore #12', specs='Rod | 9 ft #12\nReel | 200 m+ 60 lb braid\nLine | Fast sinking\nFlies | Mega Clouser 4/0–6/0'),
    ], anchor='equipment', kicker='Arrive with the right setup', heading='Fly tackle for selective fish.',
        intro='Carry the right selection of flies, tied correctly with the right materials. Bring backup #9–10 and #12 rods.',
        **callout('Want help with your fly selection? Our guides can check your setup and recommend expedition-ready gear.')),
    'inclusions': inclusions(['All services on Socotra', 'Camp accommodation and meals', 'Soft drinks', 'Local boats and guiding'],
                             ['Visa, arranged by our team', 'Flights from Cairo or Dubai to Socotra, arranged by our team', 'International flights to Cairo or Dubai',
                              'Single-tent supplement, where applicable', 'Tips']),
    'faq': faq('Plan your trip with our team.', [
        question('How do I get to Socotra?', '<p>Book your international flight to Cairo or Dubai. Our team arranges the flight from there to Socotra.</p>'),
        question('What about the visa and passport?', '<p>We arrange your visa with a copy of your passport by email. Your passport must be valid for at least six months and contain no Israeli visas.</p>'),
        question('What about health and insurance?', '<p>There are no tropical diseases such as yellow fever on Socotra, and no vaccinations are required. Two modern hospitals operate on the island. Travel, medical and evacuation insurance are required.</p>'),
        question('Is this trip right for my fly fishing experience?', '<p>Fish are selective and often fished on foot, so accurate casting matters. Tell us your experience and goals so we can help you prepare.</p>'),
        GUARANTEE, CONFIRM]),
    'enquiry': enquiry('Make Socotra\nyour next cast.', 'Tell us which fish you want on the fly. We’ll help shape the expedition.'),
    'news': news(['socotra-uncovered-new-frontiers-in-fly-fishing', 'protecting-socotra-through-responsible-tourism-supporting-communities-conserving-nature-and-building-a-sustainable-future'], kicker='Reports from the island'),
    'booking': booking('Socotra · Fly fishing', 'Two-week trips · Small group · Fly only'),
})

DON_QUESTO = [spec('Boat', 'MY Don Questo, ex-North Sea vessel'), spec('Length', '33 metres'), spec('Width', '8 metres'),
              spec('Speed', '9 knots cruise'), spec('Cabins', '7 double and 1 triple')]
DON_QUESTO_TEXT = '<p>Built to work in the European North Sea, Don Questo has excellent seaworthiness. It can hold station where typical liveaboards would run for shelter, keeping interruptions to the fishing programme to a minimum.</p><p>Comfortable for six guests, with Italian ownership and 25 years of experience in Sudan. Cabins have washbasins with hot and cold water; four showers and five toilets serve the guests.</p>'
SUDAN_INCLUDED = ['Double-cabin accommodation on MY Don Questo, full board', 'Cruise from and back to Port Sudan', 'All land transportation', 'Mineral water, tea, coffee and juice']
SUDAN_EXTRAS = ['Visa', 'Soft and alcoholic drinks', 'International flights', 'Tips and personal expenses']
SUDAN_SEASON_NOTE = 'Sudan trips are temporarily closed. Register your interest and we’ll contact you when departures reopen.'

R = 'nubian-reef'
nubian_reef = template({
    'hero': hero(R, 5, 'A laughing angler holding a giant trevally on the boat in Sudan', 'Red Sea popping.',
                 'GT, dogtooth tuna and coral trout.\nA liveaboard expedition along 650 km of almost uninhabited coast.', button_label='Register your interest'),
    'nav': nav([('The fishing', 'the-fishing'), ('Season', 'seasons'), ('Trip options', 'trip-options'), ('Liveaboard', 'boats-camp'),
                ('Gallery', 'trip-gallery'), ('Equipment', 'equipment'), ('What’s included', 'inclusions')]),
    'fishing': editorial(R, 3, 'An angler hugging a large dogtooth tuna on the boat', 'Actual catches from our Sudan expeditions. Fishing results vary.',
                         anchor='the-fishing', kicker='Port Sudan · Red Sea', heading='Pristine reefs.\nAlmost no one\nelse out there.',
                         text='<p>Sudan’s 650 km Red Sea coast is almost uninhabited and still one of the purest fisheries anywhere. Deep and shallow reefs, flats, lagoons, mangroves and coral create a huge range of fishing.</p><p>GT, coral trout, groupers, emperors, barracuda, red snapper, Napoleon wrasse, sharks, bluefin trevally and a remarkable population of dogtooth tuna live here. Only barbless hooks are allowed, for safety on board and respect for the fish.</p>',
                         items=[point('fish', 'GT, dogtooth tuna & coral trout'), point('compass', 'A different area every fishing day'),
                                point('check', 'Barbless hooks only'), button('Register my interest')]),
    'techniques': cards('techniques', [
        card(number='01', heading='Popping', kicker='GT & reef predators', text='<p>Reefs crowd the seaward coast. On poppers you can hook GTs, red snapper, coral trout, groupers, emperors, big barracuda, Napoleon wrasse, dogtooth tuna and sharks.</p>'),
        card(number='02', heading='Jigging', kicker='Dogtooth tuna', text='<p>Probably the most productive technique in Sudan. Drop-offs hold a stunning concentration of dogtooth tuna, typically 7–15 kg, and multiple hook-ups on the first drop are common.</p>'),
        card(number='03', heading='Shore & flats', kicker='Wading the islands', text='<p>Walk the flats with a medium-light rod for triggerfish, trevally and barracuda, or cast heavy tackle from the reef edge for big GT, Napoleon and sharks.</p>'),
    ], background='sage', kicker='What you’ll fish for', heading='Reefs, drop-offs and flats.',
        intro='Wildsea has fished Sudan extensively, with the knowledge to fish undisturbed areas safely.',
        strip_label='Also in these waters', strip_text='Napoleon wrasse · Red snapper · Groupers · Emperors · Barracuda · Sharks · Bluefin trevally'),
    'seasons': cards('seasons', [
        card(kicker='Popping & jigging season', heading='March — June', text='<p>The best season to fish Sudan with poppers and jigs.</p>'),
    ], anchor='seasons', kicker='Timing matters', heading='When we fish the reef.',
        intro='Departures rotate between zones week by week to reduce fishing pressure.', note=SUDAN_SEASON_NOTE),
    'options': cards('options', [
        card(kicker='The most popular trip', heading='Standard trip.', text='<p>Six full days of fishing, a different area every day. Zones change week by week, so you fish undisturbed water.</p>',
             specs='Fishing | 6 full days\nItinerary | A new area each day\nBase | Liveaboard from Port Sudan\nFishing boats | Two 8 m fibreglass boats', button_label='Register interest', button_target='booking'),
        card(kicker='Go further', heading='Extended & discovery.', text='<p>Nine to 13 days to reach very remote, almost unfished areas, further north or south depending on season and conditions, including the best popping and jigging grounds.</p>',
             specs='Fishing | 9–13 full days\nRoute | Far north or deep south\nFocus | Popping & jigging grounds\nPricing | Personal quotation', dark=True, button_label='Register interest', button_target='booking'),
    ], anchor='trip-options', background='stone', kicker='Two ways to fish Sudan', heading='Choose your expedition.',
        note='Departures are currently closed. Dates, pricing and package details will be shared when trips reopen.', note_subtle=True),
    'boats': editorial(R, 4, 'The MY Don Questo liveaboard with a fishing boat and dolphins', 'MY Don Questo, our mothership in Sudan.',
                       anchor='boats-camp', kicker='Your home on the water', heading='Built for the\nNorth Sea.\nAt home in Sudan.', text=DON_QUESTO_TEXT,
                       items=DON_QUESTO + [spec('Fishing boats', 'Two 8 m fibreglass boats')]),
    'gallery': gallery(R, 'GT, dogtooth tuna and reef fish from our Sudan expeditions.', [
        (5, 'Giant trevally', 'A giant trevally and a big smile.', True), (6, 'Giant trevally', 'Three anglers, three GTs.'),
        ('g07', 'Giant trevally', 'A GT on the popper.'), ('g41', 'Giant trevally', 'A GT in the shallows by the mangroves.'),
        (2, 'Dogtooth tuna', 'A dogtooth tuna at sunset.'), (3, 'Dogtooth tuna', 'Dogtooth tuna, the jigging prize.'),
        ('g11', 'Dogtooth tuna', 'Teeth of a dogtooth tuna.'), ('g08', 'Reef fish', 'A vivid coral grouper.'),
        ('g10', 'Reef fish', 'A Napoleon wrasse.'), ('g17', 'Reef fish', 'A red coral grouper.'),
        ('g25', 'Reef fish', 'A big grouper on the boat.'), ('g28', 'Reef fish', 'A red snapper.'),
        ('g19', 'Reef fish', 'A barracuda from the reef.'), ('g38', 'Reef fish', 'A shark caught and released.'),
        ('g44', 'Reef fish', 'Grouper, up close.'), (4, 'On board', 'MY Don Questo with dolphins.'),
        (7, 'On board', 'A jig working the drop-off.'),
    ]),
    'equipment': cards('equipment', [
        card(kicker='Heavy & light', heading='Popping', specs='Heavy rod | 170–200 g · 8–10 kg drag\nLight rod | 100–120 g · 6 kg drag\nLine & leader | 150 lb braid · 200 lb leader\nLures | Poppers 80–140 g · stickbaits 18–24 cm'),
        card(kicker='Dogtooth tuna', heading='Jigging', specs='Medium rod | Around 300 g jigs · 50–60 lb line\nHeavy rod | 400–500 g · PE 6–8\nJigs | 180–300 g\nReels | 10000 medium · 18000–20000 heavy'),
        card(kicker='Flats & reef edge', heading='Shore fishing', specs='Rod | ¾ oz casting rod\nReel | 5000 size\nLine | 20–30 lb braid · 40–50 lb leader\nLures | Minnows, small poppers, metal jigs'),
    ], anchor='equipment', kicker='Arrive with the right setup', heading='Built for this kind of fishing.',
        intro='Heavy popping and deep jigging demand tackle you can trust. Discuss your equipment with our guides before travelling.', **callout()),
    'inclusions': inclusions(SUDAN_INCLUDED, SUDAN_EXTRAS),
    'faq': faq('Plan your trip with our team.', [CLOSED, SUDAN_TRAVEL, SUDAN_VISA, SUDAN_SAFETY, GUARANTEE]),
    'enquiry': enquiry('Be first back\nto the Nubian Reef.', 'Sudan departures are paused. Leave your details and we’ll contact you when trips reopen.',
                       kicker='Temporarily closed', primary='Register your interest'),
    'booking': booking('Nubian Reef · Temporarily closed', '6–13 fishing days · Liveaboard · Popping & jigging', book='Register interest'),
})

N = 'nubian-flat'
nubian_flat = template({
    'hero': hero(N, 9, 'An angler kneeling in the water with a giant trevally caught on the fly', 'Red Sea flats.',
                 'Titan triggerfish, GT and bonefish on the fly.\nPristine Sudanese flats from a liveaboard.', button_label='Register your interest'),
    'nav': nav([('The fishing', 'the-fishing'), ('Season', 'seasons'), ('Trip options', 'trip-options'), ('Liveaboard', 'boats-camp'),
                ('Gallery', 'trip-gallery'), ('Tackle', 'equipment'), ('What’s included', 'inclusions')]),
    'fishing': editorial(N, 1, 'A fly angler holding a titan triggerfish on the flats', 'Actual catches from our Sudan expeditions. Fishing results vary.',
                         anchor='the-fishing', kicker='The newest fly destination', heading='Probably the best\ntriggerfish in\nthe world.',
                         text='<p>Sudan is the newest name in saltwater fly fishing. Our first explorations found pristine flats and probably the best triggerfish fishery in the world, along 650 km of almost uninhabited Red Sea coast.</p><p>GT, bohar snapper and bluefin trevally are common on the fly, with permit, milkfish, bumphead parrotfish, huge bonefish and dogtooth tuna for the most dedicated. Only barbless hooks are allowed.</p>',
                         items=[point('fish', 'Triggerfish, GT, bonefish & milkfish'), point('users-round', 'One world-class guide per two anglers'),
                                point('check', 'Barbless hooks only'), button('Register my interest')]),
    'techniques': cards('techniques', [
        card(number='01', heading='Titan triggerfish', kicker='The flats', text='<p>Titan triggerfish are easy to find walking the flats, alongside permit, GT, huge barracuda, black-tip sharks and bonefish.</p>'),
        card(number='02', heading='GT & reef edge', kicker='Bohar snapper & trevally', text='<p>Walk the reef’s edge for GT, bohar snapper, bluefin trevally, groupers, Napoleon and mangrove jack. Bring a 12 wt.</p>'),
        card(number='03', heading='Milkfish & parrotfish', kicker='Schools on the surface', text='<p>Milkfish up to 20 kg feed on the surface in groups of hundreds. Bumphead parrotfish add one more serious challenge.</p>'),
    ], background='sage', kicker='What you’ll fish for', heading='Flats, reef edges and blue water.',
        intro='Offshore, the boat can also tease big GT over the best popping spots on a 14 wt, and dredging for dogtooth is a real option.',
        strip_label='Also in these waters', strip_text='Permit · Bonefish · Barracuda · Black-tip shark · Dogtooth tuna · Grouper · Napoleon'),
    'seasons': cards('seasons', [
        card(kicker='Spring window', heading='March — June', text='<p>The main fly fishing window on the Sudanese flats.</p>'),
        card(kicker='Autumn window', heading='October', text='<p>A second window for fly fishing the flats.</p>'),
    ], anchor='seasons', kicker='Timing matters', heading='When we fish the flats.',
        intro='Zones rotate week by week to reduce fishing pressure.', note=SUDAN_SEASON_NOTE),
    'options': cards('options', [
        card(kicker='The most popular trip', heading='Standard trip.', text='<p>Six full days of fishing, a different area every day: the best the Nubian Flats have to offer.</p>',
             specs='Fishing | 6 full days\nItinerary | A new area each day\nBase | Liveaboard from Port Sudan', button_label='Register interest', button_target='booking'),
        card(kicker='More time for specific targets', heading='Extended trip.', text='<p>Nine to 13 days to fish more spots and focus on GT or bonefish, including the best areas for triggerfish.</p>',
             specs='Fishing | 9–13 full days\nFocus | Triggerfish, GT & bonefish\nPricing | Personal quotation', button_label='Register interest', button_target='booking'),
        card(kicker='Remote research vessel', heading='Deep South trip.', text='<p>Nine to 13 days aboard Don Questo to the most virgin water in Sudan, far offshore near the Eritrean border. The best place in the world for triggerfish.</p>',
             specs='Fishing | 9–13 full days\nRoute | Towards the Eritrean border\nFocus | Triggerfish & reef species', dark=True, button_label='Register interest', button_target='booking'),
    ], anchor='trip-options', background='stone', kicker='Three ways to fish Sudan', heading='Choose your expedition.',
        note='Departures are currently closed. Dates, pricing and package details will be shared when trips reopen.', note_subtle=True),
    'boats': editorial(N, 4, 'The MY Don Questo liveaboard at sea off Sudan', 'MY Don Questo, our mothership for the Deep South.',
                       anchor='boats-camp', kicker='Your home on the water', heading='Built for the\nNorth Sea.\nAt home in Sudan.', text=DON_QUESTO_TEXT,
                       items=DON_QUESTO),
    'gallery': gallery(N, 'Fish, flats and life on board from our Sudan fly expeditions.', [
        (1, 'Catches', 'A titan triggerfish on the fly.', True), (12, 'Catches', 'Another triggerfish from the flats.'),
        (13, 'Catches', 'Releasing a triggerfish.'), (7, 'Catches', 'A group celebrating a trigger.'),
        (9, 'Catches', 'A GT in the shallows.'), (10, 'Catches', 'A GT and its angler.'),
        (11, 'Catches', 'A big bonefish.'), (8, 'Catches', 'A grouper on the fly.'),
        (14, 'The flats', 'The Sudanese flats from above.'), (3, 'The flats', 'A reef, a lagoon and the liveaboard.'),
        (15, 'The flats', 'Guide and angler on the beach.'), (16, 'The flats', 'Fly reel ready.'),
        (4, 'On board', 'MY Don Questo at sea.'), (6, 'On board', 'Don Questo from above.'),
        (5, 'On board', 'The mothership with dolphins.'), (2, 'On board', 'A schooner at sunset.'),
    ]),
    'equipment': cards('equipment', [
        card(kicker='Bonefish & triggerfish', heading='9 weight', specs='Rod | 9 ft #9\nReel | Saltwater disc drag · 200 m+ 60 lb braid\nLine | Tropical weight-forward floating\nFlies | Spawning Shrimp, Velcro Crab, Avalon Shrimp'),
        card(kicker='Parrotfish, triggers & milkfish', heading='10 weight', specs='Rod | 9 ft #10\nReel | 200 m+ 60 lb braid\nLeaders | 9 ft 22 lb saltwater leaders\nTippet | 17 lb fluorocarbon'),
        card(kicker='GT, bluefin & reef species', heading='12 weight', specs='Rod | 9 ft #12\nReel | 200 m+ 80 lb braid\nBite tippet | 130–150 lb soft mono\nFlies | GT Brush Fly, Poodle, NYAP popper 6/0'),
    ], anchor='equipment', kicker='Arrive with the right setup', heading='Fly tackle for the flats.',
        intro='Bring backup #9–10 and #12 rods, plus spare floating lines. The right flies, tied correctly, make a big difference.',
        **callout('Want help with your fly selection? Our guides can check your setup and recommend expedition-ready gear.')),
    'inclusions': inclusions(SUDAN_INCLUDED, SUDAN_EXTRAS),
    'faq': faq('Plan your trip with our team.', [CLOSED, SUDAN_TRAVEL, SUDAN_VISA, SUDAN_SAFETY, GUARANTEE]),
    'enquiry': enquiry('Be first back\nto the Nubian Flats.', 'Sudan departures are paused. Leave your details and we’ll contact you when trips reopen.',
                       kicker='Temporarily closed', primary='Register your interest'),
    'booking': booking('Nubian Flat · Temporarily closed', '6–13 fishing days · Liveaboard · Fly fishing', book='Register interest'),
})

TEMPLATES = {'djibouti': djibouti, 'gabon': gabon, 'los-roques': los_roques, 'socotra-fly': socotra_fly,
             'nubian-reef': nubian_reef, 'nubian-flat': nubian_flat}

if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    for suffix, data in TEMPLATES.items():
        path = ROOT / f'templates/metaobject/destinations.{suffix}.json'
        path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n')
    (OUT / 'files.json').write_text(json.dumps(FILES, indent=1, ensure_ascii=False) + '\n')
    print(f'{len(TEMPLATES)} templates, {len(FILES)} photos')
