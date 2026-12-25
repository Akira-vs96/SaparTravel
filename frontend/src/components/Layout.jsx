import React, { useEffect, useState } from "react";
import {
  ArrowUpRight,
  Compass,
  Heart,
  Menu,
  Moon,
  Sun,
  UserRound,
  X,
  GitCompareArrows,
  Bell,
  LoaderCircle,
  Sparkles,
} from "lucide-react";
import { Link, NavLink, Outlet, useLocation } from "react-router-dom";
import { useApp } from "../context";

export default function Layout() {
  const {
    user,
    lang,
    setLang,
    theme,
    toggleTheme,
    displayCurrency,
    setDisplayCurrency,
    t,
    logout,
    comparison,
    clearCompare,
    serverWaking,
  } = useApp();
  const [menuOpen, setMenuOpen] = useState(false);
  const location = useLocation();
  useEffect(() => {
    setMenuOpen(false);
    window.scrollTo({ top: 0, behavior: "instant" });
  }, [location.pathname]);

  const showFloatingCompare =
    comparison.length > 0 && location.pathname !== "/compare";

  return (
    <div className="app-shell">
      <a className="skip-link" href="#main-content">
        {t("skipContent")}
      </a>
      <header className="site-header">
        <div className="header-inner">
          <Link className="brand" to="/" aria-label="SaparTravel">
            <span className="brand-mark">
              <Compass size={22} strokeWidth={1.8} />
            </span>
            sapar<span className="brand-light">travel</span>
            <span className="brand-dot">.</span>
          </Link>
          <nav className="desktop-nav" aria-label={t("menu")}>
            <NavLink to="/explore">{t("explore")}</NavLink>
            <NavLink to="/planner">{t("plannerNav")}</NavLink>
            <NavLink to="/assistant" className="nav-ai-pill">
              <Sparkles size={14} /> {t("assistantNav")}
            </NavLink>
            <a href="/#destinations">{t("destinations")}</a>
            <NavLink to="/about">{t("about")}</NavLink>
            <NavLink to="/support">{t("support")}</NavLink>
          </nav>
          <div className="header-actions">
            <select
              className="currency-select desktop-only"
              value={displayCurrency}
              onChange={(event) => setDisplayCurrency(event.target.value)}
              aria-label="Currency"
            >
              <option value="KZT">₸ KZT</option>
              <option value="USD">$ USD</option>
              <option value="EUR">€ EUR</option>
            </select>
            <select
              className="language-select"
              value={lang}
              onChange={(event) => setLang(event.target.value)}
              aria-label="Language / Тіл / Язык"
            >
              <option value="ru">RU</option>
              <option value="kk">ҚАЗ</option>
              <option value="en">EN</option>
            </select>
            <button
              type="button"
              className="icon-button theme-toggle"
              onClick={toggleTheme}
              aria-label={t(theme === "dark" ? "themeLight" : "themeDark")}
              title={t(theme === "dark" ? "themeLight" : "themeDark")}
            >
              {theme === "dark" ? <Sun size={19} /> : <Moon size={19} />}
            </button>
            <Link
              className="icon-button desktop-only"
              to="/compare"
              aria-label={`${t("compare")} (${comparison.length})`}
            >
              <GitCompareArrows size={20} />
              {comparison.length > 0 && <sup>{comparison.length}</sup>}
            </Link>
            {user && (
              <Link
                className="icon-button desktop-only"
                to="/notifications"
                aria-label={t("notifications")}
              >
                <Bell size={20} />
              </Link>
            )}
            <Link
              className="icon-button desktop-only"
              to="/favorites"
              aria-label={t("favorites")}
            >
              <Heart size={20} />
            </Link>
            <Link
              className="button small secondary account-link"
              to={user ? "/account" : "/login"}
            >
              <UserRound size={17} />
              <span>{t(user ? "account" : "login")}</span>
            </Link>
            <button
              className="icon-button mobile-menu-button"
              onClick={() => setMenuOpen(!menuOpen)}
              aria-expanded={menuOpen}
              aria-controls="mobile-nav"
              aria-label={t(menuOpen ? "close" : "menu")}
            >
              {menuOpen ? <X size={23} /> : <Menu size={23} />}
            </button>
          </div>
        </div>
        {menuOpen && (
          <nav
            id="mobile-nav"
            className="mobile-nav"
            onClick={() => setMenuOpen(false)}
          >
            <Link to="/explore">{t("explore")}</Link>
            <Link to="/planner">{t("plannerNav")}</Link>
            <Link to="/assistant">{t("assistantNav")}</Link>
            <Link to="/favorites">{t("favorites")}</Link>
            <Link to="/bookings">{t("bookings")}</Link>
            <Link to="/compare">
              {t("compare")} ({comparison.length})
            </Link>
            <Link to="/saved-searches">{t("savedSearches")}</Link>
            <Link to="/notifications">{t("notifications")}</Link>
            <Link to="/support">{t("support")}</Link>
            <Link to="/about">{t("about")}</Link>
            {user && ["vendor", "admin"].includes(user.role) && (
              <Link to="/manage">{t("manage")}</Link>
            )}
            {user && <button onClick={logout}>{t("logout")}</button>}
          </nav>
        )}
      </header>
      {serverWaking && (
        <div
          className="server-waking-banner"
          role="status"
          aria-live="polite"
        >
          <LoaderCircle className="spin" size={16} aria-hidden="true" />
          <div>
            <strong>{t("serverWakingTitle")}</strong>
            <span>{t("serverWakingText")}</span>
          </div>
        </div>
      )}
      <main id="main-content">
        <Outlet />
      </main>
      {showFloatingCompare && (
        <aside className="floating-compare-bar" aria-label={t("compare")}>
          <div className="floating-compare-info">
            <GitCompareArrows size={18} />
            <strong>
              {t("compareBarSelected")}: {comparison.length}/3
            </strong>
            <span className="floating-compare-titles">
              {comparison.map((item) => item.title).join(" · ")}
            </span>
          </div>
          <div className="floating-compare-actions">
            <button
              type="button"
              className="button small secondary"
              onClick={clearCompare}
            >
              {t("compareBarClear")}
            </button>
            <Link to="/compare" className="button small primary">
              {t("compareBarOpen")} <ArrowUpRight size={15} />
            </Link>
          </div>
        </aside>
      )}
      <footer className="site-footer">
        <div className="footer-main">
          <div>
            <Link to="/" className="brand">
              sapar<span className="brand-light">travel</span>
              <span className="brand-dot">.</span>
            </Link>
            <p>{t("tagline")}</p>
          </div>
          <nav>
            <Link to="/explore">
              {t("explore")} <ArrowUpRight size={14} />
            </Link>
            <Link to="/planner">
              {t("plannerNav")} <ArrowUpRight size={14} />
            </Link>
            <Link to="/assistant">
              {t("assistantNav")} <ArrowUpRight size={14} />
            </Link>
            <Link to="/bookings">
              {t("bookings")} <ArrowUpRight size={14} />
            </Link>
            <Link to="/about">
              {t("about")} <ArrowUpRight size={14} />
            </Link>
            <Link to="/privacy">
              {t("privacy")} <ArrowUpRight size={14} />
            </Link>
            <Link to="/support">
              {t("support")} <ArrowUpRight size={14} />
            </Link>
          </nav>
        </div>
        <div className="footer-bottom">
          <span>© {new Date().getFullYear()} SaparTravel · Nomad Horizon</span>
          <span>{t("footerText")}</span>
          <span>
            {displayCurrency} · {lang.toUpperCase()}
          </span>
        </div>
      </footer>
    </div>
  );
}
