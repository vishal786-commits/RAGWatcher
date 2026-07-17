// Shared helpers for the dashboard-style pages (analytics, monitoring, etc.).
function statCard(label, value) {
  return `<div class="card"><h3>${label}</h3><div class="stat">${value}</div></div>`;
}

function renderStats(containerId, entries) {
  const el = document.getElementById(containerId);
  el.innerHTML = entries.map(([label, value]) => statCard(label, value)).join("");
}

function fmt(n, digits = 2) {
  if (n === null || n === undefined) return "—";
  return typeof n === "number" ? n.toFixed(digits) : n;
}

async function loadMonitoring() {
  try {
    const s = await window.api.monitoringSnapshot();
    renderStats("stats", [
      ["Total requests", s.total_requests ?? 0],
      ["Avg latency (ms)", fmt(s.average_latency_ms)],
      ["Avg cost (USD)", fmt(s.average_cost_usd, 4)],
      ["Avg faithfulness", fmt(s.average_faithfulness)],
      ["Avg context precision", fmt(s.average_context_precision)],
      ["Avg answer relevance", fmt(s.average_answer_relevance)],
      ["Error rate", fmt(s.error_rate)],
    ]);
  } catch (err) {
    document.getElementById("stats").innerHTML = `<div class="notice">${err.message}</div>`;
  }
}

async function loadAnalytics() {
  try {
    const s = await window.api.analyticsSummary();
    renderStats("stats", [
      ["Total queries", s.total_queries ?? 0],
      ["Total documents", s.total_documents ?? 0],
      ["Unique questions", s.unique_questions ?? 0],
      ["Avg latency (ms)", fmt(s.average_latency_ms)],
      ["Avg cost (USD)", fmt(s.average_cost_usd, 4)],
    ]);
  } catch (err) {
    document.getElementById("stats").innerHTML = `<div class="notice">${err.message}</div>`;
  }
}

async function loadEvaluationMetrics() {
  try {
    const metrics = await window.api.evaluationMetrics();
    const el = document.getElementById("metrics");
    el.innerHTML = metrics
      .map((m) => `<span class="badge" style="margin:3px">${m}</span>`)
      .join("");
  } catch (err) {
    document.getElementById("metrics").innerHTML = `<div class="notice">${err.message}</div>`;
  }
}

async function loadExperiments() {
  try {
    const rows = await window.api.experiments();
    const body = document.getElementById("exp-body");
    if (!rows.length) {
      body.innerHTML = `<tr><td colspan="3" class="subtle">No experiments recorded yet.</td></tr>`;
      return;
    }
    body.innerHTML = rows
      .map((r) => `<tr><td>${r.name}</td><td>${r.status}</td><td><code>${r.id}</code></td></tr>`)
      .join("");
  } catch (err) {
    document.getElementById("exp-body").innerHTML =
      `<tr><td colspan="3"><div class="notice">${err.message}</div></td></tr>`;
  }
}

async function loadBenchmarks() {
  try {
    const datasets = await window.api.benchmarkDatasets();
    const el = document.getElementById("datasets");
    el.innerHTML = datasets.length
      ? datasets.map((d) => `<span class="badge" style="margin:3px">${d}</span>`).join("")
      : `<div class="subtle">No benchmark datasets registered yet.</div>`;
  } catch (err) {
    document.getElementById("datasets").innerHTML = `<div class="notice">${err.message}</div>`;
  }
}

window.dashboard = {
  loadMonitoring,
  loadAnalytics,
  loadEvaluationMetrics,
  loadExperiments,
  loadBenchmarks,
};
