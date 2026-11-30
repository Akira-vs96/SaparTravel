"""Update seeded catalog prices to realistic 2026 Kazakhstan KZT market rates."""
from alembic import op
from sqlalchemy import text

revision = "0007_realistic_kzt_prices"
down_revision = "0006_outbound_email"
branch_labels = None
depends_on = None

CATALOG_PRICES = {
    "almaty-lakes-and-canyons": 249000,
    "kakheti-table-and-vineyards": 395000,
    "kyoto-quiet-gardens": 980000,
    "bali-terraces-and-ocean": 695000,
    "chiang-mai-markets-and-kitchen": 445000,
    "jaipur-colours-and-crafts": 485000,
    "tuscany-hills-and-tables": 795000,
    "provence-villages-and-light": 845000,
    "seville-courtyards-and-tapas": 620000,
    "iceland-waterfalls-and-black-sand": 1290000,
    "cappadocia-valley-walks": 525000,
    "marrakech-courtyards-and-foothills": 565000,
    "arusha-landscapes-and-wildlife": 1150000,
    "cape-town-coastal-roads": 780000,
    "luxor-stories-of-the-nile": 545000,
    "utah-red-rock-trails": 1190000,
    "banff-lakes-and-forest-paths": 1080000,
    "oaxaca-markets-and-artisans": 640000,
    "sacred-valley-villages-and-terraces": 890000,
    "rio-neighbourhoods-and-seafront": 795000,
    "patagonia-walks-and-wide-skies": 1050000,
    "queensland-rainforest-and-sea": 1160000,
    "south-island-lakes-and-valleys": 1240000,
    "monteverde-cloud-forest": 725000,
}


def upgrade() -> None:
    bind = op.get_bind()
    for slug, price in CATALOG_PRICES.items():
        bind.execute(
            text("UPDATE experiences SET price_from = :price WHERE slug = :slug AND currency = 'KZT'"),
            {"slug": slug, "price": price},
        )
        bind.execute(
            text(
                "UPDATE departures SET price = :price "
                "WHERE experience_id IN (SELECT id FROM experiences WHERE slug = :slug)"
            ),
            {"slug": slug, "price": price},
        )
    bind.execute(
        text(
            "UPDATE experience_services SET price = 35000 "
            "WHERE name = 'Индивидуальный трансфер' AND price < 35000"
        )
    )
    bind.execute(
        text(
            "UPDATE experience_services SET price = 12000 "
            "WHERE name = 'Обед в пути' AND price < 12000"
        )
    )


def downgrade() -> None:
    # Data price adjustments are forward-only; no schema changes to revert.
    pass
