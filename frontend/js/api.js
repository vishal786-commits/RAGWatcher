// Thin fetch wrapper around the RAGWatcher API. No dependencies.
const API_BASE = "/api";

async function request(path, { method = "GET", body, base = API_BASE } = {}) {
  const opts = { method, headers: {} };
  if (body !== undefined) {
    opts.headers["Content-Type"] = "application/json";
    opts.body = JSON.stringify(body);
  }
  const res = await fetch(`${base}${path}`, opts);
  const text = await res.text();
  let data = null;
  try {
    data = text ? JSON.parse(text) : null;
  } catch {
    data = text;
  }
  if (!res.ok) {
    const message =
      (data && data.error && data.error.message) || `Request failed (${res.status})`;
    const err = new Error(message);
    err.status = res.status;
    err.data = data;
    throw err;
  }
  return data;
}

const api = {
  health: () => request("/health", { base: "" }),
  chat: (question, evaluate = false) =>
    request("/chat", { method: "POST", body: { question, evaluate } }),
  search: (query, top_k = 5) =>
    request("/search", { method: "POST", body: { query, top_k } }),
  listDocuments: () => request("/documents"),
  evaluationMetrics: () => request("/evaluation/metrics"),
  monitoringSnapshot: () => request("/monitoring/snapshot"),
  analyticsSummary: () => request("/analytics/summary"),
  benchmarkDatasets: () => request("/benchmark/datasets"),
  experiments: () => request("/experiments"),
};

window.api = api;
