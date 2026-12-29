"""Tests covering audit hardening: health probes, headers, caching, strict schemas, and N+1 fix."""
from datetime import date, timedelta
from unittest.mock import patch

from app.domain.engagement import Review
from app.domain.models import Booking, Departure, Experience
from tests.conftest import headers

API = "/api/v1"


def test_lightweight_liveness_probes_do_not_query_database(client):
    with patch("sqlalchemy.orm.Session.execute", side_effect=AssertionError("DB must not be queried")):
        for path in ("/health", f"{API}/health", f"{API}/health/live"):
            response = client.get(path)
            assert response.status_code == 200
            assert response.json() == {"status": "ok", "service": "sapartravel-api"}
            assert response.headers["cache-control"] == "no-store"


def test_readiness_probes_check_database(client):
    for path in ("/health/ready", f"{API}/health/ready"):
        response = client.get(path)
        assert response.status_code == 200
        assert response.json() == {"status": "ok", "service": "sapartravel-api", "database": "ok"}
        assert response.headers["cache-control"] == "no-store"


def test_gemini_daily_budget_blocks_after_limit():
    from app.api import travel_assistant

    travel_assistant._reset_daily_budget_for_tests()
    assert travel_assistant._consume_daily_budget(0) is False
    assert travel_assistant._consume_daily_budget(2) is True
    assert travel_assistant._consume_daily_budget(2) is True
    assert travel_assistant._consume_daily_budget(2) is False
    travel_assistant._reset_daily_budget_for_tests()


def test_security_and_cache_control_headers(client, catalog):
    public = client.get(f"{API}/destinations")
    assert public.status_code == 200
    assert public.headers["x-content-type-options"] == "nosniff"
    assert public.headers["x-frame-options"] == "DENY"
    assert public.headers["referrer-policy"] == "no-referrer"
    assert public.headers["permissions-policy"] == "camera=(), microphone=(), geolocation=()"
    assert "strict-transport-security" not in public.headers
    assert public.headers["cache-control"] == "public, max-age=60, stale-while-revalidate=120"

    exp_list = client.get(f"{API}/experiences")
    assert exp_list.status_code == 200
    assert exp_list.headers["cache-control"] == "public, max-age=60, stale-while-revalidate=120"

    exp_detail = client.get(f"{API}/experiences/{catalog['tour'].slug}")
    assert exp_detail.status_code == 200
    assert "max-age" not in exp_detail.headers.get("cache-control", "")

    https_res = client.get(f"{API}/destinations", headers={"X-Forwarded-Proto": "https"})
    assert https_res.headers["strict-transport-security"] == "max-age=31536000; includeSubDomains"

    authed = client.get(f"{API}/destinations", headers=headers(catalog["traveler"]))
    assert authed.headers["cache-control"] == "no-store"


def test_split_calculator_rejects_extra_fields(client, catalog):
    response = client.post(
        f"{API}/travel-intelligence/split-calculator",
        json={"slug": catalog["tour"].slug, "travelers": 2, "unexpected": "boom"},
    )
    assert response.status_code == 422


def test_manage_reviews_batch_loads_experience_titles(client, catalog, db):
    second_tour = Experience(
        slug="desert-canyon",
        title="Пустынный каньон",
        title_en="Desert canyon",
        title_kk="Шөл каньоны",
        description="Маршрут по живописному каньону.",
        destination_id=catalog["destination"].id,
        vendor_id=catalog["vendor"].id,
        category="Nature",
        duration_days=2,
        price_from=150000,
        image_url="https://example.com/canyon.jpg",
    )
    db.add(second_tour)
    db.flush()
    second_dep = Departure(
        experience_id=second_tour.id,
        start_date=date.today() - timedelta(days=10),
        end_date=date.today() - timedelta(days=8),
        capacity=6,
        price=150000,
    )
    db.add(second_dep)
    db.flush()

    b1 = Booking(
        reference="SAP-REV-001",
        user_id=catalog["traveler"].id,
        departure_id=catalog["departure"].id,
        status="completed",
        travelers_count=1,
        subtotal_amount=275.50,
        discount_amount=0,
        total_amount=275.50,
        contact_name="Traveler",
        contact_email="traveler@example.com",
        experience_snapshot={"ru": {"title": "Горные тропы"}},
        start_date=date.today() - timedelta(days=5),
        end_date=date.today() - timedelta(days=3),
    )
    b2 = Booking(
        reference="SAP-REV-002",
        user_id=catalog["other"].id,
        departure_id=second_dep.id,
        status="completed",
        travelers_count=1,
        subtotal_amount=150000,
        discount_amount=0,
        total_amount=150000,
        contact_name="Other",
        contact_email="other-traveler@example.com",
        experience_snapshot={"ru": {"title": "Пустынный каньон"}},
        start_date=date.today() - timedelta(days=10),
        end_date=date.today() - timedelta(days=8),
    )
    db.add_all([b1, b2])
    db.flush()
    db.add_all([
        Review(
            booking_id=b1.id,
            user_id=catalog["traveler"].id,
            experience_id=catalog["tour"].id,
            rating=5,
            title="Отличные горы",
            text="Замечательный маршрут и отличный гид.",
            status="approved",
        ),
        Review(
            booking_id=b2.id,
            user_id=catalog["other"].id,
            experience_id=second_tour.id,
            rating=4,
            title="Красивый каньон",
            text="Очень красивые виды и организация.",
            status="pending",
        ),
    ])
    db.commit()

    response = client.get(f"{API}/manage/reviews?lang=en", headers=headers(catalog["admin"]))
    assert response.status_code == 200
    titles = {item["experience_title"] for item in response.json()["items"]}
    assert titles == {"Mountain trails", "Desert canyon"}


def test_manage_bookings_supports_pagination(client, catalog, db):
    for i in range(2):
        db.add(
            Booking(
                reference=f"SAP-PAG-00{i}",
                user_id=catalog["traveler"].id,
                departure_id=catalog["departure"].id,
                status="confirmed",
                travelers_count=1,
                subtotal_amount=275.50,
                discount_amount=0,
                total_amount=275.50,
                contact_name="Traveler",
                contact_email="traveler@example.com",
                experience_snapshot={"ru": {"title": "Горные тропы"}},
                start_date=date.today() + timedelta(days=10),
                end_date=date.today() + timedelta(days=12),
            )
        )
    db.commit()

    page = client.get(f"{API}/manage/bookings?limit=1&offset=0", headers=headers(catalog["admin"]))
    assert page.status_code == 200
    assert len(page.json()["items"]) == 1

    page2 = client.get(f"{API}/manage/bookings?limit=1&offset=1", headers=headers(catalog["admin"]))
    assert page2.status_code == 200
    assert len(page2.json()["items"]) == 1
    assert page2.json()["items"][0]["id"] != page.json()["items"][0]["id"]
