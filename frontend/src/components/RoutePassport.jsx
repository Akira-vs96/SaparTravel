import React, { useEffect, useMemo, useState } from "react";
import {
  Backpack,
  CalendarDays,
  CheckCircle2,
  Compass,
  Copy,
  Mountain,
  Plane,
  RotateCcw,
  ShieldCheck,
  Users,
  WifiOff,
} from "lucide-react";
import { useApp } from "../context";
import { money, priceBreakdown } from "../i18n";
import { api } from "../api";
import { useResource } from "./common";

const MONTH_NAMES = {
  ru: ["Янв", "Фев", "Мар", "Апр", "Май", "Июн", "Июл", "Авг", "Сен", "Окт", "Ноя", "Дек"],
  kk: ["Қаң", "Ақп", "Нау", "Сәу", "Мам", "Мау", "Шіл", "Там", "Қыр", "Қаз", "Қар", "Жел"],
  en: ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
};

export default function RoutePassport({ tour }) {
  const { lang, t, displayCurrency, notify } = useApp();
  const intel = useResource(`/travel-intelligence/${tour.slug}`);
  const storageKey = `sapar_pack_${tour.slug}`;

  const [checkedIds, setCheckedIds] = useState(() => {
    try {
      const saved = localStorage.getItem(storageKey);
      return saved ? JSON.parse(saved) : [];
    } catch {
      return [];
    }
  });
  const [essentialOnly, setEssentialOnly] = useState(false);

  const [groupSize, setGroupSize] = useState(2);
  const [promoOn, setPromoOn] = useState(true);
  const [withTransfer, setWithTransfer] = useState(false);
  const [withLunch, setWithLunch] = useState(false);
  const [serverSplit, setServerSplit] = useState(null);

  useEffect(() => {
    try {
      localStorage.setItem(storageKey, JSON.stringify(checkedIds));
    } catch {
      // ignore storage quota failures
    }
  }, [checkedIds, storageKey]);

  const extrasPerPerson = (withTransfer ? 35000 : 0) + (withLunch ? 12000 : 0);

  useEffect(() => {
    let active = true;
    if (!intel.data) return undefined;
    api("/travel-intelligence/split-calculator", {
      method: "POST",
      body: {
        slug: tour.slug,
        travelers: groupSize,
        extras_per_person_kzt: extrasPerPerson,
        promo_code: promoOn ? "SAPAR10" : null,
      },
    })
      .then((res) => {
        if (active) setServerSplit(res);
      })
      .catch(() => {
        if (active) setServerSplit(null);
      });
    return () => {
      active = false;
    };
  }, [intel.data, tour.slug, groupSize, extrasPerPerson, promoOn]);

  const checklist = useMemo(() => {
    const raw = intel.data?.packing_checklist || [];
    return essentialOnly ? raw.filter((item) => item.essential) : raw;
  }, [intel.data, essentialOnly]);

  if (intel.loading || !intel.data) {
    return null;
  }

  const card = intel.data;
  const allItems = card.packing_checklist || [];
  const completedCount = allItems.filter((item) => checkedIds.includes(item.id)).length;
  const readinessPct = allItems.length
    ? Math.round((completedCount / allItems.length) * 100)
    : 0;

  const formatAmount = (kzt) => {
    const parts = priceBreakdown(kzt, lang);
    if (displayCurrency === "USD") return parts.usd;
    if (displayCurrency === "EUR") return parts.eur;
    return parts.primary;
  };

  const toggleItem = (id) => {
    setCheckedIds((prev) =>
      prev.includes(id) ? prev.filter((item) => item !== id) : [...prev, id],
    );
  };

  const fallbackTotal =
    (Number(card.price_from_kzt || 0) + extrasPerPerson) *
    groupSize *
    (promoOn ? 0.9 : 1);
  const perPersonKzt = serverSplit?.per_person_kzt ?? Math.round(fallbackTotal / groupSize);
  const totalKzt = serverSplit?.total_kzt ?? Math.round(fallbackTotal);

  const copyBreakdown = () => {
    const title = (lang !== "ru" && tour[`title_${lang}`]) || tour.title;
    const text = [
      `SaparTravel · ${title}`,
      `${t("travelers")}: ${groupSize}`,
      `${t("splitterTotal")}: ${money(totalKzt, lang, "KZT")}`,
      `${t("splitterPerPerson")}: ${money(perPersonKzt, lang, "KZT")}`,
      promoOn ? "Promo: SAPAR10 (-10%)" : "",
    ]
      .filter(Boolean)
      .join("\n");
    navigator.clipboard?.writeText(text).catch(() => {});
    notify(t("splitterCopied"));
  };

  const monthNames = MONTH_NAMES[lang] || MONTH_NAMES.ru;

  return (
    <section className="route-passport-stack" aria-label={t("passportTitle")}>
      <div className="surface passport-card">
        <div className="passport-header">
          <div>
            <p className="eyebrow">
              <Compass size={14} /> {t("passportTitle")}
            </p>
            <h2>
              {card.visa_label[lang] || card.visa_label.ru}
              {card.visa_max_days ? ` · ${card.visa_max_days} ${t("days")}` : ""}
            </h2>
          </div>
          <span
            className={`visa-pill ${card.visa_free_for_kz ? "visa-free" : "visa-needed"}`}
          >
            <ShieldCheck size={15} />
            {card.visa_label[lang] || card.visa_label.ru}
          </span>
        </div>

        <div className="passport-metrics-grid">
          <div className="passport-metric">
            <Plane size={18} />
            <div>
              <small>{t("flightHoursShort")}</small>
              <strong>
                {card.flight_hours_from_almaty === 0
                  ? t("localDeparture")
                  : `${card.flight_hours_from_almaty} ${t("flightHoursShort")}`}
              </strong>
              <span>
                {card.direct_flight_from_kz
                  ? t("filterDirectFlight")
                  : `${card.distance_km_from_almaty} km`}
              </span>
            </div>
          </div>

          <div className="passport-metric">
            <Mountain size={18} />
            <div>
              <small>{t("altitudeLabel")}</small>
              <strong>{card.max_altitude_m} m</strong>
              <span>
                {t("difficultyLabel")}: {card.difficulty_level}/5 ·{" "}
                {card.difficulty_label[lang] || card.difficulty_label.ru}
              </span>
            </div>
          </div>

          <div className="passport-metric">
            <CalendarDays size={18} />
            <div>
              <small>{t("nomadScoreLabel")}</small>
              <strong>{card.nomad_uniqueness_score} / 100</strong>
              <span>
                {formatAmount(card.price_per_day_kzt)} / {t("days")}
              </span>
            </div>
          </div>
        </div>

        <p className="passport-climate">
          {card.climate[lang] || card.climate.ru}
        </p>

        <div className="season-strip" aria-label={t("bestSeasonLabel")}>
          <span className="season-strip-label">{t("bestSeasonLabel")}:</span>
          <div className="season-months">
            {monthNames.map((label, idx) => {
              const active = card.best_months.includes(idx + 1);
              return (
                <span
                  key={label}
                  className={`season-month ${active ? "active" : ""}`}
                >
                  {label}
                </span>
              );
            })}
          </div>
        </div>

        {card.offline_signal_note && (
          <div className="offline-ready-banner">
            <WifiOff size={18} />
            <div>
              <strong>{t("offlineBannerTitle")}</strong>
              <p>{t("offlineBannerText")}</p>
            </div>
          </div>
        )}
      </div>

      <div className="passport-tools-grid">
        <div className="surface passport-tool-card">
          <div className="tool-card-top">
            <div>
              <h3>
                <Backpack size={18} /> {t("checklistTitle")}
              </h3>
              <small>
                {t("checklistReady")}: {readinessPct}% ({completedCount}/{allItems.length})
              </small>
            </div>
            <button
              type="button"
              className="text-button"
              onClick={() => setCheckedIds([])}
            >
              <RotateCcw size={14} /> {t("checklistReset")}
            </button>
          </div>

          <div className="readiness-bar" role="progressbar" aria-valuenow={readinessPct} aria-valuemin={0} aria-valuemax={100}>
            <div style={{ width: `${readinessPct}%` }} />
          </div>

          <div className="checklist-filter-row">
            <button
              type="button"
              className={`chip-toggle ${!essentialOnly ? "active" : ""}`}
              onClick={() => setEssentialOnly(false)}
            >
              {t("checklistAll")}
            </button>
            <button
              type="button"
              className={`chip-toggle ${essentialOnly ? "active" : ""}`}
              onClick={() => setEssentialOnly(true)}
            >
              {t("checklistEssential")}
            </button>
          </div>

          <ul className="packing-list">
            {checklist.map((item) => {
              const checked = checkedIds.includes(item.id);
              return (
                <li key={item.id} className={checked ? "checked" : ""}>
                  <label>
                    <input
                      type="checkbox"
                      checked={checked}
                      onChange={() => toggleItem(item.id)}
                    />
                    <span>{item[lang] || item.ru}</span>
                    {checked && <CheckCircle2 size={15} className="pack-ok" />}
                  </label>
                </li>
              );
            })}
          </ul>
        </div>

        <div className="surface passport-tool-card">
          <div className="tool-card-top">
            <div>
              <h3>
                <Users size={18} /> {t("splitterTitle")}
              </h3>
              <small>{t("splitterSubtitle")}</small>
            </div>
          </div>

          <div className="splitter-size-pills">
            {[1, 2, 4, 6].map((size) => (
              <button
                key={size}
                type="button"
                className={`chip-toggle ${groupSize === size ? "active" : ""}`}
                onClick={() => setGroupSize(size)}
              >
                {size} {t("travelersShort")}
              </button>
            ))}
          </div>

          <div className="splitter-toggles">
            <label className="splitter-check">
              <input
                type="checkbox"
                checked={promoOn}
                onChange={(e) => setPromoOn(e.target.checked)}
              />
              <span>{t("splitterPromoToggle")}</span>
            </label>
            <label className="splitter-check">
              <input
                type="checkbox"
                checked={withTransfer}
                onChange={(e) => setWithTransfer(e.target.checked)}
              />
              <span>{t("splitterIncludeTransfer")}</span>
            </label>
            <label className="splitter-check">
              <input
                type="checkbox"
                checked={withLunch}
                onChange={(e) => setWithLunch(e.target.checked)}
              />
              <span>{t("splitterIncludeLunch")}</span>
            </label>
          </div>

          <div className="splitter-result-box">
            <div>
              <span>{t("splitterTotal")}</span>
              <strong>{formatAmount(totalKzt)}</strong>
            </div>
            <div>
              <span>{t("splitterPerPerson")}</span>
              <strong className="accent-price">{formatAmount(perPersonKzt)}</strong>
            </div>
          </div>

          <button
            type="button"
            className="button secondary full-width"
            onClick={copyBreakdown}
          >
            <Copy size={16} /> {t("splitterCopy")}
          </button>
        </div>
      </div>
    </section>
  );
}
