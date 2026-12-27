from pathlib import Path

from fastapi.testclient import TestClient

from app.main import app
from app.services.ai_assistant import _public_review_live_query_response


ROOT = Path(__file__).resolve().parents[1]
ARTICLE = ROOT / "app" / "web" / "home_portal" / "articles" / "dine-la-pasadena-2026.html"


def test_dine_la_launch_copy_is_current_and_reader_facing() -> None:
    html = ARTICLE.read_text(encoding="utf-8")

    assert 'dateModified": "2026-08-28"' in html
    assert "Dine LA's final day is organized by Southern California city." in html
    assert "495 restaurants across 54 Southern California cities" in html
    assert "Compare menus, reserve, add nearby plans" in html
    for forbidden in (
        "SEO city pages",
        "search intent",
        "Examples from the official listing",
        "editorial image generated",
        "generated for this guide",
        "Measure next",
        "publishing workflow",
        "SEO workflow",
    ):
        assert forbidden.lower() not in html.lower()


def test_dine_la_launch_is_archived_off_homepages_and_sitemap() -> None:
    client = TestClient(app)

    for route in ("/articles/dine-la-pasadena-2026", "/white/articles/dine-la-pasadena-2026"):
        response = client.get(route)
        assert response.status_code == 200
        assert "Dine LA's final day" in response.text

    for route in ("/", "/white/"):
        response = client.get(route)
        assert response.status_code == 200
        assert "Final day · August 28" not in response.text
        assert "Dine LA's final day is organized by Southern California city." not in response.text

    sitemap = client.get("/sitemap.xml")
    assert sitemap.status_code == 200
    assert "dine-la-pasadena-2026" not in sitemap.text
    assert "dine-la-city-" not in sitemap.text


def test_winter_dine_la_guide_is_live_and_linked() -> None:
    route = "/articles/dine-la-winter-2027"
    canonical = f"https://perknation.app{route}"
    client = TestClient(app)

    for path in (route, f"/white{route}"):
        response = client.get(path)
        assert response.status_code == 200
        assert f'rel="canonical" href="{canonical}"' in response.text
        assert "January 15–29, 2027" in response.text
        assert response.text.count("<strong>Best for:</strong>") == 9
        assert "manuela-la.com/whats-on/" in response.text
        assert "generated for this guide" not in response.text

    for path in ("/", "/white/"):
        response = client.get(path)
        assert 'id="dine-la-winter-2027"' in response.text
        assert "Compare Dine LA menus" in response.text
    assert f"<loc>{canonical}</loc>" in client.get("/sitemap.xml").text


def test_winter_dine_la_public_answer_uses_current_dates() -> None:
    answer = _public_review_live_query_response("What are the Dine LA picks?", "home_local_guide")
    assert answer
    assert "January 15-29, 2027" in answer
    assert "/articles/dine-la-winter-2027" in answer
