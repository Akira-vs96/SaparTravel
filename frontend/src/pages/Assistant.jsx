import React, { useEffect, useRef, useState } from "react";
import { LoaderCircle, RotateCcw, Send, Sparkles } from "lucide-react";
import { api } from "../api";
import { useApp } from "../context";
import TourCard from "../components/TourCard";
import MountainTerrain3D from "../components/MountainTerrain3D";

const suggestions = [
  "assistantPromptKz",
  "assistantPromptBudget",
  "assistantPromptNature",
  "assistantPromptBeach",
];

export default function Assistant() {
  const { lang, t, errorText } = useApp();
  const [messages, setMessages] = useState([
    { id: "welcome", role: "assistant", welcome: true },
  ]);
  const [draft, setDraft] = useState("");
  const [busy, setBusy] = useState(false);
  const bottomRef = useRef(null);
  const inputRef = useRef(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth", block: "end" });
  }, [messages, busy]);

  const reset = () => {
    setMessages([{ id: "welcome", role: "assistant", welcome: true }]);
    setDraft("");
    inputRef.current?.focus();
  };

  const filterSummary = (filters = {}) => {
    const values = [];
    const locale = lang === "en" ? "en-US" : lang === "kk" ? "kk-KZ" : "ru-KZ";
    const amount = new Intl.NumberFormat(locale).format(filters.budget || 0);
    if (filters.budget) values.push(`${t("assistantFilterBudget")}: ${amount} ₸`);
    if (filters.category) values.push(`${t("assistantFilterCategory")}: ${t(filters.category)}`);
    if (filters.duration_max) values.push(`${t("assistantFilterDuration")}: ${filters.duration_max}`);
    if (filters.travelers) values.push(`${t("assistantFilterTravelers")}: ${filters.travelers}`);
    if (filters.destination_slug) {
      const destination = filters.destination_slug
        .split("-")
        .map((word) => (word === "usa" ? "USA" : word))
        .join(" ");
      values.push(`${t("assistantFilterDestination")}: ${destination}`);
    }
    if (filters.date_from || filters.date_to) {
      values.push(`${t("assistantFilterDates")}: ${filters.date_from || "…"} — ${filters.date_to || "…"}`);
    }
    return values;
  };

  const send = async (value = draft) => {
    const content = value.trim();
    if (!content || busy) return;
    const userMessage = {
      id: `${Date.now()}-user`,
      role: "user",
      content,
    };
    const history = [
      ...messages
        .filter((message) => !message.welcome)
        .map(({ role, content: text }) => ({ role, content: text })),
      { role: "user", content },
    ].slice(-10);
    while (history[0]?.role === "assistant") history.shift();
    const currentFilters = [...messages]
      .reverse()
      .find(
        (message) =>
          message.role === "assistant" && !message.welcome && message.filters,
      )?.filters;
    setMessages((current) => [...current, userMessage]);
    setDraft("");
    setBusy(true);
    try {
      const data = await api("/travel-assistant/chat", {
        method: "POST",
        body: { lang, messages: history, current_filters: currentFilters || null },
      });
      setMessages((current) => [
        ...current,
        {
          id: `${Date.now()}-assistant`,
          role: "assistant",
          content: data.reply,
          items: data.items || [],
          search: Boolean(data.search),
          filters: data.filters || {},
        },
      ]);
    } catch (error) {
      setMessages((current) => [
        ...current,
        {
          id: `${Date.now()}-assistant-error`,
          role: "assistant",
          content: error.status ? error.message : errorText(error),
          error: true,
        },
      ]);
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="page-container assistant-page">
      <section className="assistant-hero-3d">
        <MountainTerrain3D className="assistant-hero-terrain" />
        <div className="assistant-hero-copy">
          <p className="eyebrow ai-3d-eyebrow">
            <Sparkles size={14} /> SAPAR / GEMINI API
          </p>
          <h1>{t("assistantTitle")}</h1>
          <p>{t("assistantIntro")}</p>
        </div>
      </section>

      <p className="assistant-disclosure">{t("assistantPrivacy")}</p>

      <section className="surface assistant-panel" aria-label={t("assistantTitle")}>
        <div className="assistant-panel-heading">
          <div className="assistant-identity">
            <span className="assistant-mark">
              <Sparkles size={19} />
            </span>
            <div>
              <strong>{t("assistantNav")}</strong>
              <small>Google Gemini API · SaparTravel</small>
            </div>
          </div>
          <button
            className="button secondary small"
            type="button"
            onClick={reset}
            disabled={busy}
          >
            <RotateCcw size={15} /> {t("assistantNewChat")}
          </button>
        </div>

        <div
          className="assistant-messages"
          aria-live="polite"
          aria-relevant="additions text"
        >
          {messages.map((message) => (
            <div className={`assistant-turn ${message.role}`} key={message.id}>
              {message.welcome ? (
                <div className="assistant-bubble">{t("assistantWelcome")}</div>
              ) : (
                <>
                  <div
                    className={`assistant-bubble${message.error ? " is-error" : ""}`}
                  >
                    {message.content}
                  </div>
                  {!message.error &&
                    message.filters &&
                    (() => {
                      const summary = filterSummary(message.filters);
                      return (
                        <div className="assistant-applied-filters">
                          <strong>{t("assistantAppliedFiltersTitle")}</strong>
                          {summary.length ? (
                            <ul>
                              {summary.map((value) => (
                                <li key={value}>{value}</li>
                              ))}
                            </ul>
                          ) : (
                            <p>{t("assistantNoFilters")}</p>
                          )}
                          <small>{t("assistantAppliedFiltersHint")}</small>
                        </div>
                      );
                    })()}
                  {message.items?.length > 0 && (
                    <div className="assistant-results">
                      <h2>{t("assistantToursFound")}</h2>
                      <div className="tour-grid">
                        {message.items.map((tour) => (
                          <TourCard key={tour.id} tour={tour} />
                        ))}
                      </div>
                    </div>
                  )}
                  {message.search && message.items?.length === 0 && (
                    <p className="assistant-no-matches">
                      {t("assistantNoMatches")}
                    </p>
                  )}
                </>
              )}
            </div>
          ))}
          {busy && (
            <div className="assistant-turn assistant">
              <div className="assistant-bubble assistant-loading">
                <LoaderCircle size={17} className="spin" />{" "}
                {t("assistantThinking")}
              </div>
            </div>
          )}
          <div ref={bottomRef} />
        </div>

        {messages.length === 1 && (
          <div className="assistant-suggestions">
            {suggestions.map((key) => (
              <button
                type="button"
                key={key}
                className="assistant-chip"
                onClick={() => send(t(key))}
                disabled={busy}
              >
                {t(key)}
              </button>
            ))}
          </div>
        )}

        <form
          className="assistant-composer"
          onSubmit={(event) => {
            event.preventDefault();
            send();
          }}
        >
          <input
            ref={inputRef}
            aria-label={t("assistantInputLabel")}
            placeholder={t("assistantPlaceholder")}
            value={draft}
            onChange={(event) => setDraft(event.target.value)}
            maxLength={400}
            disabled={busy}
          />
          <button
            className="button primary"
            type="submit"
            disabled={busy || !draft.trim()}
          >
            <Send size={17} /> {t("assistantSend")}
          </button>
        </form>
      </section>
    </div>
  );
}
