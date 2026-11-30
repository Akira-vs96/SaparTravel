import React from "react";
import { useApp } from "../context";
import { priceBreakdown } from "../i18n";

export default function PriceDisplay({ amount, lang, className = "", note }) {
  const ctx = useApp();
  const displayCurrency = ctx?.displayCurrency || "KZT";
  const price = priceBreakdown(amount, lang);

  if (displayCurrency === "USD") {
    return (
      <span className={`price-display ${className}`} title={note}>
        <strong>{price.usd}</strong>
        <small>{price.primary}</small>
      </span>
    );
  }
  if (displayCurrency === "EUR") {
    return (
      <span className={`price-display ${className}`} title={note}>
        <strong>{price.eur}</strong>
        <small>{price.primary}</small>
      </span>
    );
  }
  return (
    <span className={`price-display ${className}`} title={note}>
      <strong>{price.primary}</strong>
      <small>
        ≈ {price.usd} · {price.eur}
      </small>
    </span>
  );
}
