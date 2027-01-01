from pathlib import Path

from fastapi.testclient import TestClient

from app.main import app
from app.services.ai_assistant import _public_review_live_query_response


ROOT = Path(__file__).resolve().parents[1]
ARTICLE = ROOT / "app" / "web" / "home_portal" / "articles" / "santa-monica-august-2026-guide.html"
IMAGE = ROOT / "app" / "web" / "home_portal" / "assets" / "articles" / "santa-monica-august-2026-guide.jpg"


def test_santa_monica_guide_is_current_and_reader_facing() -> None:
    html = ARTICLE.read_text(encoding="utf-8")

    assert "Santa Monica has ten current plans" in html
    assert 'dateModified": "2027-01-01"' in html
    assert "10 ranked plans" in html
    for expected in (
        "Held in Trust",
        "4v0naphs6kscmrssg0n2ejrsce/202611041100",
        "Swiss Winter Village",
        "weather.gov/lox",
        "the email address on your Fever booking",
        "santamonica.gov/events/4wx2fvcbp85r6xfewhcdhex9ca",
        "Closed January 1.",
        "Reopens January 2 and runs through June 2027",
        "Portraits: Faces and Waves",
        "Pico Farmers Market",
        'id="santa-monica-farmers-markets"',
        "Main Street on Sunday, January 3.",
        "santamonica.com/event/pico-farmers-market/2027-01-02",
        "/articles/dine-la-winter-2027#santa-monica",
        "santamonica.com/event/main-street-farmers-market/2027-01-03",
        "Frost on Fifth",
        "downtownsm.com/holiday-happenings",
        "Route 66 End of the Trail sign",
        "santamonica.com/event/route-66-centennial-celebration",
        "Creating Route 66: Road, Legend, Community",
        "santamonicahistory.org/exhibitions/creating-route-66",
        "Musique at La Monique",
        "January 6, 7–9:30 p.m.",
        "santamonica.com/event/musique-at-la-monique",
        'id="santa-monica-papille-gustative-brunch"',
        "papillegustativela.com/",
        'id="santa-monica-marion-davies-guest-house"',
        "santamonica.gov/places/cultural-venue/marion-davies-guest-house",
        "tour-of-the-marion-davies-guest-house/2027-01-10/",
        "Best for:",
        "/directory?city=Santa%20Monica",
        "/articles/southern-california-september-events-2026",
    ):
        assert expected in html

    for expired in (
        "santa-monica-playhouse-new-years-eve",
        "santa-monica-the-crow-new-years-eve",
        "main-street-farmers-market/2026-12-27",
        "Beach Belles",
        "LA Times Food Bowl",
        "Scott Silven",
        "Ghosts of the Miles",
        "Pico Walk Loop",
        "Cinema by the Sea",
        "Practical Magic",
        "Hocus Pocus",
        "October 24 Pico Farmers Market",
        "Party on the Pier",
        "Woodlawn Cemetery",
        "Santa Monica Pier Día de los Muertos",
        "Renegade Craft",
        "Veterans Day",
        "annual-nov-11-veterans-day-ceremony",
        "Art in Motion",
        "Regent Holiday Tree Lighting",
        "Santa Monica Pier Locals' Night",
        "Great Los Angeles Walk",
        "the-21st-annual-great-los-angeles-walk-celebrates-the-route-66-centennial-in-santa-monica",
        "Downtown Santa Monica Tree Lighting",
        "downtown-santa-monica-tree-lighting-ceremony",
        "Candy Cane Drive",
        "santa-claus-is-coming-to-town-december-5-2026",
        "Holiday Art Fair + Open Studios",
        "4h8qacvh79nxz2y3f548k0e44g/202612061300",
        "Win-tote Wonderland",
        "45cp7n3apyhra1dp7y67d5naww/202612141600",
        "Holiday Cheer on the Pier",
        "santamonicapier.org/cheeronthepier",
        "Lyric Chorus: Songs of the Season",
        "43xbhyz8p7ej77mj9pd7ddj2x0/202612171100",
        "Classic Car Meet and Holiday Toy Drive",
        "Tree Giveaway and Toy Swap",
        "Ornament Photo Booth and Santa Postcards",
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


def test_santa_monica_routes_homepages_image_and_sitemap() -> None:
    client = TestClient(app)

    for route in (
        "/articles/santa-monica-august-2026-guide",
        "/white/articles/santa-monica-august-2026-guide",
    ):
        response = client.get(route)
        assert response.status_code == 200
        assert "10 ranked plans" in response.text

    image = client.get("/assets/articles/santa-monica-august-2026-guide.jpg")
    assert image.status_code == 200
    assert image.headers["content-type"] == "image/jpeg"
    assert len(image.content) > 300_000
    assert IMAGE.stat().st_size == len(image.content)

    for route in ("/", "/white/"):
        response = client.get(route)
        assert response.status_code == 200
        assert "Updated January 1 · Santa Monica" in response.text
        assert "Ten current Santa Monica plans, ranked." in response.text
        assert "#santa-monica-papille-gustative-brunch" in response.text
        assert "#santa-monica-marion-davies-guest-house" in response.text
        assert "#santa-monica-the-crow-new-years-eve" not in response.text
        assert "Main Street Farmers Market on December 27" not in response.text
        assert "Renegade Craft" not in response.text
        assert "Swiss Winter Village" in response.text
        assert "Veterans Day" not in response.text
        assert "Art in Motion" not in response.text
        assert "Regent tree lighting" not in response.text
        assert "Pier Locals' Night" not in response.text
        assert "Great Los Angeles Walk" not in response.text
        assert "Frost on Fifth" in response.text
        assert "Candy Cane Drive" not in response.text
        assert "Creating Route 66" in response.text
        assert "Beach Belles" not in response.text
        assert "Musique at La Monique" in response.text
        assert "Holiday Cheer on the Pier" not in response.text
        assert "Lyric Chorus" not in response.text
        assert "Win-tote Wonderland" not in response.text
        assert "Mini Winter Festival and SMC Glass Sale" not in response.text
        assert "resident tree giveaway and toy swap" not in response.text
        assert "Classic Car Meet and Holiday Toy Drive" not in response.text
        assert "Holiday Art Fair + Open Studios" not in response.text
        assert "free Downtown tree lighting" not in response.text
        assert "LA Times Food Bowl" not in response.text
        assert "Ghosts of the Miles" not in response.text
        assert "Practical Magic" not in response.text

    root_sitemap = client.get("/sitemap.xml")
    assert "<loc>https://perknation.app/articles/santa-monica-august-2026-guide</loc>" in root_sitemap.text


def test_santa_monica_public_answer_is_current_and_scoped() -> None:
    answer = _public_review_live_query_response(
        "What current Santa Monica events are covered?",
        "home_local_guide",
    )

    assert answer
    assert "ranks ten winter plans" in answer
    assert "Renegade Craft" not in answer
    assert "Held in Trust" in answer
    assert "Swiss Winter Village" in answer
    assert "11 a.m.-10 p.m. on weekends" in answer
    assert "closed January 1" in answer
    assert "Veterans Day" not in answer
    assert "Art in Motion" not in answer
    assert "Regent Santa Monica Beach" not in answer
    assert "Pier Locals' Night" not in answer
    assert "Great Los Angeles Walk" not in answer
    assert "Frost on Fifth" in answer
    assert "Candy Cane Drive" not in answer
    assert "Route 66 End of the Trail sign" in answer
    assert "The museum reopens January 2" in answer
    assert "Beach Belles" not in answer
    assert "Holiday Cheer on the Pier" not in answer
    assert "Lyric Chorus" not in answer
    assert "Win-tote Wonderland" not in answer
    assert "Mini Winter Festival and SMC Glass Sale" not in answer
    assert "Musique at La Monique" in answer
    assert "Tree Giveaway and Toy Swap" not in answer
    assert "Classic Car Meet and Holiday Toy Drive" not in answer
    assert "Holiday Art Fair + Open Studios" not in answer
    assert "free November 22 Downtown tree lighting" not in answer
    assert "Portraits: Faces and Waves" in answer
    assert "Pico Farmers Market resumes January 2" in answer
    assert "Main Street Farmers Market runs January 3" in answer
    assert "Papille Gustative offers live music brunch January 2-3" in answer
    assert "Marion Davies Guest House has free walk-up tours January 10" in answer
    assert "LA Times Food Bowl" not in answer
    assert "Scott Silven" not in answer
    assert "Ghosts of the Miles" not in answer
    assert "Practical Magic" not in answer
    assert "Woodlawn Cemetery" not in answer
    assert "Día de los Muertos celebration" not in answer
    assert "/articles/santa-monica-august-2026-guide" in answer
