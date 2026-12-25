import React, { Suspense, lazy } from "react";
import { createRoot } from "react-dom/client";
import { BrowserRouter, Link, Route, Routes } from "react-router-dom";
import { ArrowRight, Compass } from "lucide-react";
import { AppProvider, useApp } from "./context";
import Layout from "./components/Layout";
import ErrorBoundary from "./components/ErrorBoundary";
import { Loading, PageHeading, Protected } from "./components/common";
import Home from "./pages/Home";
import "./styles.css";
import "./nomad-theme.css";

const Catalog = lazy(() => import("./pages/Catalog"));
const Trip = lazy(() => import("./pages/Trip"));
const Auth = lazy(() => import("./pages/Auth"));
const Bookings = lazy(() =>
  import("./pages/Account").then((m) => ({ default: m.Bookings })),
);
const Favorites = lazy(() =>
  import("./pages/Account").then((m) => ({ default: m.Favorites })),
);
const Profile = lazy(() =>
  import("./pages/Account").then((m) => ({ default: m.Profile })),
);
const Manage = lazy(() => import("./pages/Manage"));
const Checkout = lazy(() => import("./pages/Checkout"));
const BookingDetail = lazy(() => import("./pages/BookingDetail"));
const Compare = lazy(() =>
  import("./pages/TravelTools").then((m) => ({ default: m.Compare })),
);
const Notifications = lazy(() =>
  import("./pages/TravelTools").then((m) => ({ default: m.Notifications })),
);
const SavedSearches = lazy(() =>
  import("./pages/TravelTools").then((m) => ({ default: m.SavedSearches })),
);
const Support = lazy(() => import("./pages/Support"));
const SupportDetail = lazy(() =>
  import("./pages/Support").then((m) => ({ default: m.SupportDetail })),
);
const Password = lazy(() => import("./pages/Password"));
const Recommendations = lazy(() => import("./pages/Recommendations"));
const Assistant = lazy(() => import("./pages/Assistant"));
const ExpeditionPlanner = lazy(() => import("./pages/ExpeditionPlanner"));

function About() {
  const { t } = useApp();
  return (
    <div className="page-container prose-page">
      <PageHeading eyebrow="SAPARTRAVEL" title={t("aboutTitle")} />
      <p>{t("aboutText")}</p>
      <div className="info-note">
        <p>{t("aboutHonest")}</p>
        <p>{t("aboutPrivacy")}</p>
      </div>
      <h2>{t("howTitle")}</h2>
      {[1, 2, 3].map((step) => (
        <section key={step}>
          <h3>
            0{step} · {t(`step${step}`)}
          </h3>
          <p>{t(`step${step}Text`)}</p>
        </section>
      ))}
    </div>
  );
}
function Privacy() {
  const { t } = useApp();
  return (
    <div className="page-container prose-page">
      <PageHeading eyebrow="SAPARTRAVEL" title={t("privacyTitle")} />
      <p>{t("privacyIntro")}</p>
      <section>
        <h2>{t("privacyCollectedTitle")}</h2>
        <p>{t("privacyCollectedText")}</p>
      </section>
      <section>
        <h2>{t("privacyUseTitle")}</h2>
        <p>{t("privacyUseText")}</p>
      </section>
      <section>
        <h2>{t("privacyRetentionTitle")}</h2>
        <p>{t("privacyRetentionText")}</p>
      </section>
      <section>
        <h2>{t("privacyDemoTitle")}</h2>
        <p>{t("privacyDemoText")}</p>
      </section>
      <div className="info-note">
        <p>{t("privacyDisclaimer")}</p>
      </div>
    </div>
  );
}
function NotFound() {
  const { t } = useApp();
  return (
    <div className="page-container">
      <section className="not-found-panel">
        <div className="not-found-code" aria-hidden="true">
          404
        </div>
        <h1>{t("notFound")}</h1>
        <p>{t("notFoundText")}</p>
        <div className="button-row">
          <Link to="/explore" className="button primary">
            {t("findTrip")} <ArrowRight size={17} />
          </Link>
          <Link to="/" className="button secondary">
            <Compass size={17} />
            {t("backHome")}
          </Link>
        </div>
      </section>
    </div>
  );
}
function App() {
  return (
    <AppProvider>
      <BrowserRouter>
        <ErrorBoundary>
          <Suspense fallback={<Loading />}>
            <Routes>
          <Route element={<Layout />}>
            <Route index element={<Home />} />
            <Route path="explore" element={<Catalog />} />
            <Route path="planner" element={<ExpeditionPlanner />} />
            <Route path="recommendations" element={<Recommendations />} />
            <Route path="assistant" element={<Assistant />} />
            <Route path="trips/:slug" element={<Trip />} />
            <Route path="login" element={<Auth key="login" />} />
            <Route path="register" element={<Auth key="register" register />} />
            <Route path="reset-password" element={<Password />} />
            <Route path="forgot-password" element={<Password />} />
            <Route path="compare" element={<Compare />} />
            <Route
              path="checkout/:slug"
              element={
                <Protected>
                  <Checkout />
                </Protected>
              }
            />
            <Route
              path="bookings/:id"
              element={
                <Protected>
                  <BookingDetail />
                </Protected>
              }
            />
            <Route
              path="manage/bookings/:id"
              element={
                <Protected roles={["vendor", "admin"]}>
                  <BookingDetail management />
                </Protected>
              }
            />
            <Route
              path="notifications"
              element={
                <Protected>
                  <Notifications />
                </Protected>
              }
            />
            <Route
              path="saved-searches"
              element={
                <Protected>
                  <SavedSearches />
                </Protected>
              }
            />
            <Route
              path="support"
              element={
                <Protected>
                  <Support />
                </Protected>
              }
            />
            <Route
              path="support/:id"
              element={
                <Protected>
                  <SupportDetail />
                </Protected>
              }
            />
            <Route
              path="account"
              element={
                <Protected>
                  <Profile />
                </Protected>
              }
            />
            <Route
              path="favorites"
              element={
                <Protected>
                  <Favorites />
                </Protected>
              }
            />
            <Route
              path="bookings"
              element={
                <Protected>
                  <Bookings />
                </Protected>
              }
            />
            <Route
              path="manage"
              element={
                <Protected roles={["vendor", "admin"]}>
                  <Manage />
                </Protected>
              }
            />
            <Route path="about" element={<About />} />
            <Route path="privacy" element={<Privacy />} />
            <Route path="*" element={<NotFound />} />
          </Route>
            </Routes>
          </Suspense>
        </ErrorBoundary>
      </BrowserRouter>
    </AppProvider>
  );
}
const root = import.meta.hot?.data.root || createRoot(document.getElementById("root"));
if (import.meta.hot) import.meta.hot.data.root = root;
root.render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
);
