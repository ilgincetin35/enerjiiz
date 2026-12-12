// Ortak ayarlar, oturum ve API yardımcıları (tüm sayfalar kullanır)

// Arayüz ayrı bir geliştirme sunucusundan (3000 veya 5500) açıldıysa API 8000 portundadır, değilse aynı adrestedir.
const API_ORIGIN = ["3000", "5500"].includes(location.port) ? "http://127.0.0.1:8000" : location.origin;
const API_BASE_URL = `${API_ORIGIN}/api/v1`;

const Session = {
  save({ access_token, role, full_name }) {
    localStorage.setItem("enerjiiz_token", access_token);
    localStorage.setItem("enerjiiz_role", role);
    localStorage.setItem("enerjiiz_name", full_name);
  },
  get token() { return localStorage.getItem("enerjiiz_token"); },
  get role() { return localStorage.getItem("enerjiiz_role") || ""; },
  get name() { return localStorage.getItem("enerjiiz_name") || ""; },
  end(reason) {
    ["enerjiiz_token", "enerjiiz_role", "enerjiiz_name"].forEach(k => localStorage.removeItem(k));
    location.href = "index.html" + (reason ? `?${reason}` : "");
  }
};

// JSON isteği yapar; hata durumunda kullanıcıya gösterilebilir Türkçe mesajla Error fırlatır.
async function api(path, { method = "GET", body } = {}) {
  const headers = {};
  if (Session.token) headers.Authorization = `Bearer ${Session.token}`;
  let payload = body;
  if (body && !(body instanceof FormData) && !(body instanceof URLSearchParams)) {
    headers["Content-Type"] = "application/json";
    payload = JSON.stringify(body);
  }
  let res;
  try {
    res = await fetch(API_BASE_URL + path, { method, headers, body: payload });
  } catch (e) {
    throw new Error("Sunucuya ulaşılamıyor. Bağlantınızı kontrol edip yeniden deneyin.");
  }
  if (res.status === 401 && Session.token) {
    Session.end("expired");
    return new Promise(() => {});
  }
  if (res.status === 204) return null;
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(typeof data.detail === "string" ? data.detail : "İşlem tamamlanamadı. Lütfen yeniden deneyin.");
  return data;
}

const ROLE_LABELS = { ADMIN: "Sistem yöneticisi", ENGINEER: "Teknik sorumlu", EXECUTIVE: "Üst yönetim" };
const TYPE_LABELS = { EGITIM: "Eğitim", IDARI: "İdari", KUTUPHANE: "Kütüphane", YEMEKHANE: "Yemekhane" };
const RESOURCES = {
  ELECTRICITY: { label: "Elektrik", unit: "kWh", key: "electricity", color: "#12a08a" },
  GAS: { label: "Doğalgaz", unit: "m³", key: "gas", color: "#c98500" },
  WATER: { label: "Su", unit: "m³", key: "water", color: "#4a7fe0" }
};
const LEVELS = {
  CRITICAL: { label: "Kritik", cls: "tag-critical" },
  WARNING: { label: "Dikkat", cls: "tag-warning" },
  NORMAL: { label: "Normal", cls: "tag-good" },
  INSUFFICIENT_DATA: { label: "Yetersiz geçmiş", cls: "" }
};

const $ = id => document.getElementById(id);
const esc = v => String(v ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const fmt = (n, digits = 0) => Number(n || 0).toLocaleString("tr-TR", { minimumFractionDigits: digits, maximumFractionDigits: digits });
const fmtTL = n => `${fmt(n)} TL`;
function fmtShort(n) {
  const v = Number(n || 0);
  if (Math.abs(v) >= 1e6) return `${fmt(v / 1e6, 2)} milyon`;
  if (Math.abs(v) >= 1e4) return `${fmt(v / 1e3, 1)} bin`;
  return fmt(v);
}
const fmtAxis = v => Math.abs(v) >= 1e6 ? `${(v / 1e6).toLocaleString("tr-TR")} milyon` : Math.abs(v) >= 1e4 ? `${(v / 1e3).toLocaleString("tr-TR")} bin` : v.toLocaleString("tr-TR");
const MONTHS = ["Oca", "Şub", "Mar", "Nis", "May", "Haz", "Tem", "Ağu", "Eyl", "Eki", "Kas", "Ara"];
const fmtPeriod = p => p ? `${MONTHS[Number(p.slice(5)) - 1]} ${p.slice(0, 4)}` : "-";
const fmtPct = n => n === null || n === undefined ? "-" : `${n > 0 ? "+" : n < 0 ? "−" : ""}%${fmt(Math.abs(n))}`;
// Grafik ekseninde ay ve yıl alt alta yazılır
const axisPeriod = p => fmtPeriod(p).split(" ");
// "ortalamanın %60 üzerinde"
const fmtDeviation = n => n === null || n === undefined ? "olağandışı" : `ortalamanın %${fmt(Math.abs(n))} ${n >= 0 ? "üzerinde" : "altında"}`;
const levelTag = level => `<span class="tag ${LEVELS[level]?.cls || ""}">${LEVELS[level]?.label || esc(level)}</span>`;
// Verimlilik seviyesi: 80 ve üzeri yüksek, 50-79 orta, altı düşük
function tier(score) {
  if (score === null || score === undefined) return { label: "Veri yetersiz", cls: "t-none" };
  return score >= 80 ? { label: "Yüksek", cls: "t-green" } : score >= 50 ? { label: "Orta", cls: "t-amber" } : { label: "Düşük", cls: "t-red" };
}
const scoreBar = s => s === null ? `<span class="muted small">Veri yetersiz</span>` : `<div class="score ${tier(s).cls}"><i style="--w:${s}%"></i><b>${s}</b></div>`;
const tierTag = s => `<span class="tier ${tier(s).cls}">${tier(s).label}</span>`;

const ICONS = {
  bolt: '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
  area: '<path d="M4 4h16v16H4zM4 10h5V4M14 20v-7h6"/>',
  alert: '<path d="M12 4 2.500 20h19zM12 10v4M12 17v.1"/>',
  saving: '<path d="M3 17l6-6 4 4 8-9M15 6h6v6"/>',
  check: '<circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/>',
  file: '<path d="M6 3h12v18l-3-2-3 2-3-2-3 2zM9 8h6M9 12h6"/>',
  skip: '<circle cx="12" cy="12" r="9"/><path d="M8 12h8"/>'
};
// Gösterge kartları: [{ label, value, format, note, icon, tone }]; sayılar sıfırdan sayarak gelir
function renderKpis(el, cards) {
  el.innerHTML = cards.map(c => `<div class="kpi t-${c.tone}"><dt><svg viewBox="0 0 24 24" aria-hidden="true">${ICONS[c.icon]}</svg>${c.label}</dt><dd>${c.format(c.value)}</dd>${c.note ? `<small>${c.note}</small>` : ""}</div>`).join("");
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const targets = [...el.querySelectorAll("dd")], start = performance.now();
  const step = now => {
    const t = Math.min(Math.max(now - start, 0) / 800, 1), eased = 1 - (1 - t) ** 3;
    targets.forEach((dd, i) => { dd.textContent = cards[i].format(t === 1 ? cards[i].value : cards[i].value * eased); });
    if (t < 1 && el.contains(targets[0])) requestAnimationFrame(step);
  };
  requestAnimationFrame(step);
}
// Sütunlara yukarıdan aşağıya hafif renk geçişi
const glow = color => ({ chart }) => {
  if (!chart.chartArea) return color;
  const g = chart.ctx.createLinearGradient(0, chart.chartArea.top, 0, chart.chartArea.bottom);
  g.addColorStop(0, color);
  g.addColorStop(1, color + "b0");
  return g;
};
const options = (entries, first) => (first ? `<option value="">${esc(first)}</option>` : "") +
  entries.map(([v, l]) => `<option value="${esc(v)}">${esc(l)}</option>`).join("");

function toast(message, type = "good") {
  let box = $("toasts");
  if (!box) {
    box = Object.assign(document.createElement("div"), { id: "toasts" });
    box.setAttribute("aria-live", "polite");
    document.body.append(box);
  }
  const el = Object.assign(document.createElement("div"), { className: `notice notice-${type}`, textContent: message });
  box.append(el);
  setTimeout(() => el.remove(), 5000);
}

function downloadCSV(filename, headers, rows) {
  // Başında = + - @ olan metinler Excel'de formül sayılmasın diye kesme işaretiyle yazılır.
  const cell = v => {
    let s = typeof v === "number" ? String(v).replace(".", ",") : String(v ?? "");
    if (typeof v !== "number" && /^[=+\-@]/.test(s)) s = `'${s}`;
    return /[";\n]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s;
  };
  const text = "﻿" + [headers, ...rows].map(r => r.map(cell).join(";")).join("\n");
  const url = URL.createObjectURL(new Blob([text], { type: "text/csv;charset=utf-8" }));
  Object.assign(document.createElement("a"), { href: url, download: filename }).click();
  URL.revokeObjectURL(url);
}

// Grafiklerin ortak görünümü
function chartDefaults() {
  Chart.defaults.font.family = "Inter, system-ui, sans-serif";
  Chart.defaults.font.size = 12;
  Chart.defaults.color = "#9fb0c1";
  Chart.defaults.maintainAspectRatio = false;
  Chart.defaults.interaction = { mode: "index", intersect: false };
  Object.assign(Chart.defaults.plugins.tooltip, { backgroundColor: "#243243", titleColor: "#fff", bodyColor: "#e9eff5", footerColor: "#fff", padding: 10, cornerRadius: 6, boxPadding: 4 });
}
const gridY = format => ({ beginAtZero: true, border: { display: false }, grid: { color: "#1f2c3a" }, ticks: { maxTicksLimit: 6, callback: format } });
const gridX = { grid: { display: false }, ticks: { maxRotation: 0, autoSkipPadding: 8 }, border: { color: "#33445a" } };
