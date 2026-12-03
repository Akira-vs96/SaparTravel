from datetime import date, timedelta

from app.domain.models import Departure, Destination, Experience


def test_travel_intelligence_list_and_filters(client, catalog, db):
    georgia = Destination(
        slug="georgia",
        name="Кахетия",
        name_en="Kakheti",
        name_kk="Кахетия",
        country="Грузия",
        country_en="Georgia",
        country_kk="Грузия",
        continent="Asia",
        description="Виноградники и горы Кахетии.",
        description_en="Vineyards and mountains of Kakheti.",
        description_kk="Кахетия жүзімдіктері мен таулары.",
        image_url="https://example.com/georgia.jpg",
    )
    japan = Destination(
        slug="japan",
        name="Киото",
        name_en="Kyoto",
        name_kk="Киото",
        country="Япония",
        country_en="Japan",
        country_kk="Жапония",
        continent="Asia",
        description="Тихие сады Киото.",
        description_en="Quiet gardens of Kyoto.",
        description_kk="Киото тыныш бақтары.",
        image_url="https://example.com/kyoto.jpg",
    )
    db.add_all([georgia, japan])
    db.flush()

    t1 = Experience(
        slug="kakheti-table-and-vineyards",
        title="Стол и виноградники Кахетии",
        title_en="Kakheti Table & Vineyards",
        title_kk="Кахетия дастарханы мен жүзімдіктері",
        description="Гастрономический маршрут.",
        description_en="Culinary route.",
        description_kk="Гастрономиялық бағыт.",
        vendor_id=catalog["vendor"].id,
        destination_id=georgia.id,
        category="Food",
        duration_days=4,
        price_from=395000,
        rating=4.9,
        review_count=0,
        image_url="https://example.com/k.jpg",
        tags=["Вино"],
        tags_en=["Food"],
        tags_kk=["Тағам"],
        included=["Гид"],
        included_en=["Guide"],
        included_kk=["Гид"],
        itinerary=[{"day": 1, "title": "День 1", "description": "Прибытие"}],
    )
    t2 = Experience(
        slug="kyoto-quiet-gardens",
        title="Тихие сады Киото",
        title_en="Kyoto Quiet Gardens",
        title_kk="Киото тыныш бақтары",
        description="Культурный маршрут.",
        description_en="Cultural route.",
        description_kk="Мәдени бағыт.",
        vendor_id=catalog["vendor"].id,
        destination_id=japan.id,
        category="Culture",
        duration_days=5,
        price_from=980000,
        rating=4.9,
        review_count=0,
        image_url="https://example.com/ky.jpg",
        tags=["Сады"],
        tags_en=["Culture"],
        tags_kk=["Мәдениет"],
        included=["Гид"],
        included_en=["Guide"],
        included_kk=["Гид"],
        itinerary=[{"day": 1, "title": "День 1", "description": "Храмы"}],
    )
    db.add_all([t1, t2])
    db.flush()
    for tour in (t1, t2):
        db.add(
            Departure(
                experience_id=tour.id,
                start_date=date.today() + timedelta(days=15),
                end_date=date.today() + timedelta(days=19),
                capacity=10,
                price=tour.price_from,
            )
        )
    db.commit()

    resp = client.get("/api/v1/travel-intelligence")
    assert resp.status_code == 200
    payload = resp.json()
    assert payload["total"] == 3
    assert payload["hub"]["name"] == "Almaty (ALA)"

    vf = client.get("/api/v1/travel-intelligence?visa_free=true&direct_flight=true")
    assert vf.status_code == 200
    slugs = {item["slug"] for item in vf.json()["items"]}
    assert "kakheti-table-and-vineyards" in slugs
    assert "kyoto-quiet-gardens" not in slugs


def test_travel_intelligence_detail_and_split_calculator(client, catalog):
    detail = client.get("/api/v1/travel-intelligence/mountain-trails")
    assert detail.status_code == 200
    body = detail.json()
    assert body["visa_free_for_kz"] is True
    assert len(body["packing_checklist"]) >= 5

    missing = client.get("/api/v1/travel-intelligence/unknown-tour-slug")
    assert missing.status_code == 404

    split = client.post(
        "/api/v1/travel-intelligence/split-calculator",
        json={
            "slug": "mountain-trails",
            "travelers": 4,
            "extras_per_person_kzt": 35000,
            "promo_code": "SAPAR10",
        },
    )
    assert split.status_code == 200
    calc = split.json()
    assert calc["promo_applied"] == "SAPAR10"
    assert calc["discount_percent"] == 10
    assert calc["travelers"] == 4
    assert len(calc["scenarios"]) == 4

    invalid = client.post(
        "/api/v1/travel-intelligence/split-calculator",
        json={"slug": "mountain-trails", "travelers": 0},
    )
    assert invalid.status_code == 422
