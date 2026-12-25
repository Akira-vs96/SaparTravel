import React, { useMemo, useState } from "react";
import {
  ArrowRight,
  CalendarDays,
  Compass,
  Mountain,
  Plane,
  ShieldCheck,
  Sparkles,
  WifiOff,
} from "lucide-react";
import { Link } from "react-router-dom";
import { useApp } from "../context";
import { priceBreakdown } from "../i18n";
import { EmptyState, PageHeading, Photo, ResourceState, useResource } from "../components/common";

const MONTH_OPTIONS = {
  ru: ["Январь", "Февраль", "Март", "Апрель", "Май", "Июнь", "Июль", "Август", "Сентябрь", "Октябрь", "Ноябрь", "Декабрь"],
  kk: ["Қаңтар", "Ақпан", "Наурыз", "Сәуір", "Мамыр", "Маусым", "Шілде", "Тамыз", "Қыркүйек", "Қазан", "Қараша", "Желтоқсан"],
  en: ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
};

function projectToSvg(lat, lon) {
  const x = ((lon + 180) / 360) * 860 + 20;
  const y = ((90 - lat) / 180) * 380 + 20;
  return { x, y };
}

export default function ExpeditionPlanner() {
  const { lang, t, displayCurrency } = useApp();
  const [visaFreeOnly, setVisaFreeOnly] = useState(false);
  const [directOnly, setDirectOnly] = useState(false);
  const [shortFlightOnly, setShortFlightOnly] = useState(false);
  const [offlineOnly, setOfflineOnly] = useState(false);
  const [selectedMonth, setSelectedMonth] = useState("");
  const [activeSlug, setActiveSlug] = useState("almaty-lakes-and-canyons");

  const resource = useResource("/travel-intelligence");

  const formatAmount = (kzt) => {
    const parts = priceBreakdown(kzt, lang);
    if (displayCurrency === "USD") return parts.usd;
    if (displayCurrency === "EUR") return parts.eur;
    return parts.primary;
  };

  const filtered = useMemo(() => {
    const list = resource.data?.items || [];
    return list.filter((item) => {
      if (visaFreeOnly && !item.visa_free_for_kz) return false;
      if (directOnly && !item.direct_flight_from_kz) return false;
      if (shortFlightOnly && item.flight_hours_from_almaty > 7) return false;
      if (offlineOnly && !item.offline_signal_note) return false;
      if (selectedMonth && !item.best_months.includes(Number(selectedMonth))) return false;
      return true;
    });
  }, [resource.data, visaFreeOnly, directOnly, shortFlightOnly, offlineOnly, selectedMonth]);

  const activeItem =
    filtered.find((item) => item.slug === activeSlug) ||
    filtered[0] ||
    null;

  const resetFilters = () => {
    setVisaFreeOnly(false);
    setDirectOnly(false);
    setShortFlightOnly(false);
    setOfflineOnly(false);
    setSelectedMonth("");
  };

  const hubCoords = projectToSvg(43.222, 76.8512);
  const months = MONTH_OPTIONS[lang] || MONTH_OPTIONS.ru;

  const localizeField = (item, base) =>
    (lang !== "ru" && item[`${base}_${lang}`]) || item[base];

  return (
    <div className="page-container planner-page">
      <PageHeading eyebrow={t("plannerEyebrow")} title={t("plannerTitle")} />
      <p className="catalog-intro">{t("plannerLead")}</p>

      <div className="planner-filters surface">
        <div className="planner-chip-group">
          <button
            type="button"
            className={`chip-toggle ${visaFreeOnly ? "active" : ""}`}
            onClick={() => setVisaFreeOnly((v) => !v)}
          >
            <ShieldCheck size={15} /> {t("filterVisaFree")}
          </button>
          <button
            type="button"
            className={`chip-toggle ${directOnly ? "active" : ""}`}
            onClick={() => setDirectOnly((v) => !v)}
          >
            <Plane size={15} /> {t("filterDirectFlight")}
          </button>
          <button
            type="button"
            className={`chip-toggle ${shortFlightOnly ? "active" : ""}`}
            onClick={() => setShortFlightOnly((v) => !v)}
          >
            <Compass size={15} /> {t("filterShortFlight")}
          </button>
          <button
            type="button"
            className={`chip-toggle ${offlineOnly ? "active" : ""}`}
            onClick={() => setOfflineOnly((v) => !v)}
          >
            <WifiOff size={15} /> {t("filterOfflineReady")}
          </button>
        </div>

        <label className="planner-month-select">
          <span>
            <CalendarDays size={15} /> {t("seasonMonth")}
          </span>
          <select
            value={selectedMonth}
            onChange={(e) => setSelectedMonth(e.target.value)}
          >
            <option value="">{t("allMonths")}</option>
            {months.map((label, idx) => (
              <option key={label} value={idx + 1}>
                {label}
              </option>
            ))}
          </select>
        </label>
      </div>

      <ResourceState resource={resource}>
        {() => (
          <>
            <section className="surface route-compass-card">
              <div className="route-compass-head">
                <div>
                  <h2>{t("routeCompassTitle")}</h2>
                  <small>
                    {filtered.length} / {resource.data?.total || 0} {t("results")}
                  </small>
                </div>
                <Link to="/assistant" className="button secondary small">
                  <Sparkles size={15} /> {t("heroAiCta")}
                </Link>
              </div>

              <div className="route-compass-layout">
                <div className="route-map-wrap">
                  <svg
                    viewBox="0 0 900 420"
                    className="route-compass-svg"
                    role="img"
                    aria-label={t("routeCompassTitle")}
                  >
                    <defs>
                      <radialGradient id="hubGlow" cx="50%" cy="50%" r="50%">
                        <stop offset="0%" stopColor="#0284c7" stopOpacity="0.35" />
                        <stop offset="100%" stopColor="#0284c7" stopOpacity="0" />
                      </radialGradient>
                    </defs>
                    <rect width="900" height="420" rx="18" className="compass-bg" />
                    {[90, 180, 270, 360].map((y) => (
                      <line key={`h-${y}`} x1="20" y1={y} x2="880" y2={y} className="compass-grid" />
                    ))}
                    {[150, 300, 450, 600, 750].map((x) => (
                      <line key={`v-${x}`} x1={x} y1="20" x2={x} y2="400" className="compass-grid" />
                    ))}

                    <circle cx={hubCoords.x} cy={hubCoords.y} r="44" fill="url(#hubGlow)" />

                    {filtered.map((item) => {
                      const pt = projectToSvg(item.coordinates.lat, item.coordinates.lon);
                      const isSelected = activeItem?.slug === item.slug;
                      const mx = (hubCoords.x + pt.x) / 2;
                      const my = Math.min(hubCoords.y, pt.y) - 36;
                      return (
                        <g key={item.slug}>
                          <path
                            d={`M ${hubCoords.x} ${hubCoords.y} Q ${mx} ${my} ${pt.x} ${pt.y}`}
                            fill="none"
                            className={`compass-arc ${isSelected ? "active" : ""}`}
                          />
                          <circle
                            cx={pt.x}
                            cy={pt.y}
                            r={isSelected ? 7.5 : 5}
                            className={`compass-dot ${item.visa_free_for_kz ? "free" : "visa"} ${isSelected ? "selected" : ""}`}
                            onClick={() => setActiveSlug(item.slug)}
                          />
                        </g>
                      );
                    })}

                    <circle cx={hubCoords.x} cy={hubCoords.y} r="7" className="compass-hub-dot" />
                    <text x={hubCoords.x + 11} y={hubCoords.y - 8} className="compass-hub-label">
                      Almaty (ALA)
                    </text>
                  </svg>
                </div>

                {activeItem && (
                  <article className="compass-detail-card">
                    <Photo src={activeItem.image_url} alt={localizeField(activeItem, "title")} />
                    <div className="compass-detail-body">
                      <span className={`visa-pill ${activeItem.visa_free_for_kz ? "visa-free" : "visa-needed"}`}>
                        {activeItem.visa_label[lang] || activeItem.visa_label.ru}
                      </span>
                      <h3>{localizeField(activeItem, "title")}</h3>
                      <p className="compass-detail-place">
                        {localizeField(activeItem, "destination")} · {localizeField(activeItem, "country")}
                      </p>
                      <p className="compass-detail-climate">
                        {activeItem.climate[lang] || activeItem.climate.ru}
                      </p>
                      <div className="compass-detail-stats">
                        <span>
                          <Plane size={15} />{" "}
                          {activeItem.flight_hours_from_almaty === 0
                            ? t("localDeparture")
                            : `${activeItem.flight_hours_from_almaty} ${t("flightHoursShort")}`}
                        </span>
                        <span>
                          <Mountain size={15} /> {activeItem.max_altitude_m} m
                        </span>
                        <strong>{formatAmount(activeItem.price_from_kzt)}</strong>
                      </div>
                      <Link to={`/trips/${activeItem.slug}`} className="button primary full-width">
                        {t("openTripPassport")} <ArrowRight size={16} />
                      </Link>
                    </div>
                  </article>
                )}
              </div>
            </section>

            <section className="planner-results-grid">
              {filtered.length === 0 ? (
                <div className="planner-empty-wrap">
                  <EmptyState
                    title={t("noResults")}
                    text={t("noResultsText")}
                    action={false}
                  >
                    <button
                      type="button"
                      className="button secondary"
                      onClick={resetFilters}
                    >
                      {t("reset")}
                    </button>
                  </EmptyState>
                </div>
              ) : (
                filtered.map((item) => (
                  <article
                    key={item.slug}
                    className={`surface planner-route-card ${activeItem?.slug === item.slug ? "selected" : ""}`}
                    onClick={() => setActiveSlug(item.slug)}
                  >
                    <div className="planner-card-top">
                      <span className={`visa-pill ${item.visa_free_for_kz ? "visa-free" : "visa-needed"}`}>
                        {item.visa_label[lang] || item.visa_label.ru}
                      </span>
                      <span className="nomad-score-chip">
                        {item.nomad_uniqueness_score}/100
                      </span>
                    </div>
                    <h3>{localizeField(item, "title")}</h3>
                    <p className="planner-place">
                      {localizeField(item, "destination")} · {localizeField(item, "country")}
                    </p>
                    <div className="planner-meta-row">
                      <span>
                        <Plane size={14} />{" "}
                        {item.flight_hours_from_almaty === 0
                          ? t("localDeparture")
                          : `${item.flight_hours_from_almaty} ${t("flightHoursShort")}`}
                      </span>
                      <span>
                        <Mountain size={14} /> {item.max_altitude_m} {t("altitudeUnit")}
                      </span>
                      {item.offline_signal_note && (
                        <span>
                          <WifiOff size={14} /> QR PDF
                        </span>
                      )}
                    </div>
                    <div className="planner-card-footer">
                      <div>
                        <strong>{formatAmount(item.price_from_kzt)}</strong>
                        <small>
                          {formatAmount(item.price_per_day_kzt)} / {t("days")}
                        </small>
                      </div>
                      <Link to={`/trips/${item.slug}`} className="text-link">
                        {t("tripDetails")} <ArrowRight size={15} />
                      </Link>
                    </div>
                  </article>
                ))
              )}
            </section>
          </>
        )}
      </ResourceState>
    </div>
  );
}
