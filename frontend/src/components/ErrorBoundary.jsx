import React from "react";
import { AlertTriangle, RotateCw, Compass } from "lucide-react";
import { translate } from "../i18n";

function currentLang() {
  try {
    const stored = localStorage.getItem("sapar-language");
    if (stored === "kk" || stored === "en" || stored === "ru") return stored;
  } catch {
    /* Storage may be disabled. */
  }
  return "ru";
}

export default class ErrorBoundary extends React.Component {
  constructor(props) {
    super(props);
    this.state = { hasError: false };
  }

  static getDerivedStateFromError() {
    return { hasError: true };
  }

  componentDidCatch(error) {
    console.error("Unhandled UI error:", error);
  }

  render() {
    if (!this.state.hasError) return this.props.children;
    const lang = currentLang();
    return (
      <div className="page-container">
        <section className="error-boundary-panel" role="alert">
          <div className="error-boundary-icon" aria-hidden="true">
            <AlertTriangle size={34} />
          </div>
          <h1>{translate(lang, "unexpectedErrorTitle")}</h1>
          <p>{translate(lang, "unexpectedErrorText")}</p>
          <div className="button-row">
            <button
              type="button"
              className="button primary"
              onClick={() => window.location.reload()}
            >
              <RotateCw size={16} />
              {translate(lang, "reloadPage")}
            </button>
            <a href="/" className="button secondary">
              <Compass size={16} />
              {translate(lang, "backHome")}
            </a>
          </div>
        </section>
      </div>
    );
  }
}
