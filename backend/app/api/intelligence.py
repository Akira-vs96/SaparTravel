"""REST endpoints for SaparTravel Nomad Intelligence & Group Cost Splitter."""

from decimal import Decimal

from fastapi import APIRouter, HTTPException, Query
from pydantic import Field

from app.api.schemas import InputModel
from app.core.security import DbSession
from app.services.travel_intelligence import (
    ALMATY_COORDS,
    calculate_group_split,
    get_travel_intelligence,
    list_travel_intelligence,
)

router = APIRouter(prefix="/travel-intelligence", tags=["travel-intelligence"])


class SplitCalculatorRequest(InputModel):
    slug: str = Field(min_length=1, max_length=120)
    travelers: int = Field(ge=1, le=20, default=2)
    extras_per_person_kzt: Decimal = Field(ge=0, le=5_000_000, default=Decimal("0"))
    promo_code: str | None = Field(default=None, max_length=32)


@router.get("")
def get_all_intelligence(
    db: DbSession,
    visa_free: bool | None = Query(default=None),
    direct_flight: bool | None = Query(default=None),
    max_flight_hours: float | None = Query(default=None, ge=0, le=30),
    month: int | None = Query(default=None, ge=1, le=12),
    offline_only: bool | None = Query(default=None),
):
    items = list_travel_intelligence(
        db,
        visa_free=visa_free,
        direct_flight=direct_flight,
        max_flight_hours=max_flight_hours,
        month=month,
        offline_only=offline_only,
    )
    return {
        "hub": {"name": "Almaty (ALA)", "coordinates": ALMATY_COORDS},
        "total": len(items),
        "items": items,
    }


@router.get("/{slug}")
def get_tour_intelligence(slug: str, db: DbSession):
    card = get_travel_intelligence(db, slug)
    if not card:
        raise HTTPException(404, "Маршрут не найден.")
    return card


@router.post("/split-calculator")
def compute_group_split(payload: SplitCalculatorRequest, db: DbSession):
    card = get_travel_intelligence(db, payload.slug)
    if not card:
        raise HTTPException(404, "Маршрут не найден.")
    result = calculate_group_split(
        Decimal(card["price_from_kzt"]),
        payload.travelers,
        extras_per_person_kzt=payload.extras_per_person_kzt,
        promo_code=payload.promo_code,
    )
    return {"slug": payload.slug, **result}
