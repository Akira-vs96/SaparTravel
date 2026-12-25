import React, { Suspense, lazy, useState } from "react";
import {
  ArrowRight,
  ArrowUpRight,
  CalendarDays,
  Compass,
  Mountain,
  Search,
  ShieldCheck,
  Sparkles,
  UsersRound,
  Utensils,
  Waves,
  Building2,
  Landmark,
  Globe2,
  MapPin,
  Plane,
  WifiOff,
} from "lucide-react";
import { Link, useNavigate } from "react-router-dom";
import { useApp } from "../context";
import { CATEGORIES } from "../i18n";
import { Photo, ResourceState, useResource } from "../components/common";
import TourCard from "../components/TourCard";
const TravelGlobe3D = lazy(() => import("../components/TravelGlobe3D"));
const MountainTerrain3D = lazy(() => import("../components/MountainTerrain3D"));

const categoryIcons = [Mountain, Landmark, Compass, Utensils, Waves, Building2];

const QUICK_HUBS = [
  { slug: "kazakhstan", label: "Almaty · KZ" },
  { slug: "georgia", label: "Tbilisi · GE" },
  { slug: "japan", label: "Kyoto · JP" },
  { slug: "indonesia", label: "Bali · ID" },
  { slug: "italy", label: "Tuscany · IT" },
];

export default function Home() {
  const { lang, t } = useApp();
  const navigate = useNavigate();
  const [query, setQuery] = useState("");
  const [date, setDate] = useState("");
  const [travelers, setTravelers] = useState(1);
  const tours = useResource(
    `/experiences?lang=${lang}&page_size=6&sort=recommended`,
  );
  const destinations = useResource(`/destinations?lang=${lang}`);

  const moodFilters = [
    { key: "moodKazakhstan", to: "/explore?destination=kazakhstan" },
    { key: "moodVisaFree", to: "/planner" },
    { key: "moodBudget", to: "/explore?max_price=450000" },
    { key: "moodWeekend", to: "/explore?duration_max=5" },
    { key: "moodMountains", to: "/explore?category=Nature" },
    { key: "moodOcean", to: "/explore?category=Beach" },
    { key: "moodGastro", to: "/explore?category=Food" },
  ];

  return (
    <>
      <section className="journey-hero nomad-hero">
        <Photo
          src="https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?auto=format&fit=crop&w=2000&q=90"
          alt={t("heroLocation")}
          className="nomad-hero-photo"
          loading="eager"
          fetchPriority="high"
        />
        <div className="nomad-hero-bg-glow" aria-hidden="true" />
        <div className="nomad-hero-grid">
          <div className="journey-content nomad-hero-copy">
            <p className="hero-eyebrow">
              <span /> {t("heroHubBadge")}
            </p>
            <h1>
              {t("journeyTitle")}
              <br />
              <em>{t("journeyAccent")}</em>
            </h1>
            <p className="hero-lead">{t("journeyText")}</p>
            <div className="hero-cta-row">
              <Link to="/explore" className="button primary">
                {t("findTrip")} <ArrowUpRight size={19} />
              </Link>
              <Link to="/assistant" className="button hero-glass-btn">
                <Sparkles size={17} /> {t("heroAiCta")}
              </Link>
            </div>
            <div className="hero-hub-pills" aria-label={t("destinations")}>
              {QUICK_HUBS.map((hub) => (
                <Link
                  key={hub.slug}
                  to={`/explore?destination=${hub.slug}`}
                  className="hero-hub-pill"
                >
                  <MapPin size={13} />
                  {hub.label}
                </Link>
              ))}
            </div>
          </div>

          <div className="nomad-hero-stage">
            <Suspense
              fallback={
                <div className="globe-fallback" aria-hidden="true">
                  <div className="globe-fallback-orb" />
                </div>
              }
            >
              <TravelGlobe3D />
            </Suspense>
            <div className="globe-hud-card">
              <span className="globe-hud-dot" />
              <div>
                <strong>43.22° N · 76.85° E</strong>
                <small>{t("heroGlobeHint")}</small>
              </div>
            </div>
          </div>
        </div>
      </section>

      <div className="journey-search-wrap">
        <form
          className="journey-search"
          onSubmit={(event) => {
            event.preventDefault();
            const search = new URLSearchParams({
              travelers: String(travelers),
            });
            if (query) search.set("q", query);
            if (date) search.set("date_from", date);
            navigate(`/explore?${search}`);
          }}
        >
          <label>
            <span>
              <Search size={17} /> {t("where")}
            </span>
            <input
              aria-label={t("destinationLabel")}
              placeholder={t("searchPlaceholder")}
              maxLength={100}
              value={query}
              onChange={(e) => setQuery(e.target.value)}
            />
          </label>
          <label>
            <span>
              <CalendarDays size={17} /> {t("dateFrom")}
            </span>
            <input
              type="date"
              value={date}
              onChange={(e) => setDate(e.target.value)}
              aria-label={t("dateFrom")}
            />
          </label>
          <label>
            <span>
              <UsersRound size={17} /> {t("travelers")}
            </span>
            <select
              value={travelers}
              onChange={(e) => setTravelers(Number(e.target.value))}
            >
              {[1, 2, 3, 4, 5, 6, 8, 10].map((n) => (
                <option key={n} value={n}>
                  {n} {t("travelersShort")}
                </option>
              ))}
            </select>
          </label>
          <button className="button dark">
            <Search size={18} />
            {t("search")}
          </button>
        </form>
        <div className="mood-filter-strip">
          {moodFilters.map((chip) => (
            <Link key={chip.key} to={chip.to} className="mood-chip">
              {t(chip.key)}
            </Link>
          ))}
        </div>
      </div>

      <section className="section category-section">
        <div className="section-heading">
          <div>
            <p className="eyebrow">SAPAR / {t("category")}</p>
            <h2>{t("travelYourWay")}</h2>
          </div>
          <Link className="text-link" to="/explore">
            {t("viewAll")} <ArrowUpRight size={18} />
          </Link>
        </div>
        <div className="category-grid">
          {CATEGORIES.map((category, index) => {
            const Icon = categoryIcons[index];
            return (
              <Link key={category} to={`/explore?category=${category}`}>
                <span className="category-icon">
                  <Icon size={25} strokeWidth={1.6} />
                </span>
                <span>{t(category)}</span>
                <ArrowUpRight size={16} />
              </Link>
            );
          })}
        </div>
      </section>

      <section className="section home-trips">
        <div className="section-heading">
          <div>
            <p className="eyebrow">{t("curatedLabel")}</p>
            <h2>{t("handpicked")}</h2>
            <p>{t("handpickedText")}</p>
          </div>
          <Link to="/explore" className="text-link">
            {t("viewAll")} <ArrowRight size={17} />
          </Link>
        </div>
        <ResourceState resource={tours}>
          {(data) => (
            <div className="tour-grid">
              {data.items.map((tour) => (
                <TourCard tour={tour} key={tour.id} />
              ))}
            </div>
          )}
        </ResourceState>
      </section>

      <section className="section ai-3d-spotlight">
        <div className="ai-3d-card">
          <Suspense fallback={null}>
            <MountainTerrain3D className="ai-3d-backdrop" />
          </Suspense>
          <div className="ai-3d-content">
            <p className="eyebrow ai-3d-eyebrow">
              <Sparkles size={14} /> {t("aiBannerEyebrow")}
            </p>
            <h2>{t("aiBannerTitle")}</h2>
            <p>{t("aiBannerText")}</p>
            <div className="ai-3d-actions">
              <Link to="/assistant" className="button primary">
                <Sparkles size={17} /> {t("heroAiCta")}
                <ArrowUpRight size={18} />
              </Link>
              <Link
                className="button hero-glass-btn"
                to="/recommendations?budget=500000&duration_max=7&travelers=1"
              >
                {t("findMatch")}
              </Link>
            </div>
          </div>
        </div>
      </section>

      <section className="section destinations-section" id="destinations">
        <div className="section-heading">
          <div>
            <p className="eyebrow">{t("continentsLabel")}</p>
            <h2>{t("worldTitle")}</h2>
          </div>
          <Link className="text-link" to="/explore">
            {t("viewAll")} <ArrowRight size={17} />
          </Link>
        </div>
        <ResourceState resource={destinations}>
          {(data) => (
            <div className="destination-grid">
              {data.items
                .filter((item) => item.tour_count > 0)
                .slice(0, 6)
                .map((destination) => (
                  <Link
                    className="destination-card"
                    to={`/explore?destination=${destination.slug}`}
                    key={destination.id}
                  >
                    <Photo src={destination.image_url} alt={destination.name} />
                    <div>
                      <span>{t(destination.continent)}</span>
                      <h3>{destination.name}</h3>
                      <p>
                        {destination.tour_count} {t("results")}
                      </p>
                    </div>
                    <ArrowUpRight size={23} />
                  </Link>
                ))}
            </div>
          )}
        </ResourceState>
      </section>

      <section className="section usp-section">
        <div className="section-heading">
          <div>
            <p className="eyebrow">{t("uspEyebrow")}</p>
            <h2>{t("uspTitle")}</h2>
          </div>
          <Link className="text-link" to="/planner">
            {t("plannerNav")} <ArrowUpRight size={17} />
          </Link>
        </div>
        <div className="usp-grid">
          {[
            { Icon: Plane, title: t("usp1Title"), text: t("usp1Text") },
            { Icon: WifiOff, title: t("usp2Title"), text: t("usp2Text") },
            { Icon: Sparkles, title: t("usp3Title"), text: t("usp3Text") },
            { Icon: UsersRound, title: t("usp4Title"), text: t("usp4Text") },
          ].map(({ Icon, title, text }, idx) => (
            <article className="surface usp-card" key={idx}>
              <span className="usp-icon">
                <Icon size={22} />
              </span>
              <h3>{title}</h3>
              <p>{text}</p>
            </article>
          ))}
        </div>
      </section>

      <section className="how-section">
        <div className="how-intro">
          <span className="tiny-star">✳</span>
          <h2>{t("howTitle")}</h2>
          <Link className="text-link" to="/about">
            {t("learnMore")} <ArrowUpRight size={17} />
          </Link>
        </div>
        <div className="how-steps">
          {[Compass, ShieldCheck, Globe2].map((Icon, index) => (
            <div key={index}>
              <div className="step-top">
                <Icon size={25} />
                <span>0{index + 1}</span>
              </div>
              <h3>{t(`step${index + 1}`)}</h3>
              <p>{t(`step${index + 1}Text`)}</p>
            </div>
          ))}
        </div>
      </section>
    </>
  );
}
