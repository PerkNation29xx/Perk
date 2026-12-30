import re
from pathlib import Path

from fastapi.testclient import TestClient

from app.core.config import settings
from app.main import app
from app.services.ai_assistant import _public_review_live_query_response


ROOT = Path(__file__).resolve().parents[1]
ARTICLE = ROOT / "app" / "web" / "home_portal" / "articles" / "southern-california-september-events-2026.html"
IMAGE = ROOT / "app" / "web" / "home_portal" / "assets" / "articles" / "southern-california-september-events-2026.png"


def test_fall_guide_is_current_substantial_and_source_backed() -> None:
    html = ARTICLE.read_text(encoding="utf-8")

    assert "Fifty-five Southern California holiday and winter plans" in html
    assert 'dateModified": "2026-12-30"' in html
    assert "Equestfest" not in html
    assert "vs. Toronto" not in html
    assert "best free all-ages Los Angeles countdown" not in html
    assert [int(value) for value in re.findall(r'<h2 id="[^"]+">(\d+)\.', html)] == list(range(1, 56))

    for expected in (
        'id="pershing-square-holiday-ice-rink"',
        'id="glendale-california-visionaries"',
        "museum.forestlawn.com/pages/california-visionaries",
        'id="pasadena-manet-norton-simon"',
        "nortonsimon.org/about/press/news-archive-2026/making-history-manets-execution",
        'id="long-beach-queen-mary-nye-masquerade"',
        "queenmary.com/new-years-eve-celebrations.htm",
        'id="los-angeles-art-show-2027"',
        "laconventioncenter.com/events/detail/la-art-show-2027",
        'href="/articles/santa-monica-august-2026-guide#santa-monica-farmers-markets"',
        "holidayicerinkdowntownla.com/ice-skating-downtown-la",
        'id="samuel-oschin-air-space-center"',
        "californiasciencecenter.org/visit/get-reservations-tickets",
        "302922833",
        'id="hopscotch-west-harbor"',
        "letshopscotch.com/losangeles",
        "westharborla.com/happenings/hopscotch-opening-night",
        'id="la-kings-holiday-ice-festival"',
        "lalive.com/events/detail/holiday-ice-26-27",
        'id="arcadia-la-county-arboretum"',
        "arboretum.org/visit/",
        'id="huntington-beach-surf-city-splash"',
        "thelocalhb.com/surf-city-splash",
        'id="san-juan-capistrano-lights"',
        "missionsjc.com/capistrano-lights",
        "missionsjc.com/events/month/2026-12",
        "/directory?q=restaurants&amp;city=Dana%20Point",
        'id="burbank-noon-years-eve"',
        "burbankca.gov/web/parks-recreation/special-events2",
        'id="burbank-holiday-decorating-route"',
        "burbankca.gov/ourburbank",
        'id="pasadena-decorating-places"',
        "tournamentofroses.com/event/decorating-places",
        'id="queen-mary-gingerbread-workshops"',
        "queenmary.com/seasonal-events",
        'id="glendale-gerald-clarke-beyond-words"',
        "brandlibrary.org/hyper-socal",
        'id="anaheim-ducks-new-year-home-games"',
        "nhl.com/ducks/schedule",
        "hondacenter.com/hondacenter/plan-your-visit/know-before-you-go",
        'id="pasadena-rose-parade-2027"',
        "tournamentofroses.com/about/parade-day-guide",
        'id="anaheim-jurassic-quest"',
        "jurassicquest.com/events/ZY0Q1P",
        'id="long-beach-disney-on-ice-jump-in"',
        "visitlongbeach.com/events/disney-on-ice-presents-jump-in",
        'id="long-beach-peppermint-lounge"',
        "queenmary.com/seasonal-events",
        'id="marina-lights"',
        "visitmdr.com/events-marina-del-rey/marina-lights",
        'id="bob-baker-nutcracker"',
        "bobbakermarionettetheater.com/around-town/nutcracker-sierra-madre-playhouse-2026",
        'id="kidspace-winter-frolic"',
        "kidspacemuseum.org/event/winter-frolic-5",
        'id="los-angeles-little-tokyo-oshogatsu"',
        "littletokyola.org/holidays",
        "tournamentofroses.com/where-to-watch/",
        "visitlongbeach.com/blog/ring-in-the-new-year-in-long-beach/",
        "vendor village runs January 2–3",
        'id="nhm-nighttales"',
        "nhm.org/calendar/nighttales-museum-experience",
        'id="santa-monica-held-in-trust"',
        "4v0naphs6kscmrssg0n2ejrsce/202611041100",
        'id="santa-monica-swiss-winter-village"',
        "santamonica.gov/events/4wx2fvcbp85r6xfewhcdhex9ca",
        "weekends 11 a.m.-10 p.m.",
        'id="los-angeles-christopher-cross-nye"',
        "laphil.com/events/instances/a7cmq0ay",
        'id="costa-mesa-salute-to-vienna"',
        "salutetovienna.com/concerts/costa-mesa",
        'id="anaheim-disneyland-holidays"',
        "disneyland.disney.go.com/events-tours/holidays-at-the-disneyland-resort",
        'id="santa-monica-frost-on-fifth"',
        "downtownsm.com/holiday-happenings",
        'id="beverly-hills-monuments-of-stillness"',
        "beverlyhills.org/1839/Carole-Feurerman-Monuments-of-Stillness",
        'id="beverly-hills-holiday-lights-craft-fair"',
        "beverlyhills.org/1682/Citywide-Holiday-Festivities",
        'id="pasadena-floatfest"',
        "tournamentofroses.com/event/floatfest-a-rose-parade-showcase",
        'id="descanso-enchanted-forest-of-light"',
        "descansogardens.org/enchanted",
        'id="west-hollywood-night-window-david-smith"',
        "hauserwirth.com/locations/40274-west-hollywood",
        'id="la-zoo-lights"',
        "lazoo.org/plan-your-visit/special-experiences/zoolights",
        "lazoo.org/plan-your-visit/special-experiences/zoo-lights-faqs",
        'id="broad-has-the-myth-been-shattered"',
        "thebroad.org/art/collection-exhibitions/has-myth-been-shattered",
        'id="winter-fest-oc-costa-mesa"',
        "ocfair.com/event/winter-fest-oc-2026",
        'id="aquarium-night-dive-new-years-eve"',
        "aquariumofpacific.org/events/info/newyearseve",
        "tickets.aquariumofpacific.org/webstore/shop/viewItems.aspx",
        'id="burbank-gilmore-girls-holidays"',
        "visitburbank.com/events/gilmore-girls-holidays",
        'id="burbank-holly-daze-day-camp"',
        "burbankca.gov/web/parks-recreation/holly-daze-day-camp",
        'id="west-hollywood-winter-ice-rink"',
        "wehoicerink.com",
        "weho.org/community/recreation-services/ice-rink",
        'id="pasadena-julie-tolentino-and-never-ends"',
        "fulcrumarts.org/program/julie-tolentino-and-never-ends",
        'id="santa-monica-creating-route-66"',
        "santamonicahistory.org/exhibitions/creating-route-66",
        "santamonicahistory.org/visit",
        'id="long-beach-el-dorado-winter-wonderland"',
        "visitlongbeach.com/events/winter-wonderland-at-el-dorado-frontier",
        'id="pasadena-gateway-himalayan-art"',
        "pacificasiamuseum.usc.edu/whats-on-view",
        "pacificasiamuseum.usc.edu/visit-us",
        'id="pasadena-bandfest"',
        "tournamentofroses.com/event/bandfest",
        'id="los-angeles-grand-park-nyela"',
        "pressroom.musiccenter.org/news-releases/gloria-molina-grand-park-cancels",
        "beaches.lacounty.gov/2026-marina-del-rey-nye-fireworks-glow-party-canceled",
        "New Year’s Eve weather and cancellations",
        "Best for:",
        "/directory?city=Burbank",
        "/directory?city=Pasadena",
        "/directory?city=Long%20Beach",
    ):
        assert expected in html

    for expired in (
        'id="huntington-beach-surf-city-artisan-fair"',
        'id="anaheim-ducks-colorado-avalanche"',
        'id="los-angeles-ballet-nutcracker"',
        'id="long-beach-kwanzaa-celebration"',
        'id="enchant-christmas-arcadia"',
        "December 27 and 28",
        "Santa Anita Park Opening Day",
        "Gamble House Holiday Open House",
        "December 26 sensory-friendly matinee",
        "Las Posadas",
        "Beach Belles",
        "Dare Mighty Things",
        "a-christmas-carol-pasadena",
        "Grand Ave Arts: All Access in Los Angeles",
        "LA Times Food Bowl in Santa Monica",
        "Spider Pavilion",
        "Latino Comics Expo",
        "Winter in Willmore",
        "Holiday Look-In-Home Tour",
        "Holiday Art Fair + Open Studios",
        "Nutcracker Holiday Village",
        "International Gem &amp; Jewelry Show",
        "Scott Silven's <em>Wonders</em>",
        "Pasadena's 710 Stub Walktober",
        "Downtown Long Beach Fright Fest",
        "Belmont Shore Sidewalk Chalk Art Contest",
        "Glendale Día de Los Muertos",
        "Burbank Haunted Adventure",
        "Pasadena Fall Festival",
        "Anaheim Fall Festival and Halloween Parade",
        "SoCal Corgi Beach Day",
        "Ghosts of the Miles",
        "Party on the Pier",
        "Marina Spooktacular",
        "Jewel City Concert Series",
        "DTLB Unfiltered photo walk",
        "Formula DRIFT Shoreline Showdown",
        "Burbank Little Pumpkins Tot Party",
        "Long Beach Open Studio Tour",
        "Bark in the Park",
        "Marina Spooktacular",
        "LA Plaza Día de los Muertos Family Day",
        "Party on the Pier",
        "Día de los Muertos at the Arboretum",
        "Beverly Hills Fall Funtastic",
        "Floating Pumpkin Patch",
        "MOLAA Día de los Muertos Festival",
        "Coast Film &amp; Music Festival",
        "Pasadena Trunk or Treat",
        "Fright Dive",
        "Halloween Skatefest",
        "Villa Parke",
        "Anaheim Día de los Muertos",
        "Halloween at Kidspace",
        "Burbank Halloween Carnival",
        "West Hollywood Halloween Carnaval",
        "Halloween STEMebration",
        "Strange Science",
        "Queen Mary's Dark Harbor",
        "Carved at Descanso Gardens",
        "Día de los Muertos at Woodlawn Cemetery",
        "Chrysanthemum Festival",
        "Boo at the L.A. Zoo",
        "Walt Disney Archives and Disneyland art at Muzeo",
        "Halloween Horror Nights",
        "Santa Monica Pier Día de los Muertos",
        "Forest Lawn Glendale Día de los Muertos",
        "Long Beach Día de los Muertos Festival",
        "Grand Park's Downtown Día de los Muertos",
        "Día de los Muertos on Olvera Street",
        "First Wednesdays at the Aquarium of the Pacific",
        "Fleurs de Villes at Greystone",
        "Norton Simon Museum Free First Friday",
        "Pasadena Adaptive Sports Festival",
        "Corita Day Festival",
        "Arcadia Community Cleanup Day",
        "Nature in Your Neighborhood in Glendale",
        "Anaheim Indie Author Day",
        "Self Help Graphics Día de los Muertos Celebration",
        "Huntington Beach Oktoberfest",
        "USC Pacific Asia Museum Free Second Sunday",
        "Renegade Craft at Santa Monica Airport",
        "Second Sundays: “This Land Is …”",
        "Veterans Day",
        "annual-nov-11-veterans-day-ceremony",
        "anaheim-veterans-day",
        "burbank-veterans-day",
        "pasadena-veterans-day",
        "Darker Waves",
        "Khmer Town Night Market",
        "Native Art and Acorn Festival",
        "Clothing Swap and Repair Café",
        "Art in Motion",
        "Next Chapter Writers' Summit",
        "Live On Sunset",
        "Jackalope Art Festival",
        "CicLAvia Pasadena",
        "Sensory Morning at The Broad",
        "Burbank Art Association Fall Show",
        "Santa Monica Pier Locals' Night",
        "Union Station Tree Lighting",
        "Rodeo Drive Holiday Lighting Celebration",
        "Regent Santa Monica Holiday Tree Lighting",
        "Westside Night Market",
        "Pasko Holiday Market",
        "Holiday in the Park",
        "Dreamstate SoCal in Long Beach",
        "Great Los Angeles Walk",
        "The Huntington Holiday Market",
        "Burbank Winter Wine Walk",
        "Pasadena Doo Dah Love-In",
        "CTN Animation Expo in Burbank",
        "Little Women</em> at Musical Theatre West",
        "Downtown Santa Monica Tree Lighting",
        "Aquarium of the Pacific Autumn Festival",
        "Holiday Craft Fair",
        "Rose Bowl Turkey Trot",
        "Turkey Trot Los Angeles",
        "Long Beach Turkey Trot",
        "Old Pasadena Holiday Passport",
        "Hollywood Christmas Parade",
        "Burbank Wild Creatures Walk",
        "LA Auto Show",
        "L.A. County Holiday Tree Lighting",
        "World AIDS Day Reading of Names",
        "Glendale Holiday Tree Lighting and toy drive",
        "Cal Heights Neighborhood Tree Lighting",
        "Arcadia Tree Lighting",
        "Pasadena Mayor's Holiday Tree Lighting",
        "mayors-annual-holiday-tree-lighting-ceremony",
        "Rancho Voices",
        "Master Chorale",
        "South Lake Holidayfest",
        "Mayor's Tree Lighting",
        "Candy Cane Drive",
        "Snow Festival",
        "Montrose-Glendale Christmas Parade",
        "Belmont Shore Christmas Parade",
        "Long Beach Christmas Tree Lighting",
        "Beverly Hills Menorah Lighting",
        "Stella Cole",
        "Win-tote Wonderland",
        "Shoreline Yacht Club Boat Parade",
        "Santa Monica Tree Giveaway and Toy Swap",
        "First District Holiday Celebration",
        "Aquarium Holidays",
        "Long Beach Ballet's <em>Nutcracker</em>",
        "Long Beach Playhouse's <em>A Christmas Carol</em>",
        "L.A. County Holiday Celebration",
    ):
        assert expired not in html

    for forbidden in (
        "Examples from the official listing",
        "editorial image generated",
        "generated for this guide",
        "Measure next",
        "publishing workflow",
        "SEO workflow",
    ):
        assert forbidden.lower() not in html.lower()


def test_fall_guide_routes_homepages_image_and_sitemap() -> None:
    client = TestClient(app)

    for route in (
        "/articles/southern-california-september-events-2026",
        "/white/articles/southern-california-september-events-2026",
    ):
        response = client.get(route)
        assert response.status_code == 200
        assert "Fifty-five Southern California holiday and winter plans" in response.text

    image = client.get("/assets/articles/southern-california-september-events-2026.png")
    assert image.status_code == 200
    assert image.headers["content-type"] == "image/png"
    assert len(image.content) > 500_000
    assert IMAGE.stat().st_size == len(image.content)

    for route in ("/", "/white/"):
        response = client.get(route)
        assert response.status_code == 200
        assert "Updated December 30 · Holiday guide" in response.text
        assert "Fifty-five Southern California holiday and winter plans, ranked." in response.text
        assert re.search(
            r'href="(?:/white)?/articles/southern-california-september-events-2026'
            r'#long-beach-disney-on-ice-jump-in"[^>]*>\s*<img[^>]+>\s*'
            r'<span><small>Long Beach family show',
            response.text,
        )
        assert "Santa Anita Park Opening Day" not in response.text
        assert "Gamble House holiday open house" not in response.text
        assert "December 26 sensory-friendly matinee" not in response.text
        assert "yasiin bey" not in response.text
        assert "Christmas Day picks" not in response.text
        assert "Las Posadas" not in response.text
        assert "Beach Belles" not in response.text
        assert "A Christmas Carol" not in response.text
        for current in (
            "Hopscotch",
            "Kidspace Winter Frolic",
            "Oshogatsu in Little Tokyo",
            "Surf City Splash",
            "Capistrano Lights",
            "Noon Year's Eve",
            "free 24-stop holiday decorating route",
            "Decorating Places",
            "Queen Mary gingerbread workshops",
            "Aquarium Night Dive",
            "Creating Route 66",
            "Holly Daze Day Camp",
            "Ducks home matinee",
            "Pasadena Rose Parade · Jan 1",
            "Julie Tolentino installation",
            "Gateway to Himalayan Art",
            "Jurassic Quest in Anaheim",
            "Disney On Ice",
            "Bandfest",
            "Grand Park NYELA and the Marina del Rey fireworks are canceled.",
            "Christopher Cross at Walt Disney Concert Hall",
            "Salute to Vienna",
            "Marina Lights",
            "Air and Space Center, Pershing Square rink, and NightTales",
            "Has the myth been shattered",
            "LA Kings Holiday Ice Festival",
            "Rose Parade float preview · Dec 30",
            "Bob Baker",
            "Floatfest",
            "Frost on Fifth",
            "Winter Fest OC",
            "Peppermint Lounge",
            "Winter Wonderland at El Dorado Frontier",
            "Gilmore Girls Holidays",
            "Held in Trust",
            "Enchanted Forest of Light",
            "Swiss Winter Village",
            "WeHo Winter Ice Rink",
            "Long Beach family show · Dec 31",
        ):
            assert current in response.text
        guide_html = ARTICLE.read_text(encoding="utf-8")
        for anchor in re.findall(
            r'class="homeEventFeature" href="[^"]*/southern-california-september-events-2026#([^"]+)"',
            response.text,
        ):
            assert f'id="{anchor}"' in guide_html
        for completed in (
            "Surf City Artisan Fair",
            "Colorado Avalanche",
            "Los Angeles Ballet",
            "Kwanzaa",
            "Enchant Christmas",
            "Dec 27 and 29-30",
            "Moonlight Hike",
            "Cruise of Lights",
            "#aquarium-solstice-sea-star-search",
            "Cookies with the Grinch",
            "Solstice Sea Star Search",
            "Morning Knockout",
            "Long Beach Camerata's <em>Messiah</em>",
        ):
            assert completed not in response.text
        for expired in (
            "Holiday Bingo",
            "Grinch screening",
            "Grand Ave Arts",
            "LA Times Food Bowl",
            "Scott Silven",
            "Walktober",
            "Fright Fest",
            "Formula DRIFT",
            "Little Pumpkins",
            "Trunk or Treat",
            "Fright Dive",
            "Skatefest",
            "Villa Parke",
            "Día de los Muertos night",
            "Halloween at Kidspace",
            "Halloween STEMebration",
            "West Hollywood Halloween Carnaval",
            "Dark Harbor",
            "Carved at Descanso Gardens",
            "Woodlawn Cemetery",
            "Chrysanthemum Festival",
            "Boo at the L.A. Zoo",
            "Halloween Horror Nights",
            "Forest Lawn Glendale",
            "First District celebration",
            "Aquarium Holidays",
            "L.A. County Holiday Celebration",
            "Long Beach Ballet's <em>Nutcracker</em>",
            "Grand Park's final Día de los Muertos",
            "Norton Simon opens its galleries",
            "Adaptive Sports Festival",
            "Corita Day",
            "Community Cleanup Day",
            "Nature in Your Neighborhood",
            "Indie Author Day",
            "Self Help Graphics",
            "Renegade Craft",
            "Second Sundays",
            "Huntington Beach Oktoberfest",
            "Veterans Day",
            "Darker Waves",
            "Khmer Town Night Market",
            "Native Art and Acorn Festival",
            "Clothing Swap and Repair Café",
            "Art in Motion",
            "Next Chapter Writers' Summit",
            "Live On Sunset",
            "CicLAvia",
            "Jackalope Art Festival",
            "Sensory Morning",
            "Pier Locals' Night",
            "Regent tree lighting",
            "Union Station's free tree lighting",
            "fall show's final day",
            "Westside Night Market",
            "Pasko Holiday Market",
            "Holiday in the Park",
            "Dreamstate",
            "Great Los Angeles Walk",
            "The Huntington Holiday Market",
            "Burbank Winter Wine Walk",
            "CTN Animation Expo",
            "Doo Dah Love-In",
            "free Downtown tree lighting",
            "Aquarium Autumn Festival",
            "Little Women",
            "Holiday Craft Fair",
            "Latino Comics Expo",
            "Winter in Willmore",
            "Holiday Art Fair",
            "Anaheim's Nutcracker Holiday Village",
            "International Gem &amp; Jewelry Show",
            "Holiday Look-In-Home Tour",
            "Turkey Trot",
            "Home Alone",
            "Post-Turkey Harvest Hike",
            "Anime Circuit",
            "Belmont Shore Small Business Saturday",
            "Old Pasadena Holiday Passport",
            "Hollywood Christmas Parade",
            "Wild Creatures Walk",
            "LA Auto Show",
            "L.A. County Tree Lighting",
            "Free Downtown LA kickoff · Nov 30",
            "World AIDS Day",
            "Free West Hollywood commemoration · Dec 1",
            "Glendale's City Hall tree lighting",
            "Free Cal Heights neighborhood celebration · Dec 3",
            "Cal Heights Neighborhood Tree Lighting",
            "Arcadia Tree Lighting",
            "Pasadena's City Hall tree lighting",
            "Rancho Voices",
            "Los Angeles Master Chorale",
            "South Lake Holidayfest",
            "Mayor's Tree Lighting",
            "Candy Cane Drive",
            "Snow Festival",
            "Montrose-Glendale",
            "Belmont Shore Christmas Parade",
            "Long Beach Christmas Tree Lighting",
            "Beverly Hills' free Menorah Lighting",
            "Stella Cole",
            "Win-tote Wonderland",
        ):
            assert expired not in response.text

    root_sitemap = client.get("/sitemap.xml")
    white_sitemap = client.get("/white/sitemap.xml", follow_redirects=False)
    assert root_sitemap.status_code == 200
    assert white_sitemap.status_code == 308
    assert "<loc>https://perknation.app/articles/southern-california-september-events-2026</loc>" in root_sitemap.text


def test_public_answers_use_only_current_fall_recommendations() -> None:
    general = _public_review_live_query_response(
        "What current events are covered in Southern California?",
        "home_local_guide",
    )
    assert general
    assert "Equestfest" not in general
    assert "free December 31 NYELA" not in general
    cancellation = _public_review_live_query_response("Is NYELA canceled?", "home_local_guide")
    assert cancellation and "were canceled" in cancellation
    assert "#los-angeles-grand-park-nyela" in cancellation
    for current in (
        "Fifty-five Southern California holiday and winter plans",
        "Hopscotch's new immersive-art space at West Harbor",
        "the L.A. County Arboretum in Arcadia",
        "January 2 Surf City Splash",
        "Capistrano Lights on December 30",
        "December 31 Noon Year's Eve party",
        "free 24-stop holiday decorating route",
        "Queen Mary gingerbread workshops",
        "Gerald Clarke: Beyond Words exhibition through April 3",
        "adults-only December 31 Night Dive",
        "Creating Route 66 at Santa Monica History Museum after it reopens January 2",
        "December 28-31 Holly Daze Day Camp",
        "Anaheim Ducks home games January 1 and 3",
        "January 1 Rose Parade",
        "free Julie Tolentino installation through January 23",
        "Gateway to Himalayan Art through January 10",
        "Jurassic Quest at the Anaheim Convention Center December 30-31 and January 2-3",
        "Disney On Ice: Jump In! in Long Beach December 31-January 3",
        "December 30 Decorating Places",
        "December 30 Bandfest",
        "Grand Park NYELA and the Marina del Rey Fireworks & Glow Party are canceled",
        "Christopher Cross at Walt Disney Concert Hall",
        "Salute to Vienna in Costa Mesa",
        "Kidspace Winter Frolic through January 10",
        "Holiday Ice Rink at Pershing Square",
        "NightTales",
        "Samuel Oschin Air and Space Center",
        "December 1-31 Marina Lights",
        "January 1-3 Floatfest",
        "LA Kings Holiday Ice Festival",
        "Route 66 centennial endpoint through December 31",
        "Musique at La Monique on December 30",
        "December 3-30 Peppermint Lounge",
        "Bob Baker's November 28-January 3 Nutcracker",
        "Oshogatsu in Little Tokyo on January 1",
        "Frost on Fifth",
        "L.A. Zoo Lights",
        "Has the myth been shattered",
        "free Night Window exhibition reopening January 2",
        "Held in Trust",
        "Swiss Winter Village",
        "Enchanted Forest of Light",
        "Winter Fest OC",
        "November 28-December 30 Winter Wonderland at El Dorado Frontier",
        "December 12-January 10 Gilmore Girls Holidays",
        "Monuments of Stillness",
        "Holidays at the Disneyland Resort",
        "nightly holiday lights",
        "December 11-January 3 Winter Ice Rink",
        "with 11 a.m.-10 p.m. weekend hours",
        "California Visionaries exhibition through February 7",
        "Manet exhibition at the Norton Simon Museum through March 1",
        "Queen Mary Masquerade on December 31",
        "January 6-10 LA Art Show",
    ):
        assert current in general
    for expired in (
        "Santa Anita Park Opening Day",
        "Gamble House Holiday Open House",
        "December 26 sensory-friendly matinee",
        "Las Posadas",
        "Beach Belles",
        "Dare Mighty Things",
        "A Noise Within",
        "free December 21 Holiday Bingo",
        "December 21 Grinch screening",
        "Grand Ave Arts",
        "LA Times Food Bowl",
        "Scott Silven",
        "Fright Fest",
        "Formula DRIFT",
        "Ghosts of the Miles",
        "Marina Spooktacular",
        "Party on the Pier",
        "Trunk or Treat",
        "Fright Dive",
        "Halloween Skatefest",
        "Villa Parke",
        "Día de los Muertos night",
        "Halloween at Kidspace",
        "Halloween Carnival",
        "Halloween STEMebration",
        "Strange Science",
        "Dark Harbor",
        "Carved at Descanso Gardens",
        "Woodlawn Cemetery",
        "Chrysanthemum Festival",
        "Boo at the L.A. Zoo",
        "Halloween Horror Nights",
        "Forest Lawn Glendale",
        "December 7 downtown tree lighting",
        "December 7 Menorah Lighting",
        "Grand Park's final November 2 Día de los Muertos",
        "Norton Simon Museum Free First Friday",
        "Adaptive Sports Festival",
        "Corita Day Festival",
        "Community Cleanup Day",
        "Nature in Your Neighborhood",
        "Indie Author Day",
        "Self Help Graphics",
        "Renegade Craft",
        "Second Sundays",
        "Huntington Beach Oktoberfest",
        "Veterans Day",
        "Darker Waves",
        "Khmer Town Night Market",
        "Native Art and Acorn Festival",
        "Clothing Swap and Repair Café",
        "Art in Motion",
        "Next Chapter Writers' Summit",
        "Live On Sunset",
        "CicLAvia",
        "Jackalope Art Festival",
        "Sensory Morning",
        "Union Station's free November 19 Tree Lighting",
        "free November 19 Pier Locals' Night",
        "Art Association Fall Show",
        "November 19 holiday lighting",
        "Regent Holiday Tree Lighting",
        "Westside Night Market",
        "Pasko Holiday Market",
        "Holiday in the Park",
        "Dreamstate",
        "Great Los Angeles Walk",
        "Holiday Market",
        "Winter Wine Walk",
        "CTN Animation Expo",
        "November 22 free tree lighting",
        "free November 22 Doo Dah Love-In",
        "Little Women",
        "Aquarium Autumn Festival",
        "November 22 craft fair",
        "Rose Bowl Turkey Trot",
        "Turkey Trot Los Angeles",
        "Long Beach Turkey Trot",
        "Home Alone in Concert",
        "Post-Turkey Harvest Hike",
        "Anime Circuit",
        "Belmont Shore Small Business Saturday",
        "Old Pasadena Holiday Passport",
        "Hollywood Christmas Parade",
        "Wild Creatures Walk",
        "LA Auto Show",
        "L.A. County Holiday Tree Lighting",
        "Cal Heights Neighborhood Tree Lighting",
        "December 3 Tree Lighting",
        "free December 4 mayoral tree lighting",
        "Rancho Voices",
        "Los Angeles Master Chorale",
        "South Lake Holidayfest",
        "December 5 mayoral tree lighting",
        "December 5 Candy Cane Drive",
        "Montrose-Glendale Christmas Parade",
        "December 5 Snow Festival",
        "Belmont Shore Christmas Parade",
        "Latino Comics Expo",
        "Winter in Willmore",
        "Holiday Art Fair + Open Studios",
        "Nutcracker Holiday Village",
        "International Gem and Jewelry Show",
        "Holiday Look-In-Home Tour",
        "Win-tote Wonderland",
        "First District Holiday Celebration",
        "Aquarium Holidays",
        "L.A. County Holiday Celebration",
        "Long Beach Ballet's Nutcracker",
        "Long Beach Playhouse's December 5-20 A Christmas Carol",
        "Ornament Photo Booth and Santa Postcards",
        "Cookies with the Grinch",
        "Solstice Sea Star Search",
        "Morning Knockout",
        "December 22 Handel's Messiah",
    ):
        assert expired not in general

    burbank = _public_review_live_query_response("What current events are covered in Burbank?", "home_local_guide")
    assert "Art Association Fall Show" not in burbank
    assert "CTN Animation Expo" not in burbank
    assert "Mayor's Tree Lighting" not in burbank
    assert "Wild Creatures Walk" not in burbank
    assert "Winter Arts Festival" not in burbank
    assert "#burbank-wild-creatures-walk" not in burbank
    assert "#burbank-art-association-fall-show" not in burbank
    assert "#ctn-animation-expo-burbank" not in burbank
    assert "#burbank-mayor-tree-lighting" not in burbank
    assert "#burbank-winter-arts-festival" not in burbank
    assert "Gilmore Girls Holidays" in burbank
    assert "#burbank-gilmore-girls-holidays" in burbank
    assert "Holly Daze Day Camp" in burbank
    assert "#burbank-holly-daze-day-camp" in burbank
    assert "Noon Year's Eve" in burbank
    assert "#burbank-noon-years-eve" in burbank
    assert "Moonlight Hike" not in burbank
    assert "#burbank-moonlight-hike" not in burbank
    assert "Winter Wine Walk" not in burbank
    assert "Holiday in the Park" not in burbank
    assert "#burbank-holiday-in-the-park" not in burbank
    assert "Halloween Carnival" not in burbank
    assert "Haunted Adventure" not in burbank
    assert "Little Pumpkins" not in burbank
    assert "Halloween Skatefest" not in burbank

    pasadena = _public_review_live_query_response("What current events are covered in Pasadena?", "home_local_guide")
    assert "Old Pasadena Holiday Passport" not in pasadena
    assert "#old-pasadena-holiday-passport" not in pasadena
    assert "January 1-3 Floatfest" in pasadena
    assert "#pasadena-floatfest" in pasadena
    assert "A Christmas Carol" not in pasadena
    assert "Dare Mighty Things" not in pasadena
    assert "#a-christmas-carol-pasadena" not in pasadena
    assert "Bob Baker" in pasadena
    assert "#bob-baker-nutcracker" in pasadena
    assert "Mayor's Holiday Tree Lighting" not in pasadena
    assert "#pasadena-mayor-tree-lighting" not in pasadena
    assert "South Lake Holidayfest" not in pasadena
    assert "#pasadena-south-lake-holidayfest" not in pasadena
    assert "Kidspace Winter Frolic" in pasadena
    assert "#kidspace-winter-frolic" in pasadena
    assert "Julie Tolentino" in pasadena
    assert "#pasadena-julie-tolentino-and-never-ends" in pasadena
    assert "Gateway to Himalayan Art" in pasadena
    assert "#pasadena-gateway-himalayan-art" in pasadena
    assert "La Pintoresca Teen Center Tree Lighting" not in pasadena
    assert "#pasadena-la-pintoresca-tree-lighting" not in pasadena
    assert "Holiday Look-In-Home Tour" not in pasadena
    assert "#pasadena-holiday-look-in-home-tour" not in pasadena
    assert "International Gem and Jewelry Show" not in pasadena
    assert "#pasadena-international-gem-jewelry-show" not in pasadena
    assert "Strange Science" not in pasadena
    assert "Second Sundays" not in pasadena
    assert "USC Pacific Asia Museum" in pasadena
    assert "Adaptive Sports Festival" not in pasadena
    assert "Bark in the Park" not in pasadena
    assert "Pasadena Fall Festival" not in pasadena
    assert "Trunk or Treat" not in pasadena
    assert "Villa Parke" not in pasadena
    assert "Jackalope Art Festival" not in pasadena
    assert "CicLAvia" not in pasadena

    glendale = _public_review_live_query_response("What current events are covered in Glendale?", "home_local_guide")
    assert "Clothing Swap and Repair Café" not in glendale
    assert "#glendale-clothing-swap-repair-cafe" not in glendale
    assert "Artifacts from an Unborn Empire" in glendale
    assert "Post-Turkey Harvest Hike" not in glendale
    assert "#glendale-post-turkey-harvest-hike" not in glendale
    assert "City Hall tree lighting" not in glendale
    assert "#glendale-holiday-tree-lighting" not in glendale
    assert "Montrose-Glendale Christmas Parade" not in glendale
    assert "#montrose-glendale-christmas-parade" not in glendale
    assert "Enchanted Forest of Light" in glendale
    assert "#descanso-enchanted-forest-of-light" in glendale
    assert "Forest Lawn Glendale" not in glendale
    assert "Jewel City" not in glendale

    long_beach = _public_review_live_query_response("What current events are covered in Long Beach?", "home_local_guide")
    assert "Rancho Voices holiday program" not in long_beach
    assert "#rancho-voices-holiday-program" not in long_beach
    assert "Latino Comics Expo" not in long_beach
    assert "#long-beach-latino-comics-expo" not in long_beach
    assert "Winter in Willmore" not in long_beach
    assert "#winter-in-willmore-long-beach" not in long_beach
    assert "Shoreline Yacht Club Boat Parade" not in long_beach
    assert "#long-beach-shoreline-yacht-club-boat-parade" not in long_beach
    assert "gingerbread workshops" in long_beach
    assert "#queen-mary-gingerbread-workshops" in long_beach
    assert "Camerata's Messiah" not in long_beach
    assert "#long-beach-handels-messiah" not in long_beach
    assert "Solstice Sea Star Search" not in long_beach
    assert "#aquarium-solstice-sea-star-search" not in long_beach
    assert "Night Dive" in long_beach
    assert "#aquarium-night-dive-new-years-eve" in long_beach
    assert "Grinch screening" not in long_beach
    assert "#queen-mary-grinch-screening" not in long_beach
    assert "Morning Knockout" not in long_beach
    assert "#long-beach-morning-knockout" not in long_beach
    assert "Cal Heights Neighborhood Tree Lighting" not in long_beach
    assert "#cal-heights-neighborhood-tree-lighting" not in long_beach
    assert "Khmer Town Night Market" not in long_beach
    assert "#khmer-town-night-market-long-beach" not in long_beach
    assert "Long Beach Turkey Trot" not in long_beach
    assert "#long-beach-turkey-trot" not in long_beach
    assert "Peppermint Lounge" in long_beach
    assert "#long-beach-peppermint-lounge" in long_beach
    assert "Small Business Saturday" not in long_beach
    assert "#belmont-shore-small-business-saturday" not in long_beach
    assert "Winter Wonderland at El Dorado Frontier" in long_beach
    assert "#long-beach-el-dorado-winter-wonderland" in long_beach
    assert "Belmont Shore Christmas Parade" not in long_beach
    assert "#belmont-shore-christmas-parade" not in long_beach
    assert "Christmas Tree Lighting" not in long_beach
    assert "#long-beach-christmas-tree-lighting" not in long_beach
    assert "Stella Cole" not in long_beach
    assert "#long-beach-stella-cole-christmas-dreaming" not in long_beach
    assert "Dreamstate" not in long_beach
    assert "#aquarium-autumn-festival" not in long_beach
    assert "Westside Night Market" not in long_beach
    assert "#long-beach-westside-night-market" not in long_beach

    huntington_beach = _public_review_live_query_response("What current events are covered in Huntington Beach?", "home_local_guide")
    assert "Darker Waves" not in huntington_beach
    assert "#darker-waves-huntington-beach" not in huntington_beach
    assert "Surf City Splash" in huntington_beach
    assert "#huntington-beach-surf-city-splash" in huntington_beach
    assert "Huntington Harbour Cruise of Lights" not in huntington_beach
    assert "#huntington-harbour-cruise-of-lights" not in huntington_beach

    arcadia = _public_review_live_query_response("What current events are covered in Arcadia?", "home_local_guide")
    assert "the L.A. County Arboretum, open 9 a.m.-5 p.m." in arcadia
    assert "#arcadia-la-county-arboretum" in arcadia
    assert "Enchant Christmas" not in arcadia
    assert "#enchant-christmas-arcadia" not in arcadia
    assert "December 3 Tree Lighting" not in arcadia
    assert "#arcadia-tree-lighting" not in arcadia
    assert "December 5 Snow Festival" not in arcadia
    assert "#arcadia-snow-festival" not in arcadia


def test_new_years_eve_cancellations_use_editorial_answer_in_public_chat(monkeypatch) -> None:
    monkeypatch.setattr(settings, "ai_enabled", True)
    client = TestClient(app)
    questions = (
        ("public", "Is NYELA canceled?"),
        ("home_local_guide", "Are the Grand Park New Year’s Eve plans still on?"),
        ("public", "Are the Marina del Rey fireworks still on?"),
    )
    for context, message in questions:
        response = client.post("/v1/ai/chat", json={"context": context, "message": message, "page_path": "/"})
        assert response.status_code == 200
        answer = response.json()["answer"]
        assert "were canceled because of the storm forecast" in answer
        assert "#los-angeles-grand-park-nyela" in answer


def test_current_city_counts_match_live_facet_context() -> None:
    html = ARTICLE.read_text(encoding="utf-8")
    for expected in (
        "968 Burbank listings",
        "563 Pasadena listings",
        "208 Long Beach listings",
        "100 Glendale listings",
        "61 Los Angeles listings",
        "city=Huntington%20Beach\">Huntington Beach</a> (43)",
        "35 Anaheim listings",
    ):
        assert expected in html
