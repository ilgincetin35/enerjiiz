// Ortak menü ve sayfa yetkisi. Yetki kuralları README 14.2'deki matristen gelir;
// asıl denetim sunucudadır, buradaki kontrol yalnızca kullanıcıyı doğru sayfaya yönlendirir.
(function () {
  if (!Session.token) { location.replace("index.html"); return; }
  const ALL = ["ADMIN", "ENGINEER", "EXECUTIVE"];
  const pages = [
    ["dashboard.html", "Genel bakış", ALL],
    ["anomaly-list.html", "Anomaliler", ALL],
    ["buildings.html", "Binalar ve sayaçlar", ALL],
    ["invoices.html", "Faturalar", ["ADMIN", "ENGINEER"]],
    null,
    ["upload.html", "Toplu fatura yükleme", ["ADMIN"]],
    ["manual-entry.html", "Fatura girişi", ["ADMIN"]],
    ["users.html", "Kullanıcılar", ["ADMIN"]]
  ];
  const icons = {
    "dashboard.html": '<path d="M3 13h7V3H3zM14 21h7V11h-7zM14 3v4h7V3zM3 17v4h7v-4z"/>',
    "anomaly-list.html": '<path d="M12 4 2.5 20h19zM12 10v4M12 17v.1"/>',
    "buildings.html": '<path d="M5 21V4h9v17M14 9h5v12M3 21h18M8 8h3M8 12h3M8 16h3"/>',
    "invoices.html": '<path d="M6 3h12v18l-3-2-3 2-3-2-3 2zM9 8h6M9 12h6"/>',
    "upload.html": '<path d="M12 16V4M7 9l5-5 5 5M4 16v4h16v-4"/>',
    "manual-entry.html": '<path d="M4 20h4L19 9l-4-4L4 16zM13 7l4 4"/>',
    "users.html": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c0-3.6 2.9-6 6.5-6s6.500 2.400 6.500 6M16 5a3.500 3.500 0 0 1 0 6.500M18 14.500c2 .8 3.500 2.700 3.500 5.500"/>'
  };
  const current = location.pathname.split("/").pop() || "dashboard.html";
  const page = pages.find(p => p && p[0] === current);
  if (page && !page[2].includes(Session.role)) {
    location.replace(Session.role === "ENGINEER" ? "anomaly-list.html" : "dashboard.html");
    return;
  }

  document.addEventListener("DOMContentLoaded", async () => {
    const side = $("appSidebar");
    side.className = "side";
    side.innerHTML = `
      <div class="side-top">
        <a href="dashboard.html"><img src="assets/logo-dark.png" alt="Enerjiİz"></a>
        <button type="button" class="side-toggle" aria-expanded="false">Menü</button>
      </div>
      <div class="side-body">
        <nav aria-label="Ana menü">${pages.map(p => !p
          ? (Session.role === "ADMIN" ? "<hr>" : "")
          : p[2].includes(Session.role)
            ? `<a href="${p[0]}" ${p[0] === current ? 'aria-current="page"' : ""}><svg viewBox="0 0 24 24" aria-hidden="true">${icons[p[0]]}</svg><span>${p[1]}</span>${p[0] === "anomaly-list.html" ? '<b id="openCount" title="Açık uyarı sayısı (tüm dönemler)"></b>' : ""}</a>`
            : "").join("")}</nav>
        <div class="side-user"><strong>${esc(Session.name)}</strong><span>${ROLE_LABELS[Session.role] || ""}</span>
          <button type="button" id="logoutBtn">Çıkış yap</button></div>
      </div>`;
    const toggle = side.querySelector(".side-toggle");
    toggle.onclick = () => toggle.setAttribute("aria-expanded", side.classList.toggle("open"));
    $("logoutBtn").onclick = () => Session.end();
    document.querySelectorAll("[data-admin]").forEach(el => { el.hidden = Session.role !== "ADMIN"; });
    try {
      const overview = await api("/kpi/overview");
      $("openCount").textContent = overview.open_anomalies_count || "";
    } catch (e) { /* sayı gösterilmez */ }
  });
})();
