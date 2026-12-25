const API_URL = (import.meta.env.VITE_API_URL || "/api/v1").replace(/\/$/, "");
export async function download(path, token, filename) {
  let response;
  try {
    response = await fetch(`${API_URL}${path}`, {
      headers: { Authorization: `Bearer ${token}` },
    });
  } catch {
    const error = new Error("network");
    error.code = "network";
    throw error;
  }
  if (!response.ok) {
    const error = new Error(`HTTP ${response.status}`);
    error.status = response.status;
    if (response.status === 401 && token)
      window.dispatchEvent(
        new CustomEvent("sapar:unauthorized", { detail: { token } }),
      );
    throw error;
  }
  const blob = await response.blob();
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = filename;
  document.body.append(link);
  link.click();
  link.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}

const slowRequests = new Set();
const RETRY_STATUSES = new Set([502, 503, 504]);
const RETRY_DELAYS_MS = [1500, 3000];
let requestSeq = 0;

function emitWaking() {
  if (typeof window === "undefined") return;
  window.dispatchEvent(
    new CustomEvent("sapar:server-waking", {
      detail: { waking: slowRequests.size > 0 },
    }),
  );
}

function waitAbortable(ms, signal) {
  return new Promise((resolve, reject) => {
    if (signal?.aborted) {
      reject(signal.reason || new DOMException("Aborted", "AbortError"));
      return;
    }
    const timer = setTimeout(() => {
      signal?.removeEventListener("abort", onAbort);
      resolve();
    }, ms);
    const onAbort = () => {
      clearTimeout(timer);
      reject(signal.reason || new DOMException("Aborted", "AbortError"));
    };
    signal?.addEventListener("abort", onAbort, { once: true });
  });
}

export async function api(path, { token, body, headers, ...options } = {}) {
  const reqId = ++requestSeq;
  const isIdempotentGet =
    !options.method || options.method.toUpperCase() === "GET";
  const wakingTimer = setTimeout(() => {
    slowRequests.add(reqId);
    emitWaking();
  }, 2500);

  let response;
  try {
    const fetchOptions = {
      ...options,
      headers: {
        ...(body !== undefined ? { "Content-Type": "application/json" } : {}),
        ...(token ? { Authorization: `Bearer ${token}` } : {}),
        ...headers,
      },
      ...(body !== undefined ? { body: JSON.stringify(body) } : {}),
    };

    const maxRetries = isIdempotentGet ? RETRY_DELAYS_MS.length : 0;
    for (let attempt = 0; attempt <= maxRetries; attempt++) {
      try {
        response = await fetch(`${API_URL}${path}`, fetchOptions);
      } catch (error) {
        if (error.name === "AbortError") throw error;
        const networkError = new Error("network");
        networkError.code = "network";
        throw networkError;
      }
      if (RETRY_STATUSES.has(response.status) && attempt < maxRetries) {
        slowRequests.add(reqId);
        emitWaking();
        await waitAbortable(RETRY_DELAYS_MS[attempt], options.signal);
        continue;
      }
      break;
    }

    const data =
      response.status === 204 ? null : await response.json().catch(() => null);
    if (!response.ok) {
      const detail = data?.detail;
      const message = Array.isArray(detail)
        ? detail
            .map((item) => `${item.loc?.slice(1).join(".") || ""}: ${item.msg}`)
            .join("; ")
        : typeof detail === "string"
          ? detail
          : `HTTP ${response.status}`;
      const error = new Error(message);
      error.status = response.status;
      if (RETRY_STATUSES.has(response.status)) error.code = "server_waking";
      error.fields = data?.errors || (Array.isArray(detail) ? detail : []);
      error.errors = error.fields;
      if (response.status === 401 && token) {
        window.dispatchEvent(
          new CustomEvent("sapar:unauthorized", { detail: { token } }),
        );
      }
      throw error;
    }
    if (response.status !== 204 && data === null) {
      const error = new Error("invalidResponse");
      error.code = "invalid_response";
      throw error;
    }
    return data;
  } finally {
    clearTimeout(wakingTimer);
    if (slowRequests.delete(reqId)) emitWaking();
  }
}

export function queryString(values) {
  const query = new URLSearchParams();
  Object.entries(values).forEach(([key, value]) => {
    if (value !== "" && value !== undefined && value !== null)
      query.set(key, value);
  });
  return query.toString();
}
