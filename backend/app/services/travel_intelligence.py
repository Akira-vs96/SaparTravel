"""Kazakhstan-native Nomad Intelligence & Expedition Planner service.

Provides deterministic route intelligence (visa rules for RK citizens,
flight duration & distance from Almaty Hub, altitude, difficulty, offline-signal
advisories, seasonal climate tips, tailored packing checklists, and group cost
splitting) for every published tour without requiring destructive DB migrations.
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP
import math
from typing import Any

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.domain.models import Destination, Experience


ALMATY_COORDS = {"lat": 43.2220, "lon": 76.8512}
PROMO_CODES = {"SAPAR10": Decimal("0.10")}

VISA_LABELS = {
    "domestic": {
        "ru": "Внутренний маршрут РК",
        "kk": "ҚР ішкі бағыты",
        "en": "Domestic KZ route",
    },
    "visa_free": {
        "ru": "Без визы для граждан РК",
        "kk": "ҚР азаматтарына визасыз",
        "en": "Visa-free for KZ citizens",
    },
    "visa_on_arrival": {
        "ru": "Виза по прилёту",
        "kk": "Келген кезде виза",
        "en": "Visa on arrival",
    },
    "e_visa": {
        "ru": "Электронная виза (e-Visa)",
        "kk": "Электрондық виза (e-Visa)",
        "en": "Electronic visa (e-Visa)",
    },
    "embassy_visa": {
        "ru": "Требуется виза заранее",
        "kk": "Алдын ала виза қажет",
        "en": "Pre-arranged visa required",
    },
}

DIFFICULTY_LABELS = {
    1: {"ru": "Лёгкий · прогулочный", "kk": "Жеңіл · серуен", "en": "Easy · relaxed"},
    2: {"ru": "Комфортный · городской и трекинг", "kk": "Қолайлы · қала және трекинг", "en": "Moderate · light walks"},
    3: {"ru": "Активный · горные тропы", "kk": "Белсенді · тау соқпақтары", "en": "Active · trail days"},
    4: {"ru": "Интенсивный · высоты и переходы", "kk": "Қарқынды · биік асулар", "en": "Challenging · high altitude"},
    5: {"ru": "Экспедиционный уровень", "kk": "Экспедициялық деңгей", "en": "Expedition grade"},
}

PACKING_TEMPLATES: dict[str, list[dict[str, Any]]] = {
    "mountain": [
        {"id": "offline-pdf", "category": "docs", "essential": True,
         "ru": "Офлайн PDF-билет SaparTravel с QR-кодом (в горах нет связи)",
         "kk": "SaparTravel офлайн PDF-билеті мен QR-код (тауда байланыс жоқ)",
         "en": "Offline SaparTravel PDF ticket & QR pass (zero-signal mountain zones)"},
        {"id": "trek-boots", "category": "gear", "essential": True,
         "ru": "Треккинговая обувь с нескользящей подошвой",
         "kk": "Таймайтын табанды треккинг аяқ киімі",
         "en": "Waterproof trekking boots with grip sole"},
        {"id": "wind-layer", "category": "clothing", "essential": True,
         "ru": "Мембранная куртка-ветровка и тёплый флис",
         "kk": "Желден қорғайтын күртеше және жылы флис",
         "en": "Windproof shell jacket & warm fleece layer"},
        {"id": "powerbank", "category": "tech", "essential": True,
         "ru": "Пауэрбанк от 10 000 мА·ч и кабель",
         "kk": "10 000 мА·сағ кем емес пауэрбанк пен кабель",
         "en": "10,000+ mAh power bank & charging cable"},
        {"id": "spf-glasses", "category": "health", "essential": True,
         "ru": "Солнцезащитный крем SPF 50+ и горные очки",
         "kk": "SPF 50+ күннен қорғайтын крем мен көзілдірік",
         "en": "SPF 50+ sunscreen & UV sunglasses"},
        {"id": "thermos", "category": "gear", "essential": False,
         "ru": "Многоразовый термос 0,7 л для горячего чая в пути",
         "kk": "Жолда ыстық шайға арналған 0,7 л термос",
         "en": "0.7L insulated bottle / thermos for mountain stops"},
    ],
    "beach": [
        {"id": "offline-pdf", "category": "docs", "essential": True,
         "ru": "Загруженный PDF-ваучер SaparTravel и страховка",
         "kk": "Жүктелген SaparTravel PDF-ваучері және сақтандыру",
         "en": "Downloaded SaparTravel PDF voucher & travel insurance"},
        {"id": "reef-spf", "category": "health", "essential": True,
         "ru": "Водостойкий крем SPF 50+ и головной убор",
         "kk": "Суға төзімді SPF 50+ крем және бас киім",
         "en": "Reef-safe SPF 50+ sunscreen & sun hat"},
        {"id": "dry-bag", "category": "gear", "essential": True,
         "ru": "Гермомешок для телефона и документов на катере",
         "kk": "Қайықта телефон мен құжатқа арналған су өткізбейтін қап",
         "en": "Waterproof dry bag for phone & passport on boats"},
        {"id": "aqua-shoes", "category": "clothing", "essential": False,
         "ru": "Аквашузы для коралловых и галечных пляжей",
         "kk": "Маржан мен тасты жағажайға арналған аквашуз",
         "en": "Water shoes for reefs and rocky coves"},
        {"id": "adapter", "category": "tech", "essential": True,
         "ru": "Универсальный сетевой адаптер и пауэрбанк",
         "kk": "Әмбебап розетка адаптері және пауэрбанк",
         "en": "Universal travel adapter & compact power bank"},
    ],
    "culture": [
        {"id": "offline-pdf", "category": "docs", "essential": True,
         "ru": "PDF-билет SaparTravel, загранпаспорт и копия брони",
         "kk": "SaparTravel PDF-билеті, төлқұжат және брондау көшірмесі",
         "en": "SaparTravel PDF ticket, passport & booking backup"},
        {"id": "walk-shoes", "category": "clothing", "essential": True,
         "ru": "Удобная обувь для 12–15 тыс. шагов по брусчатке",
         "kk": "Күніне 12–15 мың қадамға ыңғайлы аяқ киім",
         "en": "Cushioned walking shoes for historic streets"},
        {"id": "modest-scarf", "category": "clothing", "essential": False,
         "ru": "Лёгкий шарф/накидка для посещения храмов и мечетей",
         "kk": "Ғибадатханалар мен мешіттерге арналған жеңіл орамал",
         "en": "Light shawl for temples, mosques, and heritage sites"},
        {"id": "esim-power", "category": "tech", "essential": True,
         "ru": "Пауэрбанк и универсальный адаптер розеток",
         "kk": "Пауэрбанк және әмбебап қуат адаптері",
         "en": "Power bank & universal outlet adapter"},
        {"id": "daypack", "category": "gear", "essential": True,
         "ru": "Компактный городской рюкзак на 15–20 л",
         "kk": "15–20 литрлік шағын қалалық рюкзак",
         "en": "Compact 15–20L daypack for museum & walking days"},
    ],
    "food": [
        {"id": "offline-pdf", "category": "docs", "essential": True,
         "ru": "PDF-билет SaparTravel с контактом локального гида",
         "kk": "Жергілікті гид байланысы бар SaparTravel PDF-билеті",
         "en": "SaparTravel PDF ticket with local host contact"},
        {"id": "walk-shoes", "category": "clothing", "essential": True,
         "ru": "Удобная обувь для рынков, виноделен и дегустаций",
         "kk": "Базарлар мен дәм тату орындарына ыңғайлы аяқ киім",
         "en": "Comfortable shoes for market & vineyard walks"},
        {"id": "allergy-card", "category": "health", "essential": True,
         "ru": "Заметка об аллергиях и личная аптечка для путешествий",
         "kk": "Тағамдық аллергия туралы жазба және жол дәріқобдишасы",
         "en": "Dietary preference note & compact travel first-aid kit"},
        {"id": "tote-bag", "category": "gear", "essential": False,
         "ru": "Складная сумка для фермерских деликатесов и специй",
         "kk": "Жергілікті дәмдеуіштер мен өнімдерге арналған жиналмалы сөмке",
         "en": "Foldable tote bag for artisan market finds"},
        {"id": "powerbank", "category": "tech", "essential": True,
         "ru": "Пауэрбанк для навигации и фото на весь день",
         "kk": "Күні бойы навигация мен фотоға арналған пауэрбанк",
         "en": "Power bank for full-day market navigation & photos"},
    ],
}


TOUR_INTELLIGENCE: dict[str, dict[str, Any]] = {
    "almaty-lakes-and-canyons": {
        "visa_status": "domestic",
        "visa_max_days": None,
        "flight_hours_from_almaty": 0.0,
        "direct_flight_from_kz": True,
        "distance_km_from_almaty": 210,
        "best_months": [4, 5, 6, 7, 8, 9, 10],
        "max_altitude_m": 2850,
        "difficulty_level": 3,
        "offline_signal_note": True,
        "nomad_uniqueness_score": 98,
        "template": "mountain",
        "coordinates": {"lat": 43.076, "lon": 78.902},
        "climate": {
            "ru": "В Чарыне сухо и солнечно (+18..+28 °C), у озёр Кольсай и Каинды вечером прохладно (+6..+12 °C).",
            "kk": "Шарында күн ашық әрі құрғақ (+18..+28 °C), Көлсай мен Қайыңдыда кешке салқын (+6..+12 °C).",
            "en": "Warm and dry in Charyn (+18..+28 °C); crisp alpine evenings around Kolsai & Kaindy (+6..+12 °C).",
        },
    },
    "kakheti-table-and-vineyards": {
        "visa_status": "visa_free",
        "visa_max_days": 365,
        "flight_hours_from_almaty": 4.5,
        "direct_flight_from_kz": True,
        "distance_km_from_almaty": 2580,
        "best_months": [4, 5, 6, 9, 10, 11],
        "max_altitude_m": 950,
        "difficulty_level": 1,
        "offline_signal_note": False,
        "nomad_uniqueness_score": 94,
        "template": "food",
        "coordinates": {"lat": 41.648, "lon": 45.691},
        "climate": {
            "ru": "Мягкий климат Алазанской долины (+16..+26 °C), сезон сбора урожая — сентябрь–октябрь.",
            "kk": "Алазани алқабының жұмсақ климаты (+16..+26 °C), жүзім жинау маусымы — қыркүйек–қазан.",
            "en": "Mild Alazani Valley weather (+16..+26 °C); harvest season peaks in September–October.",
        },
    },
    "kyoto-quiet-gardens": {
        "visa_status": "embassy_visa",
        "visa_max_days": 15,
        "flight_hours_from_almaty": 8.5,
        "direct_flight_from_kz": False,
        "distance_km_from_almaty": 5180,
        "best_months": [3, 4, 5, 10, 11],
        "max_altitude_m": 420,
        "difficulty_level": 2,
        "offline_signal_note": False,
        "nomad_uniqueness_score": 95,
        "template": "culture",
        "coordinates": {"lat": 35.011, "lon": 135.768},
        "climate": {
            "ru": "Сакура в марте–апреле и багряные клёны момидзи в октябре–ноябре (+14..+22 °C).",
            "kk": "Наурыз–сәуірде сакура, қазан–қарашада қызыл үйеңкі маусымы (+14..+22 °C).",
            "en": "Cherry blossoms in spring and crimson maple foliage in autumn (+14..+22 °C).",
        },
    },
    "bali-terraces-and-ocean": {
        "visa_status": "visa_on_arrival",
        "visa_max_days": 30,
        "flight_hours_from_almaty": 9.8,
        "direct_flight_from_kz": False,
        "distance_km_from_almaty": 6540,
        "best_months": [4, 5, 6, 7, 8, 9, 10],
        "max_altitude_m": 850,
        "difficulty_level": 2,
        "offline_signal_note": True,
        "nomad_uniqueness_score": 91,
        "template": "beach",
        "coordinates": {"lat": -8.409, "lon": 115.188},
        "climate": {
            "ru": "Сухой тропический сезон с апреля по октябрь (+27..+31 °C, океан +28 °C).",
            "kk": "Сәуірден қазанға дейін құрғақ тропикалық маусым (+27..+31 °C, мұхит +28 °C).",
            "en": "Dry tropical season from April to October (+27..+31 °C, ocean +28 °C).",
        },
    },
    "chiang-mai-markets-and-kitchen": {
        "visa_status": "visa_free",
        "visa_max_days": 60,
        "flight_hours_from_almaty": 6.8,
        "direct_flight_from_kz": True,
        "distance_km_from_almaty": 3690,
        "best_months": [1, 2, 11, 12],
        "max_altitude_m": 1100,
        "difficulty_level": 1,
        "offline_signal_note": False,
        "nomad_uniqueness_score": 93,
        "template": "food",
        "coordinates": {"lat": 18.788, "lon": 98.985},
        "climate": {
            "ru": "Прохладный сухой сезон на севере Таиланда (+20..+29 °C), комфортно для вечерних рынков.",
            "kk": "Тайландтың солтүстігінде жайлы құрғақ маусым (+20..+29 °C).",
            "en": "Cool dry season in northern Thailand (+20..+29 °C), ideal for night markets.",
        },
    },
    "jaipur-colours-and-crafts": {
        "visa_status": "e_visa",
        "visa_max_days": 30,
        "flight_hours_from_almaty": 3.5,
        "direct_flight_from_kz": True,
        "distance_km_from_almaty": 1820,
        "best_months": [1, 2, 3, 10, 11, 12],
        "max_altitude_m": 450,
        "difficulty_level": 2,
        "offline_signal_note": False,
        "nomad_uniqueness_score": 89,
        "template": "culture",
        "coordinates": {"lat": 26.912, "lon": 75.787},
        "climate": {
            "ru": "Сухая солнечная зима и весна (+18..+28 °C) без муссонной жары.",
            "kk": "Муссонсыз құрғақ әрі шуақты қыс пен көктем (+18..+28 °C).",
            "en": "Dry sunny winter & early spring (+18..+28 °C) without monsoon humidity.",
        },
    },
    "tuscany-hills-and-tables": {
        "visa_status": "embassy_visa",
        "visa_max_days": 90,
        "flight_hours_from_almaty": 7.5,
        "direct_flight_from_kz": True,
        "distance_km_from_almaty": 5120,
        "best_months": [4, 5, 6, 9, 10],
        "max_altitude_m": 620,
        "difficulty_level": 1,
        "offline_signal_note": False,
        "nomad_uniqueness_score": 92,
        "template": "food",
        "coordinates": {"lat": 43.318, "lon": 11.330},
        "climate": {
            "ru": "Тёплые холмы Тосканы (+18..+27 °C), золотые закаты и винные террасы.",
            "kk": "Тоскананың жылы қыраттары (+18..+27 °C) және алтын күн батуы.",
            "en": "Warm Tuscan hills (+18..+27 °C) with golden evenings and vineyard terraces.",
        },
    },
    "provence-villages-and-light": {
        "visa_status": "embassy_visa",
        "visa_max_days": 90,
        "flight_hours_from_almaty": 8.0,
        "direct_flight_from_kz": False,
        "distance_km_from_almaty": 5380,
        "best_months": [5, 6, 7, 9],
        "max_altitude_m": 580,
        "difficulty_level": 1,
        "offline_signal_note": False,
        "nomad_uniqueness_score": 90,
        "template": "culture",
        "coordinates": {"lat": 43.949, "lon": 4.805},
        "climate": {
            "ru": "Цветение лаванды в июне–июле (+22..+29 °C), мягкий средиземноморский ветер.",
            "kk": "Маусым–шілдеде лаванда гүлдейді (+22..+29 °C), Жерорта теңізінің жұмсақ желі.",
            "en": "Lavender blooms in June–July (+22..+29 °C) with gentle Mediterranean breezes.",
        },
    },
    "seville-courtyards-and-tapas": {
        "visa_status": "embassy_visa",
        "visa_max_days": 90,
        "flight_hours_from_almaty": 9.2,
        "direct_flight_from_kz": False,
        "distance_km_from_almaty": 6420,
        "best_months": [3, 4, 5, 10, 11],
        "max_altitude_m": 120,
        "difficulty_level": 1,
        "offline_signal_note": False,
        "nomad_uniqueness_score": 88,
        "template": "culture",
        "coordinates": {"lat": 37.389, "lon": -5.984},
        "climate": {
            "ru": "Лучшее время — весна и осень (+20..+26 °C), цветущие апельсиновые дворики.",
            "kk": "Ең қолайлы маусым — көктем мен күз (+20..+26 °C).",
            "en": "Peak comfort in spring and autumn (+20..+26 °C) amid orange-blossom courtyards.",
        },
    },
    "iceland-waterfalls-and-black-sand": {
        "visa_status": "embassy_visa",
        "visa_max_days": 90,
        "flight_hours_from_almaty": 10.5,
        "direct_flight_from_kz": False,
        "distance_km_from_almaty": 6120,
        "best_months": [6, 7, 8, 9],
        "max_altitude_m": 650,
        "difficulty_level": 3,
        "offline_signal_note": True,
        "nomad_uniqueness_score": 97,
        "template": "mountain",
        "coordinates": {"lat": 63.418, "lon": -19.006},
        "climate": {
            "ru": "Прохладная атлантическая погода (+7..+14 °C), порывы ветра у водопадов и базальтовых пляжей.",
            "kk": "Салқын Атлант ауа райы (+7..+14 °C), сарқырамалар жанында екпінді жел.",
            "en": "Crisp North Atlantic weather (+7..+14 °C) with brisk coastal winds near waterfalls.",
        },
    },
    "cappadocia-valley-walks": {
        "visa_status": "visa_free",
        "visa_max_days": 90,
        "flight_hours_from_almaty": 5.8,
        "direct_flight_from_kz": True,
        "distance_km_from_almaty": 3560,
        "best_months": [4, 5, 6, 9, 10],
        "max_altitude_m": 1250,
        "difficulty_level": 2,
        "offline_signal_note": True,
        "nomad_uniqueness_score": 96,
        "template": "mountain",
        "coordinates": {"lat": 38.643, "lon": 34.828},
        "climate": {
            "ru": "Рассветы на рассветной долине (+8..+12 °C утром, +22 °C днём) — идеально для воздушных шаров.",
            "kk": "Таңғы алқапта (+8..+12 °C, күндіз +22 °C) — әуе шарларына өте қолайлы.",
            "en": "Cool sunrise mornings (+8..+12 °C) ideal for hot-air balloons, warm sunny afternoons.",
        },
    },
    "marrakech-courtyards-and-foothills": {
        "visa_status": "visa_free",
        "visa_max_days": 30,
        "flight_hours_from_almaty": 10.2,
        "direct_flight_from_kz": False,
        "distance_km_from_almaty": 7150,
        "best_months": [3, 4, 5, 10, 11],
        "max_altitude_m": 1800,
        "difficulty_level": 2,
        "offline_signal_note": True,
        "nomad_uniqueness_score": 93,
        "template": "culture",
        "coordinates": {"lat": 31.629, "lon": -7.981},
        "climate": {
            "ru": "Сухое тепло в медине (+22..+28 °C) и свежесть предгорий Высокого Атласа.",
            "kk": "Мединада құрғақ жылу (+22..+28 °C), Биік Атлас бөктерінде самал жел.",
            "en": "Dry sunny warmth in the medina (+22..+28 °C) and crisp High Atlas foothills.",
        },
    },
    "arusha-landscapes-and-wildlife": {
        "visa_status": "visa_on_arrival",
        "visa_max_days": 90,
        "flight_hours_from_almaty": 11.0,
        "direct_flight_from_kz": False,
        "distance_km_from_almaty": 6250,
        "best_months": [1, 2, 6, 7, 8, 9, 10],
        "max_altitude_m": 2200,
        "difficulty_level": 3,
        "offline_signal_note": True,
        "nomad_uniqueness_score": 96,
        "template": "mountain",
        "coordinates": {"lat": -3.386, "lon": 36.682},
        "climate": {
            "ru": "Сухой сезон сафари (+20..+27 °C днём, +10 °C на кратере Нгоронгоро на рассвете).",
            "kk": "Сафариге арналған құрғақ маусым (+20..+27 °C, таңертең кратерде +10 °C).",
            "en": "Dry safari season (+20..+27 °C days, +10 °C early mornings on Ngorongoro rim).",
        },
    },
    "cape-town-coastal-roads": {
        "visa_status": "embassy_visa",
        "visa_max_days": 30,
        "flight_hours_from_almaty": 14.5,
        "direct_flight_from_kz": False,
        "distance_km_from_almaty": 9850,
        "best_months": [1, 2, 3, 11, 12],
        "max_altitude_m": 1085,
        "difficulty_level": 2,
        "offline_signal_note": False,
        "nomad_uniqueness_score": 91,
        "template": "mountain",
        "coordinates": {"lat": -33.924, "lon": 18.424},
        "climate": {
            "ru": "Южное лето с ноября по март (+22..+28 °C), ясная видимость со Столовой горы.",
            "kk": "Қараша–наурыз аралығындағы оңтүстік жазы (+22..+28 °C).",
            "en": "Southern hemisphere summer Nov–Mar (+22..+28 °C) with clear Table Mountain views.",
        },
    },
    "luxor-stories-of-the-nile": {
        "visa_status": "visa_on_arrival",
        "visa_max_days": 30,
        "flight_hours_from_almaty": 6.4,
        "direct_flight_from_kz": True,
        "distance_km_from_almaty": 4380,
        "best_months": [1, 2, 3, 11, 12],
        "max_altitude_m": 110,
        "difficulty_level": 2,
        "offline_signal_note": False,
        "nomad_uniqueness_score": 90,
        "template": "culture",
        "coordinates": {"lat": 25.687, "lon": 32.639},
        "climate": {
            "ru": "Комфортная тёплая зима долины Нила (+21..+27 °C) без летнего зноя.",
            "kk": "Ніл аңғарының жайлы жылы қысы (+21..+27 °C).",
            "en": "Comfortable warm Nile Valley winter (+21..+27 °C) free of summer heat.",
        },
    },
    "utah-red-rock-trails": {
        "visa_status": "embassy_visa",
        "visa_max_days": 90,
        "flight_hours_from_almaty": 16.0,
        "direct_flight_from_kz": False,
        "distance_km_from_almaty": 10200,
        "best_months": [4, 5, 9, 10],
        "max_altitude_m": 2400,
        "difficulty_level": 4,
        "offline_signal_note": True,
        "nomad_uniqueness_score": 94,
        "template": "mountain",
        "coordinates": {"lat": 37.298, "lon": -113.026},
        "climate": {
            "ru": "Сухой каньонный климат (+16..+26 °C), большие перепады между утром и полднем.",
            "kk": "Құрғақ каньон климаты (+16..+26 °C), таң мен түс арасында температура ауытқиды.",
            "en": "Dry high-desert canyon climate (+16..+26 °C) with cool mornings and bright sun.",
        },
    },
    "banff-lakes-and-forest-paths": {
        "visa_status": "embassy_visa",
        "visa_max_days": 90,
        "flight_hours_from_almaty": 14.0,
        "direct_flight_from_kz": False,
        "distance_km_from_almaty": 8650,
        "best_months": [6, 7, 8, 9],
        "max_altitude_m": 2250,
        "difficulty_level": 3,
        "offline_signal_note": True,
        "nomad_uniqueness_score": 95,
        "template": "mountain",
        "coordinates": {"lat": 51.178, "lon": -115.570},
        "climate": {
            "ru": "Бирюзовые ледниковые озёра открыты с июня по сентябрь (+12..+22 °C).",
            "kk": "Көгілдір мұздық көлдер маусым–қыркүйекте ашық (+12..+22 °C).",
            "en": "Turquoise glacial lakes are ice-free June–September (+12..+22 °C).",
        },
    },
    "oaxaca-markets-and-artisans": {
        "visa_status": "embassy_visa",
        "visa_max_days": 90,
        "flight_hours_from_almaty": 17.5,
        "direct_flight_from_kz": False,
        "distance_km_from_almaty": 12450,
        "best_months": [1, 2, 3, 10, 11, 12],
        "max_altitude_m": 1555,
        "difficulty_level": 2,
        "offline_signal_note": False,
        "nomad_uniqueness_score": 92,
        "template": "food",
        "coordinates": {"lat": 17.073, "lon": -96.726},
        "climate": {
            "ru": "Вечное весеннее тепло горной долины (+20..+27 °C), сухо с октября по апрель.",
            "kk": "Тау аңғарының көктемгі жылуы (+20..+27 °C), қазан–сәуірде құрғақ.",
            "en": "Springlike valley warmth (+20..+27 °C) with dry skies October through April.",
        },
    },
    "sacred-valley-villages-and-terraces": {
        "visa_status": "visa_free",
        "visa_max_days": 90,
        "flight_hours_from_almaty": 19.0,
        "direct_flight_from_kz": False,
        "distance_km_from_almaty": 14100,
        "best_months": [5, 6, 7, 8, 9],
        "max_altitude_m": 3400,
        "difficulty_level": 4,
        "offline_signal_note": True,
        "nomad_uniqueness_score": 97,
        "template": "mountain",
        "coordinates": {"lat": -13.332, "lon": -72.116},
        "climate": {
            "ru": "Сухой андский сезон май–сентябрь (+16..+21 °C днём, +4 °C ночью), нужна акклиматизация к высоте.",
            "kk": "Анд тауларының құрғақ маусымы мамыр–қыркүйек (+16..+21 °C, түнде +4 °C).",
            "en": "Dry Andean season May–Sep (+16..+21 °C days, +4 °C nights); allow altitude pacing.",
        },
    },
    "rio-neighbourhoods-and-seafront": {
        "visa_status": "visa_free",
        "visa_max_days": 30,
        "flight_hours_from_almaty": 17.0,
        "direct_flight_from_kz": False,
        "distance_km_from_almaty": 13450,
        "best_months": [4, 5, 8, 9, 10],
        "max_altitude_m": 710,
        "difficulty_level": 2,
        "offline_signal_note": False,
        "nomad_uniqueness_score": 89,
        "template": "beach",
        "coordinates": {"lat": -22.906, "lon": -43.172},
        "climate": {
            "ru": "Тёплое атлантическое побережье (+24..+29 °C), комфортно вне пиковой жары.",
            "kk": "Атлант жағалауының жылы маусымы (+24..+29 °C).",
            "en": "Warm Atlantic coast (+24..+29 °C), pleasant outside peak summer humidity.",
        },
    },
    "patagonia-walks-and-wide-skies": {
        "visa_status": "visa_free",
        "visa_max_days": 30,
        "flight_hours_from_almaty": 20.0,
        "direct_flight_from_kz": False,
        "distance_km_from_almaty": 15200,
        "best_months": [1, 2, 3, 11, 12],
        "max_altitude_m": 1500,
        "difficulty_level": 4,
        "offline_signal_note": True,
        "nomad_uniqueness_score": 98,
        "template": "mountain",
        "coordinates": {"lat": -50.337, "lon": -72.264},
        "climate": {
            "ru": "Австральное лето ноябрь–март (+8..+17 °C), переменчивый патагонский ветер у ледников.",
            "kk": "Қараша–наурыздағы Патагония жазы (+8..+17 °C), мұздықтар маңында екпінді жел.",
            "en": "Austral summer Nov–Mar (+8..+17 °C) with crisp glacier winds.",
        },
    },
    "queensland-rainforest-and-sea": {
        "visa_status": "embassy_visa",
        "visa_max_days": 90,
        "flight_hours_from_almaty": 13.5,
        "direct_flight_from_kz": False,
        "distance_km_from_almaty": 9900,
        "best_months": [5, 6, 7, 8, 9, 10],
        "max_altitude_m": 400,
        "difficulty_level": 2,
        "offline_signal_note": True,
        "nomad_uniqueness_score": 92,
        "template": "beach",
        "coordinates": {"lat": -16.918, "lon": 145.778},
        "climate": {
            "ru": "Сухой сезон Большого Барьерного рифа (+24..+28 °C), чистейшая вода для снорклинга.",
            "kk": "Үлкен Тосқауыл рифінің құрғақ маусымы (+24..+28 °C), су асты таза.",
            "en": "Dry Great Barrier Reef season (+24..+28 °C) with crystal-clear water visibility.",
        },
    },
    "south-island-lakes-and-valleys": {
        "visa_status": "embassy_visa",
        "visa_max_days": 90,
        "flight_hours_from_almaty": 16.5,
        "direct_flight_from_kz": False,
        "distance_km_from_almaty": 12800,
        "best_months": [1, 2, 3, 11, 12],
        "max_altitude_m": 1650,
        "difficulty_level": 3,
        "offline_signal_note": True,
        "nomad_uniqueness_score": 97,
        "template": "mountain",
        "coordinates": {"lat": -45.031, "lon": 168.662},
        "climate": {
            "ru": "Альпийское лето южного полушария (+14..+22 °C), яркие фьорды и чистые звёздные ночи.",
            "kk": "Оңтүстік жарты шардың альпілік жазы (+14..+22 °C), таза фьордтар.",
            "en": "Southern alpine summer (+14..+22 °C) with clear fjords and dark-sky stargazing.",
        },
    },
    "monteverde-cloud-forest": {
        "visa_status": "visa_free",
        "visa_max_days": 30,
        "flight_hours_from_almaty": 18.0,
        "direct_flight_from_kz": False,
        "distance_km_from_almaty": 13100,
        "best_months": [1, 2, 3, 4, 12],
        "max_altitude_m": 1750,
        "difficulty_level": 3,
        "offline_signal_note": True,
        "nomad_uniqueness_score": 95,
        "template": "mountain",
        "coordinates": {"lat": 10.300, "lon": -84.800},
        "climate": {
            "ru": "Облачный тропический лес (+16..+22 °C), лёгкая морось и утренние туманы в кронах.",
            "kk": "Бұлтты тропикалық орман (+16..+22 °C), таңғы тұман мен самал.",
            "en": "Misty cloud forest (+16..+22 °C) with canopy trails and cool morning breezes.",
        },
    },
}


def _fallback_intelligence(exp: Experience, dest: Destination) -> dict[str, Any]:
    category = exp.category or "Nature"
    template = "mountain"
    if category == "Beach":
        template = "beach"
    elif category in ("Culture", "City"):
        template = "culture"
    elif category == "Food":
        template = "food"
    is_kz = dest.slug == "kazakhstan" or "алмат" in (dest.name or "").lower() or "almaty" in (dest.slug or "").lower()
    return {
        "visa_status": "domestic" if is_kz else "visa_free",
        "visa_max_days": None if is_kz else 30,
        "flight_hours_from_almaty": 0.0 if is_kz else 5.5,
        "direct_flight_from_kz": True if is_kz else False,
        "distance_km_from_almaty": 180 if is_kz else 3400,
        "best_months": [4, 5, 6, 9, 10],
        "max_altitude_m": 2100 if template == "mountain" else 400,
        "difficulty_level": 3 if template == "mountain" else 2,
        "offline_signal_note": template == "mountain",
        "nomad_uniqueness_score": 90,
        "template": template,
        "coordinates": {"lat": 43.222, "lon": 76.851},
        "climate": {
            "ru": "Оптимально в тёплый и межсезонный период с лёгкой защитой от ветра.",
            "kk": "Жылы және маусымаралық кезеңде саяхаттауға өте қолайлы.",
            "en": "Best enjoyed in mild spring/autumn windows with a light wind layer.",
        },
    }


def _build_card(exp: Experience, dest: Destination) -> dict[str, Any]:
    meta = TOUR_INTELLIGENCE.get(exp.slug) or _fallback_intelligence(exp, dest)
    visa_code = meta["visa_status"]
    diff_level = meta["difficulty_level"]
    template = meta["template"]
    price_kzt = float(exp.price_from or 0)
    per_day_kzt = round(price_kzt / max(int(exp.duration_days or 1), 1))
    return {
        "slug": exp.slug,
        "destination_slug": dest.slug,
        "title": exp.title,
        "title_kk": exp.title_kk or exp.title,
        "title_en": exp.title_en or exp.title,
        "destination": dest.name,
        "destination_kk": dest.name_kk or dest.name,
        "destination_en": dest.name_en or dest.name,
        "country": dest.country,
        "country_kk": dest.country_kk or dest.country,
        "country_en": dest.country_en or dest.country,
        "continent": dest.continent,
        "category": exp.category,
        "duration_days": exp.duration_days,
        "price_from_kzt": int(round(price_kzt)),
        "price_per_day_kzt": int(per_day_kzt),
        "rating": float(exp.rating or 0),
        "image_url": exp.image_url,
        "visa_status": visa_code,
        "visa_label": VISA_LABELS[visa_code],
        "visa_free_for_kz": visa_code in ("domestic", "visa_free"),
        "visa_max_days": meta["visa_max_days"],
        "flight_hours_from_almaty": meta["flight_hours_from_almaty"],
        "direct_flight_from_kz": meta["direct_flight_from_kz"],
        "distance_km_from_almaty": meta["distance_km_from_almaty"],
        "best_months": meta["best_months"],
        "max_altitude_m": meta["max_altitude_m"],
        "difficulty_level": diff_level,
        "difficulty_label": DIFFICULTY_LABELS[diff_level],
        "offline_signal_note": meta["offline_signal_note"],
        "nomad_uniqueness_score": meta["nomad_uniqueness_score"],
        "climate": meta["climate"],
        "coordinates": meta["coordinates"],
        "packing_checklist": PACKING_TEMPLATES[template],
    }


def list_travel_intelligence(
    db: Session,
    *,
    visa_free: bool | None = None,
    direct_flight: bool | None = None,
    max_flight_hours: float | None = None,
    month: int | None = None,
    offline_only: bool | None = None,
) -> list[dict[str, Any]]:
    rows = db.execute(
        select(Experience, Destination)
        .join(Destination, Experience.destination_id == Destination.id)
        .where(Experience.is_published.is_(True), Experience.is_monitoring.is_(False))
        .order_by(Experience.id)
    ).all()
    items = [_build_card(exp, dest) for exp, dest in rows]
    if visa_free is True:
        items = [item for item in items if item["visa_free_for_kz"]]
    if direct_flight is True:
        items = [item for item in items if item["direct_flight_from_kz"]]
    if max_flight_hours is not None:
        items = [item for item in items if item["flight_hours_from_almaty"] <= max_flight_hours]
    if month is not None:
        items = [item for item in items if month in item["best_months"]]
    if offline_only is True:
        items = [item for item in items if item["offline_signal_note"]]
    return items


def get_travel_intelligence(db: Session, slug: str) -> dict[str, Any] | None:
    row = db.execute(
        select(Experience, Destination)
        .join(Destination, Experience.destination_id == Destination.id)
        .where(
            Experience.slug == slug,
            Experience.is_published.is_(True),
            Experience.is_monitoring.is_(False),
        )
    ).first()
    if not row:
        return None
    exp, dest = row
    return _build_card(exp, dest)


def calculate_group_split(
    base_price_kzt: Decimal,
    travelers: int,
    *,
    extras_per_person_kzt: Decimal = Decimal("0"),
    promo_code: str | None = None,
) -> dict[str, Any]:
    """Compute exact KZT group cost breakdown and multi-size savings scenarios."""

    def _round_kzt(value: Decimal) -> int:
        return int(value.quantize(Decimal("1"), rounding=ROUND_HALF_UP))

    code = (promo_code or "").strip().upper()
    discount_rate = PROMO_CODES.get(code, Decimal("0"))
    unit_subtotal = base_price_kzt + extras_per_person_kzt
    subtotal = unit_subtotal * travelers
    discount = subtotal * discount_rate
    total = subtotal - discount
    per_person = total / travelers

    scenarios = []
    for size in (1, 2, 4, 6):
        s_subtotal = unit_subtotal * size
        s_discount = s_subtotal * discount_rate
        s_total = s_subtotal - s_discount
        s_per_person = s_total / size
        # Group-friendly transparent transfer sharing estimate when transfer extra > 0
        shared_transfer_saving = int(
            max(Decimal("0"), extras_per_person_kzt * Decimal("0.35") * (size - 1) / size)
            if size > 1 and extras_per_person_kzt > 0
            else 0
        )
        scenarios.append({
            "travelers": size,
            "total_kzt": _round_kzt(s_total),
            "per_person_kzt": _round_kzt(s_per_person) - shared_transfer_saving,
            "transfer_share_saving_per_person_kzt": shared_transfer_saving,
        })

    return {
        "travelers": travelers,
        "promo_applied": code if discount_rate > 0 else None,
        "discount_percent": int(discount_rate * 100),
        "subtotal_kzt": _round_kzt(subtotal),
        "discount_kzt": _round_kzt(discount),
        "total_kzt": _round_kzt(total),
        "per_person_kzt": _round_kzt(per_person),
        "per_person_usd_approx": round(float(per_person) / 500.0, 2),
        "per_person_eur_approx": round(float(per_person) / 545.0, 2),
        "scenarios": scenarios,
    }


def distance_km(lat1: float, lon1: float, lat2: float, lon2: float) -> int:
    """Haversine distance helper in km."""
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return int(round(2 * r * math.asin(math.sqrt(a))))
