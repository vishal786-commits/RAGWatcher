// Renders the shared sidebar + topbar so pages stay DRY.
const NAV = [
  { key: "home", label: "Home", href: "index.html" },
  { key: "chat", label: "Chat", href: "chat.html" },
  { key: "upload", label: "Upload", href: "upload.html" },
  { key: "analytics", label: "Analytics", href: "analytics.html" },
  { key: "evaluation", label: "Evaluation", href: "evaluation.html" },
  { key: "benchmark", label: "Benchmark", href: "benchmark.html" },
  { key: "experiments", label: "Experiments", href: "experiments.html" },
  { key: "monitoring", label: "Monitoring", href: "monitoring.html" },
];

function renderLayout(activeKey, title) {
  const nav = NAV.map(
    (n) =>
      `<a href="${n.href}" class="${n.key === activeKey ? "active" : ""}">${n.label}</a>`
  ).join("");

  const root = document.getElementById("app");
  const content = root.innerHTML;
  root.innerHTML = `
    <aside class="sidebar">
      <div class="brand">
        <div class="logo"></div>
        <div>
          <div class="name">RAGWatcher</div>
          <div class="tag">Knowledge Retrieval Platform</div>
        </div>
      </div>
      <nav class="nav">${nav}</nav>
    </aside>
    <div class="main">
      <div class="topbar">
        <h1>${title}</h1>
        <span id="health-badge" class="badge">checking…</span>
      </div>
      <div class="content">${content}</div>
    </div>`;

  // Live health indicator in the top bar.
  window.api
    .health()
    .then((h) => {
      const b = document.getElementById("health-badge");
      b.textContent = `${h.status} · v${h.version} · ${h.environment}`;
      b.classList.add("ok");
    })
    .catch(() => {
      const b = document.getElementById("health-badge");
      b.textContent = "offline";
    });
}

window.renderLayout = renderLayout;
