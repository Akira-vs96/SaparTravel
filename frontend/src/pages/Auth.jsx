import React, { useEffect, useRef, useState } from "react";
import { ArrowRight, Compass } from "lucide-react";
import { Link, Navigate, useSearchParams } from "react-router-dom";
import { api } from "../api";
import { useApp } from "../context";
import { FormError, Photo } from "../components/common";
import PasswordField from "../components/PasswordField";

export default function Auth({ register = false }) {
  const { t, authenticated, user, theme } = useApp();
  const [params] = useSearchParams();
  const rawNext = params.get("next") || "/account";
  const next =
    rawNext.startsWith("/") &&
    !rawNext.startsWith("//") &&
    !rawNext.includes("\\")
      ? rawNext
      : "/account";
  const [form, setForm] = useState({ name: "", email: "", password: "" });
  const [error, setError] = useState(null);
  const [busy, setBusy] = useState(false);
  const [providers, setProviders] = useState({
    google_enabled: false,
    google_client_id: "",
  });
  const googleBtnRef = useRef(null);

  const change = (key) => (event) =>
    setForm({ ...form, [key]: event.target.value });

  useEffect(() => {
    let active = true;
    api("/auth/providers")
      .then((data) => {
        if (active && data) setProviders(data);
      })
      .catch(() => {});
    return () => {
      active = false;
    };
  }, []);

  useEffect(() => {
    if (!providers.google_enabled || !providers.google_client_id) return;
    let cancelled = false;

    const handleCredential = async (response) => {
      if (!response?.credential || cancelled) return;
      setBusy(true);
      setError(null);
      try {
        const data = await api("/auth/google", {
          method: "POST",
          body: { credential: response.credential },
        });
        authenticated(data);
      } catch (err) {
        setError(err);
      } finally {
        if (!cancelled) setBusy(false);
      }
    };

    const renderButton = () => {
      if (cancelled || !window.google?.accounts?.id || !googleBtnRef.current)
        return;
      googleBtnRef.current.innerHTML = "";
      window.google.accounts.id.initialize({
        client_id: providers.google_client_id,
        callback: handleCredential,
      });
      window.google.accounts.id.renderButton(googleBtnRef.current, {
        theme: theme === "dark" ? "filled_black" : "outline",
        size: "large",
        shape: "pill",
        width: 340,
        text: register ? "signup_with" : "signin_with",
      });
    };

    if (window.google?.accounts?.id) {
      renderButton();
    } else {
      const existing = document.querySelector(
        'script[src="https://accounts.google.com/gsi/client"]',
      );
      if (existing) {
        existing.addEventListener("load", renderButton, { once: true });
      } else {
        const script = document.createElement("script");
        script.src = "https://accounts.google.com/gsi/client";
        script.async = true;
        script.defer = true;
        script.onload = renderButton;
        document.head.appendChild(script);
      }
    }

    return () => {
      cancelled = true;
    };
  }, [providers.google_enabled, providers.google_client_id, register, theme]);

  if (user) return <Navigate to={next} replace />;

  const submit = async (event) => {
    event.preventDefault();
    setBusy(true);
    setError(null);
    try {
      const data = await api(`/auth/${register ? "register" : "login"}`, {
        method: "POST",
        body: register ? form : { email: form.email, password: form.password },
      });
      authenticated(data);
    } catch (error) {
      setError(error);
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="auth-page">
      <div className="auth-image">
        <Photo
          src="https://images.unsplash.com/photo-1519681393784-d120267933ba?auto=format&fit=crop&w=1200&q=85"
          alt=""
        />
        <div>
          <Compass size={36} />
          <h2>{t("tagline")}</h2>
          <p>{t("authText")}</p>
        </div>
      </div>
      <div className="auth-form-container">
        <p className="eyebrow">SAPARTRAVEL</p>
        <h1>{t(register ? "registerTitle" : "welcomeBack")}</h1>
        <p className="intro-text">{t("authText")}</p>
        <form className="stack-form" onSubmit={submit}>
          {register && (
            <label>
              {t("name")}
              <input
                value={form.name}
                onChange={change("name")}
                required
                minLength="2"
                maxLength="120"
                autoComplete="name"
              />
            </label>
          )}
          <label>
            {t("email")}
            <input
              type="email"
              required
              value={form.email}
              onChange={change("email")}
              autoComplete="email"
            />
          </label>
          <PasswordField
            label={t("password")}
            required
            minLength={register ? 10 : 1}
            maxLength="128"
            value={form.password}
            onChange={change("password")}
            autoComplete={register ? "new-password" : "current-password"}
            hint={register ? t("passwordHint") : null}
          />
          <FormError error={error} />
          {!register && (
            <Link className="text-link forgot-link" to="/forgot-password">
              {t("forgotPassword")}
            </Link>
          )}
          <button disabled={busy} className="button primary full-width">
            {t(busy ? "sending" : register ? "register" : "login")}
            <ArrowRight size={17} />
          </button>
        </form>

        <div className="auth-divider">
          <span>{t("authOr")}</span>
        </div>

        <div className="google-auth-box">
          {providers.google_enabled ? (
            <div ref={googleBtnRef} className="google-gsi-slot" />
          ) : (
            <div className="google-setup-hint">
              <button
                type="button"
                className="button secondary full-width google-placeholder-btn"
                disabled
              >
                <GoogleMark />
                <span>{t("googleContinue")}</span>
              </button>
              <small>{t("googleSetupNote")}</small>
            </div>
          )}
        </div>

        <p className="auth-switch">
          {t(register ? "haveAccount" : "noAccount")}{" "}
          <Link
            to={`${register ? "/login" : "/register"}?next=${encodeURIComponent(next)}`}
          >
            {t(register ? "login" : "register")}
          </Link>
        </p>
      </div>
    </div>
  );
}

function GoogleMark() {
  return (
    <svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true">
      <path
        fill="#4285F4"
        d="M23.5 12.3c0-.8-.1-1.6-.2-2.3H12v4.5h6.5c-.3 1.5-1.1 2.7-2.4 3.6v3h3.9c2.3-2.1 3.5-5.2 3.5-8.8z"
      />
      <path
        fill="#34A853"
        d="M12 24c3.2 0 6-1.1 8-2.9l-3.9-3c-1.1.7-2.5 1.2-4.1 1.2-3.1 0-5.8-2.1-6.8-5H1.2v3.1C3.2 21.3 7.3 24 12 24z"
      />
      <path
        fill="#FBBC05"
        d="M5.2 14.3c-.2-.7-.4-1.5-.4-2.3s.1-1.6.4-2.3V6.6H1.2C.4 8.2 0 10.1 0 12s.4 3.8 1.2 5.4l4-3.1z"
      />
      <path
        fill="#EA4335"
        d="M12 4.8c1.8 0 3.4.6 4.6 1.8l3.5-3.5C18 1.1 15.2 0 12 0 7.3 0 3.2 2.7 1.2 6.6l4 3.1c1-2.9 3.7-4.9 6.8-4.9z"
      />
    </svg>
  );
}
