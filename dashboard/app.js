/* Rulo · Creator Studio — dashboard (SPA sin dependencias).
   Todo lo que muestra viene de la API local (studio/dashboard.py); nada se inventa en el cliente. */
"use strict";

// ───────────────────────── utilidades ─────────────────────────
const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];
const esc = (v) => String(v ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const num = (n, d = 0) => (n == null ? "—" : Number(n).toLocaleString("es-AR", { maximumFractionDigits: d, minimumFractionDigits: 0 }));
const usd = (n) => (n == null ? "—" : "US$ " + Number(n).toLocaleString("es-AR", { minimumFractionDigits: 2, maximumFractionDigits: 2 }));
const fmtDate = (iso, time = true) => {
  if (!iso) return "—";
  const d = typeof iso === "number" ? new Date(iso * 1000) : new Date(iso);
  if (isNaN(d)) return esc(iso);
  return d.toLocaleString("es-AR", time ? { day: "numeric", month: "short", year: "numeric", hour: "2-digit", minute: "2-digit" }
    : { day: "numeric", month: "short", year: "numeric" });
};
const ago = (iso) => {
  const s = (Date.now() - new Date(iso)) / 1000;
  if (!(s >= 0)) return fmtDate(iso);
  if (s < 60) return "recién";
  if (s < 3600) return `hace ${Math.floor(s / 60)} min`;
  if (s < 86400) return `hace ${Math.floor(s / 3600)} h`;
  if (s < 86400 * 7) return `hace ${Math.floor(s / 86400)} d`;
  return fmtDate(iso, false);
};
const fmtDur = (s) => (s == null ? "" : s >= 60 ? `${Math.floor(s / 60)}:${String(Math.round(s % 60)).padStart(2, "0")}` : `${Math.round(s)} s`);
const encPath = (p) => p.split("/").map(encodeURIComponent).join("/");

const ICON = {
  home: '<path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6h-6v6H4a1 1 0 0 1-1-1z"/>',
  bulb: '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2V17h5v-1.1c0-.8.4-1.5 1-2A6 6 0 0 0 12 3z"/>',
  film: '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 4v16M17 4v16M3 9h4M3 15h4M17 9h4M17 15h4"/>',
  image: '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="2"/><path d="M21 16l-5-5-9 9"/>',
  chat: '<path d="M4 5h16v11H8l-4 4z"/>',
  brain: '<path d="M12 5a3 3 0 0 0-6 .5A3 3 0 0 0 4 11a3 3 0 0 0 2 5 3 3 0 0 0 6 1zM12 5a3 3 0 0 1 6 .5A3 3 0 0 1 20 11a3 3 0 0 1-2 5 3 3 0 0 1-6 1zM12 5v14"/>',
  gear: '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>',
  check: '<path d="M5 12l5 5 9-10"/>',
  x: '<path d="M6 6l12 12M18 6L6 18"/>',
  alert: '<path d="M12 3l10 18H2z"/><path d="M12 10v5M12 18v.01"/>',
  info: '<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.01"/>',
  play: '<path d="M7 4l13 8-13 8z" fill="currentColor"/>',
  clock: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
  spark: '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5L18 18M6 18l2.5-2.5M15.5 8.5L18 6"/>',
  rocket: '<path d="M5 15c-1.5 1.5-2 5-2 5s3.5-.5 5-2M9 15l-3-3c1-4 4-9 12-9 0 8-5 11-9 12z"/><circle cx="14.5" cy="9.5" r="1.5"/>',
  undo: '<path d="M9 14L4 9l5-5"/><path d="M4 9h10a6 6 0 0 1 0 12h-3"/>',
  plus: '<path d="M12 5v14M5 12h14"/>',
  download: '<path d="M12 4v11M7 10l5 5 5-5M5 20h14"/>',
  refresh: '<path d="M20 11a8 8 0 1 0-2.3 5.7M20 4v7h-7"/>',
  thumbUp: '<path d="M7 11v9H4v-9zM7 11l4-8a2 2 0 0 1 3 2l-1 4h6a2 2 0 0 1 2 2.3l-1.3 7A2 2 0 0 1 17.7 20H7"/>',
  thumbDown: '<path d="M17 13V4h3v9zM17 13l-4 8a2 2 0 0 1-3-2l1-4H5a2 2 0 0 1-2-2.3l1.3-7A2 2 0 0 1 6.3 4H17"/>',
  users: '<circle cx="9" cy="8" r="3.5"/><path d="M2 20c0-3.5 3-6 7-6s7 2.5 7 6M16 4.5a3.5 3.5 0 0 1 0 7M22 20c0-3-2-5.2-5-5.8"/>',
};
const ic = (name, cls = "") => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="${cls}" aria-hidden="true">${ICON[name] || ""}</svg>`;

const STATUS_BADGE = {
  pending: ["warn", "clock", "Pendiente"], approved: ["good", "check", "Aprobada"], rejected: ["crit", "x", "Rechazada"],
};
const ideaBadge = (s) => { const [c, i, l] = STATUS_BADGE[s] || ["neutral", "info", s]; return `<span class="badge ${c}">${ic(i)}${l}</span>`; };

// ───────────────────────── API ─────────────────────────
async function api(path, body, method) {
  const opt = { method: method || (body !== undefined ? "POST" : "GET"), headers: {} };
  if (opt.method !== "GET") {
    opt.headers["X-Studio-Client"] = "dashboard";
    opt.headers["Content-Type"] = "application/json";
    opt.body = JSON.stringify(body || {});
  }
  const r = await fetch(path, opt);
  let data = null;
  try { data = await r.json(); } catch { data = null; }
  if (!r.ok) { const e = new Error((data && data.error) || `Error ${r.status}`); e.status = r.status; throw e; }
  return data;
}

function toast(msg, err = false, ms = 4200) {
  const t = document.createElement("div");
  t.className = "toast" + (err ? " err" : "");
  t.innerHTML = ic(err ? "alert" : "check") + `<div>${esc(msg)}</div>`;
  $("#toasts").append(t);
  setTimeout(() => t.remove(), err ? ms * 1.8 : ms);
}

async function act(btn, fn, okMsg) {
  const old = btn ? btn.innerHTML : "";
  if (btn) { btn.disabled = true; btn.innerHTML = '<span class="spin"></span>'; }
  try {
    const r = await fn();
    if (okMsg) toast(typeof okMsg === "function" ? okMsg(r) : okMsg);
    return r;
  } catch (e) { toast(e.message, true); e.shown = true; throw e; }
  finally { if (btn && btn.isConnected) { btn.disabled = false; btn.innerHTML = old; } }
}

// ───────────────────────── modal ─────────────────────────
function modal({ title, body, foot = "", wide = false, onClose }) {
  const root = $("#modal-root");
  const back = document.createElement("div");
  back.className = "modal-back";
  back.innerHTML = `<div class="modal ${wide ? "wide" : ""}" role="dialog" aria-modal="true" aria-label="${esc(title)}">
    <div class="modal-head"><h2>${title}</h2><button class="icon-btn" data-close aria-label="Cerrar">${ic("x")}</button></div>
    <div class="modal-body">${body}</div>${foot ? `<div class="modal-foot">${foot}</div>` : ""}</div>`;
  const close = () => { back.remove(); document.removeEventListener("keydown", onKey); onClose && onClose(); };
  const onKey = (e) => { if (e.key === "Escape") close(); };
  back.addEventListener("click", (e) => { if (e.target === back || e.target.closest("[data-close]")) close(); });
  document.addEventListener("keydown", onKey);
  root.append(back);
  const f = $("textarea, input:not([type=hidden]), select", back);
  if (f) setTimeout(() => f.focus(), 30);
  return { el: back, close };
}

// ───────────────────────── tooltip ─────────────────────────
const tipEl = () => $("#tip");
function showTip(e, html) {
  const t = tipEl(); t.innerHTML = html; t.hidden = false;
  const w = t.offsetWidth, h = t.offsetHeight;
  let x = e.clientX + 14, y = e.clientY + 14;
  if (x + w > innerWidth - 8) x = e.clientX - w - 14;
  if (y + h > innerHeight - 8) y = e.clientY - h - 14;
  t.style.left = x + "px"; t.style.top = y + "px";
}
const hideTip = () => { tipEl().hidden = true; };
const tipRows = (title, rows) => `<div class="tt">${esc(title)}</div>` + rows.map((r) =>
  `<div class="r"><span><i style="background:${r.color}"></i>${esc(r.label)}</span><b>${esc(r.value)}</b></div>`).join("");

// ───────────────────────── gráficos (SVG) ─────────────────────────
function niceMax(v) { if (v <= 4) return Math.max(v, 1) <= 4 ? 4 : v; const p = 10 ** Math.floor(Math.log10(v)); const n = v / p; return (n <= 1 ? 1 : n <= 2 ? 2 : n <= 5 ? 5 : 10) * p; }
function ticks(max) { const step = max <= 4 ? 1 : max / 4; const out = []; for (let v = 0; v <= max + 1e-9; v += step) out.push(Math.round(v * 100) / 100); return out; }
function legend(series) { return series.length < 2 ? "" : `<div class="legend">${series.map((s) => `<span><i style="background:${s.color}"></i>${esc(s.label)}</span>`).join("")}</div>`; }

/* Barras agrupadas verticales. rows: [{label, tip, <key>: n}] */
function barChart(rows, series, { height = 230, fmtLabel = (x) => x } = {}) {
  const W = 640, H = height, m = { t: 12, r: 8, b: 34, l: 34 };
  const iw = W - m.l - m.r, ih = H - m.t - m.b;
  const max = niceMax(Math.max(1, ...rows.flatMap((r) => series.map((s) => r[s.key] || 0))));
  const band = iw / Math.max(rows.length, 1);
  const gw = Math.min(band * 0.72, 30 * series.length + 2 * (series.length - 1));
  const bw = (gw - 2 * (series.length - 1)) / series.length;
  const y = (v) => m.t + ih - (v / max) * ih;
  let g = "";
  for (const t of ticks(max)) g += `<line class="grid-line" x1="${m.l}" x2="${W - m.r}" y1="${y(t)}" y2="${y(t)}"/><text class="axis-text" x="${m.l - 6}" y="${y(t) + 4}" text-anchor="end">${num(t)}</text>`;
  rows.forEach((r, i) => {
    const x0 = m.l + band * i + (band - gw) / 2;
    series.forEach((s, j) => {
      const v = r[s.key] || 0, h = (v / max) * ih;
      if (v > 0) {
        const x = x0 + j * (bw + 2), yy = m.t + ih - h, rad = Math.min(4, bw / 2, h);
        g += `<path d="M${x},${m.t + ih}V${yy + rad}Q${x},${yy} ${x + rad},${yy}H${x + bw - rad}Q${x + bw},${yy} ${x + bw},${yy + rad}V${m.t + ih}Z" style="fill:${s.color}"/>`;
      }
    });
    g += `<text class="axis-text" x="${m.l + band * i + band / 2}" y="${H - 12}" text-anchor="middle">${esc(fmtLabel(r.label))}</text>`;
    g += `<rect class="hit" data-i="${i}" x="${m.l + band * i}" y="${m.t}" width="${band}" height="${ih}"/>`;
  });
  g += `<line class="base" x1="${m.l}" x2="${W - m.r}" y1="${m.t + ih}" y2="${m.t + ih}"/>`;
  const html = `${legend(series)}<div class="chart"><svg viewBox="0 0 ${W} ${H}" role="img">${g}</svg></div>`;
  const bind = (root) => $$(".hit", root).forEach((h) => {
    const r = rows[+h.dataset.i];
    h.addEventListener("mousemove", (e) => showTip(e, tipRows(r.tip || r.label, series.map((s) => ({ color: s.color, label: s.label, value: num(r[s.key] || 0) })))));
    h.addEventListener("mouseleave", hideTip);
  });
  return { html, bind };
}

/* Barras horizontales apiladas (una fila por categoría). */
function hStackChart(rows, series) {
  const W = 640, rowH = 26, m = { t: 6, r: 40, b: 6, l: 150 };
  const H = m.t + m.b + rows.length * rowH;
  const max = Math.max(1, ...rows.map((r) => series.reduce((a, s) => a + (r[s.key] || 0), 0)));
  const iw = W - m.l - m.r;
  let g = "";
  rows.forEach((r, i) => {
    const yy = m.t + i * rowH + 5, h = rowH - 10;
    let x = m.l;
    const segs = series.filter((s) => (r[s.key] || 0) > 0);
    segs.forEach((s, j) => {
      const w = ((r[s.key] || 0) / max) * iw - (j < segs.length - 1 ? 2 : 0);
      const first = j === 0, last = j === segs.length - 1, rad = Math.min(4, w / 2);
      const l = first ? rad : 0, rr = last ? rad : 0;
      g += `<path d="M${x + l},${yy}H${x + w - rr}${rr ? `Q${x + w},${yy} ${x + w},${yy + rr}` : ""}V${yy + h - rr}${rr ? `Q${x + w},${yy + h} ${x + w - rr},${yy + h}` : ""}H${x + l}${l ? `Q${x},${yy + h} ${x},${yy + h - l}` : `H${x}`}V${yy + l}${l ? `Q${x},${yy} ${x + l},${yy}` : ""}Z" style="fill:${s.color}"/>`;
      x += w + 2;
    });
    const tot = series.reduce((a, s) => a + (r[s.key] || 0), 0);
    g += `<text class="axis-text" x="${m.l - 8}" y="${yy + h / 2 + 4}" text-anchor="end">${esc(r.label)}</text>`;
    g += `<text class="axis-text" x="${x + 4}" y="${yy + h / 2 + 4}">${num(tot)}</text>`;
    g += `<rect class="hit" data-i="${i}" x="0" y="${m.t + i * rowH}" width="${W}" height="${rowH}"/>`;
  });
  const html = `${legend(series)}<div class="chart"><svg viewBox="0 0 ${W} ${H}" role="img">${g}</svg></div>`;
  const bind = (root) => $$(".hit", root).forEach((h) => {
    const r = rows[+h.dataset.i];
    h.addEventListener("mousemove", (e) => showTip(e, tipRows(r.label, series.map((s) => ({ color: s.color, label: s.label, value: num(r[s.key] || 0) })))));
    h.addEventListener("mouseleave", hideTip);
  });
  return { html, bind };
}

/* Líneas con crosshair. rows: [{label, <key>: n}] */
function lineChart(rows, series, { height = 230, fmtLabel = (x) => x } = {}) {
  const W = 640, H = height, m = { t: 12, r: 12, b: 34, l: 34 };
  const iw = W - m.l - m.r, ih = H - m.t - m.b;
  const max = niceMax(Math.max(1, ...rows.flatMap((r) => series.map((s) => r[s.key] || 0))));
  const n = rows.length;
  const x = (i) => m.l + (n <= 1 ? iw / 2 : (i / (n - 1)) * iw);
  const y = (v) => m.t + ih - (v / max) * ih;
  let g = "";
  for (const t of ticks(max)) g += `<line class="grid-line" x1="${m.l}" x2="${W - m.r}" y1="${y(t)}" y2="${y(t)}"/><text class="axis-text" x="${m.l - 6}" y="${y(t) + 4}" text-anchor="end">${num(t)}</text>`;
  const every = Math.max(1, Math.ceil(n / 6));
  rows.forEach((r, i) => { if (i % every === 0 || i === n - 1) g += `<text class="axis-text" x="${x(i)}" y="${H - 12}" text-anchor="middle">${esc(fmtLabel(r.label))}</text>`; });
  series.forEach((s) => {
    const pts = rows.map((r, i) => `${x(i)},${y(r[s.key] || 0)}`);
    if (n > 1) g += `<polyline points="${pts.join(" ")}" fill="none" style="stroke:${s.color}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>`;
    const last = rows[n - 1];
    if (last) g += `<circle cx="${x(n - 1)}" cy="${y(last[s.key] || 0)}" r="4" style="fill:${s.color};stroke:var(--surface)" stroke-width="2"/>`;
  });
  g += `<line class="base" x1="${m.l}" x2="${W - m.r}" y1="${m.t + ih}" y2="${m.t + ih}"/>`;
  g += `<line class="xh" x1="0" x2="0" y1="${m.t}" y2="${m.t + ih}" stroke="var(--ink-3)" stroke-dasharray="3 3" visibility="hidden"/>`;
  g += `<rect class="hit" x="${m.l}" y="${m.t}" width="${iw}" height="${ih}"/>`;
  const html = `${legend(series)}<div class="chart"><svg viewBox="0 0 ${W} ${H}" role="img">${g}</svg></div>`;
  const bind = (root) => {
    const svg = $("svg", root), hit = $(".hit", root), xh = $(".xh", root);
    if (!hit) return;
    hit.addEventListener("mousemove", (e) => {
      const b = svg.getBoundingClientRect(); const px = ((e.clientX - b.left) / b.width) * W;
      const i = n <= 1 ? 0 : Math.max(0, Math.min(n - 1, Math.round(((px - m.l) / iw) * (n - 1))));
      xh.setAttribute("x1", x(i)); xh.setAttribute("x2", x(i)); xh.setAttribute("visibility", "visible");
      const r = rows[i];
      showTip(e, tipRows(fmtLabel(r.label), series.map((s) => ({ color: s.color, label: s.label, value: num(r[s.key] || 0) }))));
    });
    hit.addEventListener("mouseleave", () => { hideTip(); xh.setAttribute("visibility", "hidden"); });
  };
  return { html, bind };
}

const C = { s1: "var(--s1)", s2: "var(--s2)", s3: "var(--s3)", neutral: "var(--neutral)" };
const monthLbl = (p) => { const [y, mo] = p.split("-"); return new Date(+y, +mo - 1, 1).toLocaleString("es-AR", { month: "short", year: "2-digit" }); };
const weekLbl = (p) => "sem " + new Date(p + "T00:00:00").toLocaleString("es-AR", { day: "numeric", month: "short" });
const dayLbl = (p) => new Date(p + "T00:00:00").toLocaleString("es-AR", { day: "numeric", month: "short" });

// ───────────────────────── estado global / router ─────────────────────────
const S = { meta: null, ideaTab: "pending", ideaCat: "", ideaQ: "", libTab: "videos", libFilter: "", libVid: "", prodWeek: "week", pollers: new Set() };
const ROUTES = {
  inicio: { title: "Inicio", sub: "Estado real de la fábrica de contenido de Rulo", icon: "home", render: renderHome },
  ideas: { title: "Ideas", sub: "Generá, aprobá o rechazá. Lo que decidís alimenta el aprendizaje.", icon: "bulb", render: renderIdeas },
  produccion: { title: "Producción", sub: "Del guion a la publicación. Nada gasta créditos sin tu confirmación.", icon: "film", render: renderProduction },
  biblioteca: { title: "Biblioteca", sub: "Videos e imágenes reales del proyecto", icon: "image", render: renderLibrary },
  feedback: { title: "Feedback de videos", sub: "Tus comentarios sobre voz, acento, lip-sync, ritmo… se usan en la próxima producción", icon: "chat", render: renderFeedback },
  aprendizaje: { title: "Aprendizaje", sub: "Qué patrones salen de tus decisiones (sin sacar conclusiones exageradas)", icon: "brain", render: renderLearning },
  sistema: { title: "Sistema", sub: "Integraciones, respaldo e historial", icon: "gear", render: renderSystem },
};

function buildNav(counts = {}) {
  $("#nav").innerHTML = Object.entries(ROUTES).map(([k, r]) =>
    `<a href="#/${k}" data-route="${k}">${ic(r.icon)}<span>${r.title}</span>${counts[k] ? `<span class="count" title="pendientes">${counts[k]}</span>` : ""}</a>`).join("");
  markNav();
}
function markNav() { const cur = currentRoute(); $$("#nav a").forEach((a) => a.classList.toggle("active", a.dataset.route === cur)); }
const currentRoute = () => (location.hash.replace(/^#\/?/, "").split("?")[0] || "inicio");

async function route() {
  S.pollers.forEach(clearInterval); S.pollers.clear();
  hideTip();
  document.body.classList.remove("nav-open");
  const key = ROUTES[currentRoute()] ? currentRoute() : "inicio";
  const r = ROUTES[key];
  $("#page-title").textContent = r.title;
  $("#page-sub").textContent = r.sub;
  $("#topbar-actions").innerHTML = "";
  document.title = `${r.title} · Rulo · Creator Studio`;
  markNav();
  const view = $("#view");
  view.innerHTML = `<div class="empty"><span class="spin"></span> Cargando…</div>`;
  try { await r.render(view); }
  catch (e) { view.innerHTML = `<div class="notice crit">${ic("alert")}<p><b>No se pudo cargar:</b> ${esc(e.message)}</p></div>`; }
  refreshBadges();
}

async function refreshBadges() {
  try {
    const [ideas, pipe] = await Promise.all([api("/api/ideas?status=pending"), api("/api/pipeline")]);
    const review = pipe.videos.filter((v) => v.status === "ready_for_review" || v.status === "script_pending").length;
    buildNav({ ideas: ideas.counts.pending, produccion: review + pipe.tasks.filter((t) => t.status === "queued").length });
  } catch { /* sin badges */ }
}

// ───────────────────────── INICIO ─────────────────────────
async function renderHome(view) {
  const d = await api("/api/summary");
  const k = d.kpis;
  $("#topbar-actions").innerHTML = `<a class="btn" href="#/ideas">${ic("bulb")}Ideas</a><a class="btn primary" href="#/produccion">${ic("film")}Producción</a>`;
  const tile = (label, value, hint = "", href = "") =>
    `<div class="card kpi ${href ? "link" : ""}" ${href ? `data-href="${href}"` : ""}><div class="label">${label}</div><div class="value">${value}</div>${hint ? `<div class="hint">${hint}</div>` : ""}</div>`;
  const prodSeries = [
    { key: "images", label: "Imágenes IA", color: C.s1 },
    { key: "clips", label: "Clips de video", color: C.s2 },
    { key: "finished", label: "Videos terminados", color: C.s3 },
  ];
  const prodRows = (kind) => d.production[kind].map((r) => ({ ...r, label: r.period, tip: kind === "week" ? "Semana del " + dayLbl(r.period) : monthLbl(r.period) }));
  const decSeries = [
    { key: "approved", label: "Aprobadas", color: C.s1 },
    { key: "rejected", label: "Rechazadas", color: C.s2 },
    { key: "pending", label: "Pendientes", color: C.neutral },
  ];
  const evoSeries = [
    { key: "ideas", label: "Ideas registradas", color: C.s1 },
    { key: "approved", label: "Ideas aprobadas", color: C.s2 },
    { key: "finished", label: "Videos terminados", color: C.s3 },
  ];
  const lim = d.budget_limits || {};
  view.innerHTML = `
    <div class="section-title"><h2>Ideas</h2></div>
    <div class="kpis">
      ${tile("Ideas en total", num(k.ideas_total), "", "#/ideas")}
      ${tile("Pendientes de decisión", num(k.ideas_pending), k.ideas_pending ? "esperan tu OK" : "al día", "#/ideas")}
      ${tile("Aprobadas", num(k.ideas_approved), "", "#/ideas?tab=approved")}
      ${tile("Rechazadas", num(k.ideas_rejected), "quedan como historial", "#/ideas?tab=rejected")}
    </div>
    <div class="section-title"><h2>Producción</h2></div>
    <div class="kpis">
      ${tile("Clips de video generados", num(k.videos_generated), "archivos en generated/video", "#/biblioteca")}
      ${tile("Videos terminados", num(k.videos_finished), `${num(k.videos_finished_files)} export(s)`, "#/biblioteca")}
      ${tile("Imágenes generadas", num(k.images_generated), "referencias, candidatas y keyframes", "#/biblioteca?tab=images")}
      ${tile("Pendientes de aprobación", num(k.videos_pending_review), "videos en revisión", "#/produccion")}
      ${tile("Aprobados para publicar", num(k.videos_approved), "", "#/produccion")}
      ${tile("Publicados", num(k.videos_published), "registrados con URL")}
    </div>
    <div class="section-title"><h2>Créditos y costos</h2></div>
    <div class="kpis">
      ${tile("Gastado registrado", usd(k.spent_usd), lim.per_month ? `tope mensual ${usd(lim.per_month)}` : "")}
      ${tile("Créditos registrados", num(k.credits_logged, 2), "pipeline + cargas manuales")}
      ${tile("Generaciones del pipeline", num(k.pipeline_generations), "completadas con studio generate")}
      ${tile("Errores de generación", num(k.generation_errors), k.generation_errors ? "ver Sistema → historial" : "sin errores registrados", k.generation_errors ? "#/sistema" : "")}
    </div>
    <div class="grid cols-2">
      <div class="card panel"><div class="panel-head"><h2>Producción por período</h2>
        <div class="seg" role="tablist"><button data-p="week" class="${S.prodWeek === "week" ? "active" : ""}">Semana</button><button data-p="month" class="${S.prodWeek === "month" ? "active" : ""}">Mes</button></div></div>
        <div id="ch-prod"></div></div>
      <div class="card panel"><div class="panel-head"><h2>Ideas por categoría</h2><span class="muted small">estado actual</span></div><div id="ch-dec"></div></div>
      <div class="card panel"><div class="panel-head"><h2>Evolución acumulada</h2></div><div id="ch-evo"></div></div>
      <div class="card panel"><div class="panel-head"><h2>Rendimiento de videos publicados</h2></div><div id="perf"></div></div>
    </div>
    <div class="grid cols-2">
      <div class="card panel"><div class="panel-head"><h2>Actividad reciente</h2><a class="btn sm ghost" href="#/sistema">Ver todo</a></div><div class="feed">${activityFeed(d.activity)}</div></div>
      <div class="card panel"><div class="panel-head"><h2>Cómo leer estos números</h2></div>
        ${d.notes.map((n) => `<div class="notice">${ic("info")}<p>${esc(n)}</p></div>`).join("")}
        <p class="muted small">Decisiones humanas registradas sobre ideas: ${num(d.decision_events)}.</p></div>
    </div>`;
  $$("[data-href]", view).forEach((t) => t.addEventListener("click", () => { location.hash = t.dataset.href; }));

  const drawProd = () => {
    const rows = prodRows(S.prodWeek);
    const el = $("#ch-prod");
    if (!rows.length) { el.innerHTML = emptyBox("Todavía no hay archivos generados."); return; }
    const c = barChart(rows, prodSeries, { fmtLabel: S.prodWeek === "week" ? weekLbl : monthLbl });
    el.innerHTML = c.html; c.bind(el);
  };
  $$(".seg button", view).forEach((b) => b.addEventListener("click", () => { S.prodWeek = b.dataset.p; $$(".seg button", view).forEach((x) => x.classList.toggle("active", x === b)); drawProd(); }));
  drawProd();

  const dec = d.decisions_by_category;
  const decEl = $("#ch-dec");
  if (!dec.length) decEl.innerHTML = emptyBox("Sin ideas todavía.");
  else { const c = hStackChart(dec.map((r) => ({ ...r })), decSeries); decEl.innerHTML = c.html; c.bind(decEl); }

  const evoEl = $("#ch-evo");
  if (!d.evolution.length) evoEl.innerHTML = emptyBox("Sin registros todavía.");
  else { const c = lineChart(d.evolution.map((r) => ({ ...r, label: r.day })), evoSeries, { fmtLabel: dayLbl }); evoEl.innerHTML = c.html; c.bind(evoEl); }

  const perf = $("#perf");
  if (!d.metrics.length) {
    perf.innerHTML = emptyBox("Todavía no hay métricas cargadas.", "Cuando publiques, cargá el CSV de la plataforma con <span class='mono'>python -m studio metrics-import &lt;csv&gt;</span>. No se muestran números estimados.");
  } else {
    perf.innerHTML = `<div class="table-wrap"><table><thead><tr><th>Video</th><th>Plataforma</th><th class="num">Vistas</th><th class="num">Likes</th><th class="num">Coment.</th><th class="num">Compart.</th><th class="num">Guardados</th><th class="num">Retención</th><th>Fecha</th></tr></thead><tbody>
      ${d.metrics.map((m) => `<tr><td>${esc(m.video_id)}</td><td>${esc(m.platform)}</td><td class="num">${num(m.views)}</td><td class="num">${num(m.likes)}</td><td class="num">${num(m.comments)}</td><td class="num">${num(m.shares)}</td><td class="num">${num(m.saves)}</td><td class="num">${m.completion_rate == null ? "—" : num(m.completion_rate * 100, 1) + " %"}</td><td>${fmtDate(m.captured_at, false)}</td></tr>`).join("")}
      </tbody></table></div>`;
  }
}

function emptyBox(title, sub = "") { return `<div class="empty">${ic("info")}<div><b>${esc(title)}</b></div>${sub ? `<div class="small">${sub}</div>` : ""}</div>`; }

const KIND_LABEL = { estado: "Estado", idea: "Idea", feedback: "Feedback", trabajo: "Trabajo", "generación": "Generación", pedido: "Pedido de ideas" };
function activityFeed(rows) {
  if (!rows || !rows.length) return emptyBox("Sin actividad todavía.");
  return rows.map((r) => `<div class="item"><div class="when" title="${esc(fmtDate(r.at))}">${ago(r.at)}</div>
    <div><div class="what"><span class="chip">${esc(KIND_LABEL[r.kind] || r.kind)}</span> <b>${esc(r.ref)}</b> ${esc(r.what)} <span class="muted small">· ${esc(r.actor || "")}</span></div>
    ${r.note ? `<div class="note">${esc(String(r.note).slice(-220))}</div>` : ""}</div></div>`).join("");
}

// ───────────────────────── IDEAS ─────────────────────────
const QUICK_REASONS = ["No es el tono de Rulo", "Muy parecida a otra", "Poco gracioso", "Difícil de producir", "Tema que no me interesa", "Hook flojo", "Muy larga"];

async function renderIdeas(view) {
  const q = new URLSearchParams(location.hash.split("?")[1] || "");
  if (q.get("tab")) S.ideaTab = q.get("tab");
  const d = await api("/api/ideas");
  const cats = d.categories;
  $("#topbar-actions").innerHTML = `<button class="btn" id="new-idea">${ic("plus")}Cargar idea a mano</button>`;
  $("#new-idea").onclick = () => ideaForm(d);
  const pendingReqs = d.requests.filter((r) => r.status === "queued");
  view.innerHTML = `
    <div class="card panel">
      <div class="panel-head"><h2>${ic("spark")} Generar ideas</h2>
        <span class="badge ${d.api.available ? "good" : "info"}">${ic(d.api.available ? "check" : "info")}${d.api.available ? "API de Claude conectada" : "Modo cola → Claude Code"}</span></div>
      <form id="gen-form" class="form-row">
        <label class="field" style="flex:3 1 260px">Tema específico (opcional)<input type="text" name="topic" placeholder="Ej.: primer día en un laburo nuevo, la previa del sábado… (vacío = libre)"></label>
        <label class="field">Categoría<select name="category"><option value="">Cualquiera</option>${Object.entries(cats).map(([k, v]) => `<option value="${k}">${esc(v)}</option>`).join("")}</select></label>
        <label class="field" style="flex:0 1 110px">Cantidad<input type="number" name="count" min="1" max="10" value="5"></label>
        <button class="btn primary big" type="submit">${ic("spark")}Generar ideas</button>
      </form>
      ${d.api.available ? `<p class="muted small">Se generan con ${esc(d.api.model)} usando la biblia del personaje, la continuidad, LEARNINGS y tus preferencias aprendidas.</p>`
        : `<div class="notice">${ic("info")}<p>No hay API de Claude configurada en esta máquina (${esc(d.api.reason)}). El pedido queda <b>en cola</b> y Claude Code lo resuelve con el mismo contexto (personaje + preferencias): decile <b>«resolvé los pedidos de ideas del dashboard»</b>. Las ideas aparecen acá como <b>Pendientes</b>.</p></div>`}
      ${pendingReqs.length ? `<div class="grid" style="gap:6px"><b class="small">Pedidos en cola</b>${pendingReqs.map((r) =>
        `<div class="notice warn">${ic("clock")}<p>Pedido #${r.id}: ${num(r.count)} idea(s)${r.topic ? ` sobre «${esc(r.topic)}»` : " (tema libre)"}${r.category ? ` · ${esc(cats[r.category] || r.category)}` : ""} — ${ago(r.created_at)}</p></div>`).join("")}</div>` : ""}
    </div>
    <div class="card panel">
      <div class="tabs" role="tablist">
        ${[["pending", "Pendientes"], ["approved", "Aprobadas"], ["rejected", "Rechazadas"]].map(([k, l]) =>
          `<button class="tab ${S.ideaTab === k ? "active" : ""}" data-tab="${k}" role="tab">${l}<span class="n">${d.counts[k] || 0}</span></button>`).join("")}
      </div>
      <div class="form-row">
        <label class="field">Buscar<input type="search" id="idea-q" placeholder="Título, hook, concepto…" value="${esc(S.ideaQ)}"></label>
        <label class="field">Categoría<select id="idea-cat"><option value="">Todas</option>${Object.entries(cats).map(([k, v]) => `<option value="${k}" ${S.ideaCat === k ? "selected" : ""}>${esc(v)}</option>`).join("")}</select></label>
      </div>
      <div id="idea-list"></div>
    </div>`;

  $("#gen-form").addEventListener("submit", async (e) => {
    e.preventDefault();
    const f = new FormData(e.target);
    const body = { topic: f.get("topic").trim() || null, category: f.get("category") || null, count: +f.get("count") || 5 };
    const r = await act($("button[type=submit]", e.target), () => api("/api/ideas/generate", body));
    if (r.queued) toast(`Pedido #${r.request_id} en cola para Claude Code.`, false, 7000);
    else toast(`${(r.created || []).length} idea(s) nuevas generadas.`);
    route();
  });
  $$(".tab", view).forEach((t) => t.addEventListener("click", () => { S.ideaTab = t.dataset.tab; history.replaceState(null, "", "#/ideas"); $$(".tab", view).forEach((x) => x.classList.toggle("active", x === t)); drawIdeas(); }));
  $("#idea-q").addEventListener("input", (e) => { S.ideaQ = e.target.value; drawIdeas(); });
  $("#idea-cat").addEventListener("change", (e) => { S.ideaCat = e.target.value; drawIdeas(); });

  function drawIdeas() {
    const ql = S.ideaQ.toLowerCase();
    const list = d.ideas.filter((i) => i.status === S.ideaTab && (!S.ideaCat || i.category === S.ideaCat) &&
      (!ql || [i.title, i.hook, i.concept, i.description, i.id].join(" ").toLowerCase().includes(ql)));
    const el = $("#idea-list");
    if (!list.length) {
      el.innerHTML = emptyBox({ pending: "No hay ideas pendientes.", approved: "Todavía no aprobaste ideas.", rejected: "No hay ideas rechazadas." }[S.ideaTab],
        S.ideaTab === "pending" ? "Usá «Generar ideas» arriba." : "");
      return;
    }
    el.innerHTML = `<div class="idea-grid">${list.map((i) => ideaCard(i, cats)).join("")}</div>`;
    $$("[data-do]", el).forEach((b) => b.addEventListener("click", () => ideaAction(b, d.ideas.find((x) => x.id === b.dataset.id))));
  }
  drawIdeas();
}

function ideaCard(i, cats) {
  const warns = [];
  if (i.status === "pending") (i.similar || []).forEach((s) => warns.push(`<span class="badge crit">${ic("alert")}Se parece a una rechazada: ${esc(s.id)} «${esc(s.title)}» (${Math.round(s.score * 100)} %)${s.reason ? ` — motivo: ${esc(s.reason)}` : ""}</span>`));
  (i.lingo || []).forEach((l) => warns.push(`<span class="badge ${l.level === "error" ? "crit" : "warn"}">${ic("alert")}Voz: ${esc(l.msg || l)}</span>`));
  let actions = "";
  if (i.status === "pending") {
    actions = `<button class="btn approve big grow" data-do="approve" data-id="${i.id}">${ic("check")}APROBAR</button>
               <button class="btn reject big grow" data-do="reject" data-id="${i.id}">${ic("x")}RECHAZAR</button>`;
  } else if (i.status === "approved") {
    const prod = i.video_id ? `<a class="btn grow" href="#/produccion" data-v="${esc(i.video_id)}">${ic("film")}En producción · ${esc(i.video_id)}</a>`
      : i.production_status === "queued" ? `<span class="badge info grow" style="justify-content:center;padding:9px">${ic("clock")}Tarea en cola para Claude Code</span>`
      : `<button class="btn primary grow" data-do="produce" data-id="${i.id}">${ic("rocket")}Iniciar producción</button>`;
    actions = `${prod}<button class="btn ghost sm" data-do="state" data-id="${i.id}" title="Cambiar estado">Cambiar estado</button>`;
  } else {
    actions = `<button class="btn sm" data-do="to-pending" data-id="${i.id}">${ic("undo")}Volver a pendiente</button>
               <button class="btn sm" data-do="approve" data-id="${i.id}">${ic("check")}Aprobar</button>`;
  }
  return `<article class="card idea" data-idea="${i.id}">
    <div class="idea-top"><span class="chip cat">${esc(i.category_label || cats[i.category] || i.category)}</span>${ideaBadge(i.status)}
      ${i.engagement ? `<span class="chip" title="Potencial de interacción estimado al idear (no es una métrica)">potencial ${esc(i.engagement)}</span>` : ""}<span class="id">${esc(i.id)}</span></div>
    <h3>${esc(i.title)}</h3>
    ${i.description ? `<p class="muted">${esc(i.description)}</p>` : ""}
    ${i.hook ? `<p class="hook">“${esc(i.hook)}”</p>` : ""}
    ${i.concept ? `<p><b class="small">Concepto:</b> ${esc(i.concept)}</p>` : ""}
    ${i.script ? `<details><summary>Guion tentativo</summary><div class="script">${esc(i.script)}</div></details>` : ""}
    <div class="meta">
      ${i.duration_s ? `<span>${ic("clock")}${fmtDur(i.duration_s)}</span>` : ""}
      ${i.format ? `<span>formato: ${esc(i.format)}</span>` : ""}${i.humor_type ? `<span>humor: ${esc(i.humor_type)}</span>` : ""}${i.tone ? `<span>tono: ${esc(i.tone)}</span>` : ""}
      <span title="${esc(fmtDate(i.created_at))}">creada ${fmtDate(i.created_at, false)}</span>
      ${i.decided_at ? `<span>decidida ${fmtDate(i.decided_at, false)}</span>` : ""}
      <span>origen: ${esc({ spec: "spec existente", manual: "manual", "claude-code": "Claude Code", "claude-api": "API de Claude" }[i.source] || i.source)}</span>
    </div>
    ${i.status === "rejected" && i.decision_reason ? `<div class="reason"><b>Motivo:</b> ${esc(i.decision_reason)}</div>` : ""}
    ${warns.length ? `<div class="warns">${warns.join("")}</div>` : ""}
    <div class="actions">${actions}</div>
  </article>`;
}

async function decideIdea(btn, id, status, reason) {
  await act(btn, () => api(`/api/ideas/${id}/decision`, { status, reason }),
    { approved: `${id} aprobada ✓`, rejected: `${id} rechazada (queda en el historial)`, pending: `${id} volvió a pendientes` }[status]);
  route();
}

function ideaAction(btn, idea) {
  const id = idea.id;
  const doIt = btn.dataset.do;
  if (doIt === "approve") return decideIdea(btn, id, "approved");
  if (doIt === "to-pending") return decideIdea(btn, id, "pending");
  if (doIt === "reject") return rejectModal(idea);
  if (doIt === "produce") return produceModal(idea);
  if (doIt === "state") {
    const m = modal({ title: `Cambiar estado · ${esc(id)}`, body: `<p>Estado actual: ${ideaBadge(idea.status)}</p>
      ${idea.video_id ? `<div class="notice warn">${ic("alert")}<p>Esta idea ya es el video ${esc(idea.video_id)}. Si la rechazás, el video se archiva (reversible).</p></div>` : ""}`,
      foot: `<button class="btn" data-s="pending">${ic("undo")}Pasar a pendiente</button><button class="btn reject" data-s="rejected">${ic("x")}Rechazar</button>` });
    $$("[data-s]", m.el).forEach((b) => b.addEventListener("click", () => {
      if (b.dataset.s === "rejected") { m.close(); rejectModal(idea); } else decideIdea(b, id, "pending").then(m.close);
    }));
  }
}

function rejectModal(idea) {
  const m = modal({
    title: `Rechazar · ${esc(idea.title)}`,
    body: `<p class="muted">El motivo es opcional pero ayuda a que las próximas ideas te sirvan más. Una idea rechazada no prohíbe su categoría: se buscan patrones.</p>
      <div style="display:flex;gap:6px;flex-wrap:wrap">${QUICK_REASONS.map((r) => `<button type="button" class="chip click" data-r="${esc(r)}">${esc(r)}</button>`).join("")}</div>
      <label class="field">Motivo (opcional)<textarea id="rj-reason" placeholder="Ej.: el remate es muy obvio; no me cierra que Rulo hable de esto…"></textarea></label>`,
    foot: `<button class="btn" data-close>Cancelar</button><button class="btn danger" id="rj-ok">${ic("x")}Rechazar idea</button>`,
  });
  $$("[data-r]", m.el).forEach((c) => c.addEventListener("click", () => {
    const ta = $("#rj-reason", m.el); c.classList.toggle("on");
    const parts = ta.value.split(/;\s*/).filter(Boolean);
    ta.value = (c.classList.contains("on") ? [...parts, c.dataset.r] : parts.filter((p) => p !== c.dataset.r)).join("; ");
  }));
  $("#rj-ok", m.el).onclick = (e) => decideIdea(e.currentTarget, idea.id, "rejected", $("#rj-reason", m.el).value.trim()).then(m.close);
}

function produceModal(idea) {
  const m = modal({
    title: `Iniciar producción · ${esc(idea.title)}`,
    body: `<ol class="steps">${PROD_STEPS.map((s, i) => `<li class="${i === 0 ? "done" : i === 1 ? "now" : ""}"><span>${esc(s.label)}</span><span class="muted small">${esc(s.who)}</span></li>`).join("")}</ol>
      <div class="notice">${ic("info")}<p>Esto crea una <b>tarea para Claude Code</b>: escribir el spec del video (guion por escenas, prompts, caption) en <span class="mono">content/videos/</span>. No genera nada ni gasta créditos. El guion vuelve a vos para aprobar.</p></div>
      <label class="field">Indicaciones para Claude (opcional)<textarea id="pd-ins" placeholder="Ej.: que dure menos de 20 s; usar el living de día; cerrar con remate mirando a cámara…"></textarea></label>`,
    foot: `<button class="btn" data-close>Cancelar</button><button class="btn primary" id="pd-ok">${ic("rocket")}Iniciar producción</button>`,
  });
  $("#pd-ok", m.el).onclick = async (e) => {
    const r = await act(e.currentTarget, () => api(`/api/ideas/${idea.id}/production`, { instructions: $("#pd-ins", m.el).value.trim() }),
      (r) => `Tarea #${r.task_id} creada. Pedile a Claude Code: «resolvé las tareas de producción del dashboard».`);
    m.close(); route();
  };
}

function ideaForm(d) {
  const m = modal({
    title: "Cargar idea a mano", wide: false,
    body: `<form id="if" class="grid" style="gap:10px">
      <label class="field">Título *<input type="text" name="title" required></label>
      <div class="form-row"><label class="field">Categoría *<select name="category" required>${Object.entries(d.categories).map(([k, v]) => `<option value="${k}">${esc(v)}</option>`).join("")}</select></label>
        <label class="field">Potencial de interacción<select name="engagement"><option value="">—</option>${d.engagement.map((e) => `<option>${esc(e)}</option>`).join("")}</select></label>
        <label class="field">Duración estimada (s)<input type="number" name="duration_s" min="5" max="180"></label></div>
      <label class="field">Descripción<textarea name="description"></textarea></label>
      <label class="field">Concepto<textarea name="concept"></textarea></label>
      <label class="field">Hook<input type="text" name="hook"></label>
      <label class="field">Guion tentativo<textarea name="script"></textarea></label>
      <div class="form-row"><label class="field">Formato<input type="text" name="format"></label><label class="field">Tipo de humor<input type="text" name="humor_type"></label><label class="field">Tono<input type="text" name="tone"></label></div>
    </form>`,
    foot: `<button class="btn" data-close>Cancelar</button><button class="btn primary" id="if-ok">${ic("plus")}Guardar como pendiente</button>`,
  });
  $("#if-ok", m.el).onclick = async (e) => {
    const f = $("#if", m.el);
    if (!f.reportValidity()) return;
    const body = Object.fromEntries([...new FormData(f)].filter(([, v]) => String(v).trim() !== ""));
    if (body.duration_s) body.duration_s = +body.duration_s;
    await act(e.currentTarget, () => api("/api/ideas", body), "Idea guardada en Pendientes");
    m.close(); S.ideaTab = "pending"; route();
  };
}

// ───────────────────────── PRODUCCIÓN ─────────────────────────
const PROD_STEPS = [
  { label: "Idea aprobada", who: "vos" },
  { label: "Spec y guion por escenas", who: "Claude Code" },
  { label: "Paquete de producción (prompts)", who: "pipeline" },
  { label: "Aprobación del guion", who: "vos" },
  { label: "Plan y costo de generación", who: "pipeline" },
  { label: "Generación (imágenes, voz, video)", who: "Higgsfield · con tu OK" },
  { label: "Montaje, subtítulos y audio", who: "pipeline FFmpeg" },
  { label: "Control de calidad (QC)", who: "pipeline" },
  { label: "Revisión y aprobación final", who: "vos" },
  { label: "Paquete de publicación y publicación manual", who: "vos" },
];
function stepIndex(status) {
  return ({ idea: 1, selected: 1, script_pending: 3, script_approved: 4, storyboard: 4, generation_pending: 4, needs_regen: 5,
    generating: 5, generated: 6, editing: 6, qc: 7, ready_for_review: 8, approved: 9, scheduled: 9, published: 10, analyzed: 10, archived: -1 })[status] ?? 1;
}
const ACTION_LABEL = {
  prompts: ["Generar paquete de producción", "film", ""], approve_script: ["Aprobar guion", "check", "approve"],
  plan: ["Ver plan y costo", "info", "primary"], voice_plan: ["Plan de voz", "chat", ""], edit: ["Montaje + QC", "film", ""],
  approve: ["Aprobar video", "check", "approve"], changes: ["Pedir cambios", "undo", ""], reject: ["Rechazar video", "x", "reject"],
  publish_prep: ["Preparar publicación", "rocket", "primary"], published: ["Marcar como publicado", "check", ""],
};

async function renderProduction(view) {
  const d = await api("/api/pipeline");
  const byStage = Object.fromEntries(d.stages.map((s) => [s.key, []]));
  d.videos.forEach((v) => (byStage[v.stage] || (byStage[v.stage] = [])).push(v));
  const openTasks = d.tasks.filter((t) => ["queued", "in_progress"].includes(t.status));
  view.innerHTML = `
    <div class="card panel"><div class="panel-head"><h2>Tareas para Claude Code</h2><span class="muted small">se crean con «Iniciar producción» en una idea aprobada</span></div>
      ${openTasks.length ? `<div class="table-wrap"><table><thead><tr><th>#</th><th>Idea</th><th>Tarea</th><th>Estado</th><th>Indicaciones</th><th>Creada</th><th></th></tr></thead><tbody>
        ${openTasks.map((t) => `<tr><td>${t.id}</td><td><b>${esc(t.idea_id)}</b> ${esc(t.idea_title || "")}</td><td>${t.kind === "write_spec" ? "Escribir spec + guion" : esc(t.kind)}</td>
          <td><span class="badge info">${ic("clock")}${t.status === "queued" ? "En cola" : "En curso"}</span></td><td class="small">${esc(t.instructions || "—")}</td><td>${ago(t.created_at)}</td>
          <td>${t.status === "queued" ? `<button class="btn sm ghost" data-cancel="${t.id}">Cancelar</button>` : ""}</td></tr>`).join("")}</tbody></table></div>
        <div class="notice">${ic("info")}<p>Para resolverlas, decile a Claude Code: <b>«resolvé las tareas de producción del dashboard»</b> (usa <span class="mono">python -m studio tasks</span> y <span class="mono">task-done</span>).</p></div>`
        : emptyBox("No hay tareas abiertas.", "Aprobá una idea y tocá «Iniciar producción».")}
    </div>
    <div class="card panel"><div class="panel-head"><h2>Tablero</h2><span class="muted small">${d.videos.length} videos · tocá uno para ver detalle y acciones</span></div>
      <div class="board">${d.stages.filter((s) => s.key !== "archivado" || (byStage.archivado || []).length).map((s) => `<div class="column"><div class="column-head"><span>${esc(s.label)}</span><span class="muted">${(byStage[s.key] || []).length}</span></div>
        ${(byStage[s.key] || []).map((v) => `<div class="card vcard" data-vid="${v.id}" tabindex="0" role="button">
          <div class="row"><span class="mono">${v.id}</span>${v.status === "script_pending" || v.status === "ready_for_review" ? `<span class="badge warn">${ic("clock")}te espera</span>` : ""}</div>
          <div class="t">${esc(v.title)}</div>
          <div class="row"><span class="chip">${esc(v.status_label)}</span>${v.feedback_count ? `<span class="chip">${v.feedback_count} feedback</span>` : ""}</div>
        </div>`).join("")}</div>`).join("")}</div></div>
    <div class="card panel"><div class="panel-head"><h2>Trabajos ejecutados desde el dashboard</h2></div><div id="jobs"></div></div>`;
  $$("[data-cancel]", view).forEach((b) => b.onclick = async () => { await act(b, () => api(`/api/tasks/${b.dataset.cancel}/cancel`, {}), "Tarea cancelada"); route(); });
  $$("[data-vid]", view).forEach((c) => { const open = () => videoModal(c.dataset.vid); c.onclick = open; c.onkeydown = (e) => { if (e.key === "Enter") open(); }; });
  drawJobs(d.jobs);
  if (d.jobs.some((j) => j.status === "running")) pollJobs();
}

function drawJobs(jobs) {
  const el = $("#jobs"); if (!el) return;
  if (!jobs.length) { el.innerHTML = emptyBox("Todavía no se ejecutó nada desde el dashboard."); return; }
  el.innerHTML = `<div class="table-wrap"><table><thead><tr><th>#</th><th>Trabajo</th><th>Video</th><th>Estado</th><th>Inicio</th><th>Comando</th><th></th></tr></thead><tbody>
    ${jobs.map((j) => `<tr><td>${j.id}</td><td>${esc(j.kind)}</td><td>${esc(j.video_id || "")}</td><td>${jobBadge(j.status)}</td><td>${ago(j.started_at)}</td>
      <td class="mono">${esc(j.command)}</td><td><button class="btn sm ghost" data-log="${j.id}">Ver log</button></td></tr>`).join("")}</tbody></table></div>`;
  $$("[data-log]", el).forEach((b) => b.onclick = () => jobModal(+b.dataset.log));
}
const jobBadge = (s) => s === "running" ? `<span class="badge info"><span class="spin"></span>Corriendo</span>` : s === "done" ? `<span class="badge good">${ic("check")}OK</span>` : `<span class="badge crit">${ic("alert")}Falló</span>`;

function pollJobs() {
  const t = setInterval(async () => {
    try { const { jobs } = await api("/api/jobs"); drawJobs(jobs); if (!jobs.some((j) => j.status === "running")) { clearInterval(t); S.pollers.delete(t); } } catch { /* reintenta */ }
  }, 2000);
  S.pollers.add(t);
}

async function jobModal(id) {
  const j = await api(`/api/jobs/${id}`);
  const m = modal({ title: `Trabajo #${j.id} · ${esc(j.kind)}`, wide: true, body: `<div class="kv"><dt>Estado</dt><dd>${jobBadge(j.status)}</dd><dt>Comando</dt><dd class="mono">${esc(j.command)}</dd><dt>Inicio</dt><dd>${fmtDate(j.started_at)}</dd><dt>Fin</dt><dd>${fmtDate(j.ended_at)}</dd></div><pre class="log" id="jl">${esc(j.log || "(sin salida todavía)")}</pre>` });
  if (j.status === "running") {
    const t = setInterval(async () => {
      if (!m.el.isConnected) return clearInterval(t);
      const k = await api(`/api/jobs/${id}`); const pre = $("#jl", m.el); pre.textContent = k.log || ""; pre.scrollTop = pre.scrollHeight;
      if (k.status !== "running") { clearInterval(t); m.close(); jobModal(id); route(); }
    }, 1500);
  }
}

async function videoModal(vid) {
  const v = await api(`/api/videos/${vid}`);
  const si = stepIndex(v.status);
  const exportFile = v.files.find((f) => f.type === "video" && f.stage !== "generado");
  const m = modal({
    title: `${esc(v.id)} · ${esc(v.title)}`, wide: true,
    body: `<div class="viewer">
      <div class="grid" style="gap:12px">
        ${exportFile ? `<video controls preload="metadata" playsinline src="/media/${encPath(exportFile.path)}" poster="/thumb/${encPath(exportFile.path)}"></video><div class="muted small mono">${esc(exportFile.path)}</div>` : emptyBox("Todavía no hay un corte exportado.")}
        <h3>Escenas</h3>
        <div class="table-wrap"><table><thead><tr><th>Escena</th><th>Dur.</th><th>Texto (VO)</th></tr></thead><tbody>
          ${v.scenes.map((s) => `<tr><td class="mono">${esc(s.id)}${s.lipsync ? ` <span class="chip">lip-sync</span>` : ""}</td><td>${fmtDur(s.duration)}</td><td>${esc(s.vo || s.action || "")}</td></tr>`).join("")}</tbody></table></div>
      </div>
      <div class="grid" style="gap:12px;align-content:start">
        <div class="row" style="display:flex;gap:8px;flex-wrap:wrap"><span class="chip">${esc(v.status_label)}</span><span class="muted small mono">${esc(v.spec_path)}</span></div>
        <ol class="steps">${PROD_STEPS.map((s, i) => `<li class="${si < 0 ? "" : i < si ? "done" : i === si ? "now" : ""}"><span>${esc(s.label)}</span><span class="muted small">${esc(s.who)}</span></li>`).join("")}</ol>
        ${v.status === "archived" ? `<div class="notice warn">${ic("alert")}<p>Archivado (su idea fue rechazada). Si la volvés a pendiente o aprobada, el video vuelve a «guion pendiente».</p></div>` : ""}
        <div style="display:flex;gap:8px;flex-wrap:wrap">${v.actions.map((a) => { const [l, i, c] = ACTION_LABEL[a] || [a, "info", ""]; return `<button class="btn ${c}" data-a="${a}">${ic(i)}${l}</button>`; }).join("") || `<span class="muted small">Sin acciones disponibles en este estado.</span>`}</div>
        ${v.hook ? `<dl class="kv"><dt>Hook</dt><dd>${esc(v.hook)}</dd>${v.caption ? `<dt>Caption</dt><dd>${esc(v.caption)}</dd>` : ""}${v.cta ? `<dt>CTA</dt><dd>${esc(v.cta)}</dd>` : ""}</dl>` : ""}
        <h3>Historial</h3>
        <div class="feed">${v.history.slice(0, 8).map((h) => `<div class="item"><div class="when">${ago(h.at)}</div><div><b>${esc(h.from_status || "")} → ${esc(h.to_status)}</b> <span class="muted small">${esc(h.actor)}</span>${h.note ? `<div class="note">${esc(h.note)}</div>` : ""}</div></div>`).join("") || emptyBox("Sin historial.")}</div>
        ${v.generations.length ? `<h3>Generaciones</h3><div class="table-wrap"><table><tbody>${v.generations.map((g) => `<tr><td class="mono">${esc(g.scene_id || "")}</td><td>${esc(g.kind)} · ${esc(g.model || "")}</td><td>${esc(g.status)}</td><td class="num">${g.credits ?? ""}</td></tr>`).join("")}</tbody></table></div>` : ""}
        <h3>Feedback</h3>${feedbackList(v.feedback)}
        <button class="btn" id="vm-fb">${ic("chat")}Dejar feedback</button>
      </div></div>`,
  });
  $("#vm-fb", m.el).onclick = () => feedbackModal(vid, exportFile && exportFile.path, () => { m.close(); videoModal(vid); });
  $$("[data-a]", m.el).forEach((b) => b.onclick = () => videoAction(b, v, m));
}

async function videoAction(btn, v, m) {
  const a = btn.dataset.a;
  const run = async (body, msg) => {
    const r = await act(btn, () => api(`/api/videos/${v.id}/action`, { action: a, ...body }), msg);
    if (r.job) { toast(`Trabajo #${r.job} iniciado`); m.close(); route(); setTimeout(() => jobModal(r.job), 300); }
    else { m.close(); route(); }
    return r;
  };
  if (a === "plan" || a === "voice_plan") return planModal(v, a === "voice_plan", btn);
  if (a === "approve_script") {
    const f = modal({ title: `Aprobar guion · ${esc(v.id)}`, body: `<p>Confirmás que el guion por escenas está bien para pasar a generación? Queda registrado como decisión humana.</p><label class="field">Nota (opcional)<textarea id="n"></textarea></label>`,
      foot: `<button class="btn" data-close>Cancelar</button><button class="btn approve" id="ok">${ic("check")}Aprobar guion</button>` });
    $("#ok", f.el).onclick = async (e) => { await act(e.currentTarget, () => api(`/api/videos/${v.id}/action`, { action: a, note: $("#n", f.el).value }), "Guion aprobado"); f.close(); m.close(); route(); };
    return;
  }
  if (["approve", "changes", "reject"].includes(a)) {
    const lbl = ACTION_LABEL[a][0];
    const f = modal({ title: `${lbl} · ${esc(v.id)}`, body: `<p class="muted">Decisión humana sobre el último corte exportado. ${a === "approve" ? "Aprobar NO publica nada." : ""}</p>
      <label class="field">Nota${a === "approve" ? " (opcional)" : ""}<textarea id="n" placeholder="Qué cambiar, qué te gustó…"></textarea></label>
      ${a === "changes" ? `<label class="field">Escenas a regenerar (opcional, ej. S2,S3)<input type="text" id="rg"></label>` : ""}`,
      foot: `<button class="btn" data-close>Cancelar</button><button class="btn ${ACTION_LABEL[a][2] || "primary"}" id="ok">${lbl}</button>` });
    $("#ok", f.el).onclick = async (e) => {
      await act(e.currentTarget, () => api(`/api/videos/${v.id}/action`, { action: a, note: $("#n", f.el).value, regen: $("#rg", f.el)?.value || "" }), `${lbl}: registrado`);
      f.close(); m.close(); route();
    };
    return;
  }
  if (a === "published") {
    const f = modal({ title: `Marcar publicado · ${esc(v.id)}`, body: `<p class="muted">Sólo registra una publicación que hiciste vos a mano. El dashboard no publica.</p>
      <label class="field">Plataforma<select id="pl">${S.meta.platforms.map((p) => `<option>${esc(p)}</option>`).join("")}</select></label>
      <label class="field">URL de la publicación<input type="url" id="url" placeholder="https://…"></label>`,
      foot: `<button class="btn" data-close>Cancelar</button><button class="btn primary" id="ok">Registrar</button>` });
    $("#ok", f.el).onclick = async (e) => {
      const r = await act(e.currentTarget, () => api(`/api/videos/${v.id}/action`, { action: a, platform: $("#pl", f.el).value, url: $("#url", f.el).value }), "Publicación registrada");
      f.close(); m.close(); route(); if (r.job) setTimeout(() => jobModal(r.job), 300);
    };
    return;
  }
  return run({});
}

async function planModal(v, voice, btn) {
  const r = await act(btn, () => api(`/api/videos/${v.id}/action`, { action: voice ? "voice_plan" : "plan" }));
  const p = r.plan;
  const short = p.balance != null && p.balance < p.credits;
  const canGen = ["script_approved", "storyboard", "generation_pending", "generating", "needs_regen"].includes(v.status);
  const m = modal({
    title: `${voice ? "Plan de voz" : "Plan de generación"} · ${esc(v.id)}`, wide: true,
    body: `<div class="kpis">
        <div class="card kpi"><div class="label">Pasos</div><div class="value">${num(p.steps.length)}</div></div>
        <div class="card kpi"><div class="label">Créditos (cotización real)</div><div class="value">${num(p.credits, 2)}</div></div>
        <div class="card kpi"><div class="label">Equivalente estimado</div><div class="value">${usd(p.usd)}</div><div class="hint">según tarifa de config/budget.yaml</div></div>
        <div class="card kpi"><div class="label">Saldo Higgsfield</div><div class="value">${p.balance == null ? "—" : num(p.balance, 2)}</div></div>
      </div>
      ${!canGen ? `<div class="notice">${ic("info")}<p>Esto es sólo una <b>cotización</b>: el guion todavía no está aprobado (estado «${esc(v.status_label)}»), así que no se puede generar.</p></div>` : ""}
      ${short ? `<div class="notice crit">${ic("alert")}<p>El saldo no alcanza para este plan. No se puede generar hasta cargar créditos (eso lo hacés vos en Higgsfield; el dashboard no compra nada).</p></div>` : ""}
      ${p.missing_voice ? `<div class="notice warn">${ic("alert")}<p>Faltan ${p.missing_voice} audio(s) de voz aprobados para escenas con lip-sync: conviene generar y aprobar la voz primero.</p></div>` : ""}
      ${p.budget_issues ? `<div class="notice warn">${ic("alert")}<p>El plan supera algún tope de presupuesto (config/budget.yaml).</p></div>` : ""}
      <div class="table-wrap"><table><thead><tr><th>Escena</th><th>Tipo</th><th>Modelo</th><th class="num">Créditos</th><th>Prompt</th></tr></thead><tbody>
        ${p.steps.map((s) => `<tr><td class="mono">${esc(s.scene)}</td><td>${esc(s.kind)}</td><td class="mono">${esc(s.model)}</td><td class="num">${num(s.credits, 2)}</td><td class="small"><details><summary>ver</summary>${esc((s.params || {}).prompt || "")}</details></td></tr>`).join("")}</tbody></table></div>
      <div class="notice warn">${ic("alert")}<p><b>Generar gasta créditos reales.</b> Para confirmar, escribí el número exacto de créditos del plan (<b>${num(p.credits, 2)}</b>). Si el plan cambia antes de confirmar, se rechaza.</p></div>
      <label class="field">Confirmación de créditos<input type="number" step="any" id="cc" placeholder="${p.credits}"></label>`,
    foot: `<button class="btn" data-close>Cerrar sin gastar</button><button class="btn danger" id="gen" ${short || !canGen ? "disabled" : ""}>${ic("spark")}Generar (gasta ${num(p.credits, 2)} créditos)</button>`,
  });
  $("#gen", m.el).onclick = async (e) => {
    const val = $("#cc", m.el).value;
    if (val === "" || Math.abs(+val - p.credits) > 1e-6) { toast("Escribí el número exacto de créditos para confirmar.", true); return; }
    const res = await act(e.currentTarget, () => api(`/api/videos/${v.id}/generate`, { voice, confirm_credits: +val }), "Generación iniciada");
    m.close(); $$(".modal-back").forEach((x) => x.remove()); route(); setTimeout(() => jobModal(res.job), 300);
  };
}

// ───────────────────────── FEEDBACK ─────────────────────────
const SENT = { 1: ["good", "thumbUp", "Me gusta"], 0: ["neutral", "info", "Neutro"], "-1": ["crit", "thumbDown", "No me gusta"] };
function feedbackList(rows) {
  if (!rows || !rows.length) return emptyBox("Sin feedback todavía.");
  return `<div class="feed">${rows.map((f) => { const [c, i, l] = SENT[f.sentiment] || SENT[0]; return `<div class="item"><div class="when">${ago(f.at)}</div><div>
    <div class="what"><b>${esc(f.video_id)}</b> · ${esc((S.meta.feedback_aspects || {})[f.aspect] || f.aspect)} <span class="badge ${c}">${ic(i)}${l}</span></div>
    ${f.comment ? `<div class="note">${esc(f.comment)}</div>` : ""}${f.export_path ? `<div class="note mono">${esc(f.export_path)}</div>` : ""}</div></div>`; }).join("")}</div>`;
}

function feedbackModal(vid, exportPath, after) {
  const m = modal({
    title: `Feedback · ${esc(vid)}`,
    body: `<p class="muted">Se guarda y Claude lo lee antes de la próxima producción (también aparece en Aprendizaje).</p>
      <label class="field">Aspecto<select id="fa">${Object.entries(S.meta.feedback_aspects).map(([k, v]) => `<option value="${k}">${esc(v)}</option>`).join("")}</select></label>
      <div class="field" role="radiogroup" aria-label="Valoración">Valoración<div class="seg" id="fs">
        <button type="button" data-v="1">${"👍"} Me gusta</button><button type="button" data-v="0" class="active">= Neutro</button><button type="button" data-v="-1">👎 No me gusta</button></div></div>
      <label class="field">Comentario<textarea id="fc" placeholder="Ej.: el acento suena más neutro en la escena 2; el lip-sync se desfasa al final…"></textarea></label>
      ${exportPath ? `<p class="small muted">Sobre el archivo: <span class="mono">${esc(exportPath)}</span></p>` : ""}`,
    foot: `<button class="btn" data-close>Cancelar</button><button class="btn primary" id="fok">Guardar feedback</button>`,
  });
  let sent = 0;
  $$("#fs button", m.el).forEach((b) => b.onclick = () => { sent = +b.dataset.v; $$("#fs button", m.el).forEach((x) => x.classList.toggle("active", x === b)); });
  $("#fok", m.el).onclick = async (e) => {
    await act(e.currentTarget, () => api("/api/feedback", { video_id: vid, aspect: $("#fa", m.el).value, sentiment: sent, comment: $("#fc", m.el).value, export_path: exportPath || null }), "Feedback guardado");
    m.close(); after && after();
  };
}

async function renderFeedback(view) {
  const [fb, pipe] = await Promise.all([api("/api/feedback"), api("/api/pipeline")]);
  const vids = pipe.videos.filter((v) => v.latest_export || v.feedback_count);
  view.innerHTML = `
    <div class="card panel"><div class="panel-head"><h2>Dejar feedback sobre un video</h2></div>
      ${vids.length ? `<div class="form-row"><label class="field">Video<select id="fv">${vids.map((v) => `<option value="${v.id}" data-e="${esc(v.latest_export || "")}">${v.id} · ${esc(v.title)}</option>`).join("")}</select></label>
        <button class="btn primary" id="fb-new">${ic("chat")}Nuevo comentario</button><button class="btn" id="fb-see">${ic("play")}Ver el video</button></div>`
        : emptyBox("Todavía no hay videos exportados para comentar.")}
      <p class="muted small">Aspectos: ${Object.values(S.meta.feedback_aspects).map(esc).join(" · ")}.</p>
    </div>
    <div class="card panel"><div class="panel-head"><h2>Todo el feedback</h2><span class="muted small">${fb.feedback.length} comentario(s)</span></div>${feedbackList(fb.feedback)}</div>`;
  if (vids.length) {
    const sel = $("#fv");
    $("#fb-new").onclick = () => feedbackModal(sel.value, sel.selectedOptions[0].dataset.e || null, route);
    $("#fb-see").onclick = () => videoModal(sel.value);
  }
}

// ───────────────────────── BIBLIOTECA ─────────────────────────
async function renderLibrary(view) {
  const q = new URLSearchParams(location.hash.split("?")[1] || "");
  if (q.get("tab")) S.libTab = q.get("tab");
  const d = await api("/api/library");
  const vidIds = [...new Set([...d.videos, ...d.images].map((x) => x.video_id).filter(Boolean))].sort();
  view.innerHTML = `<div class="card panel">
    <div class="tabs"><button class="tab ${S.libTab === "videos" ? "active" : ""}" data-t="videos">Videos<span class="n">${d.videos.length}</span></button>
      <button class="tab ${S.libTab === "images" ? "active" : ""}" data-t="images">Imágenes<span class="n">${d.images.length}</span></button></div>
    <div class="form-row"><label class="field">Filtrar<select id="lf"></select></label>
      <label class="field">Video / idea<select id="lv"><option value="">Todos</option>${vidIds.map((v) => `<option ${S.libVid === v ? "selected" : ""}>${v}</option>`).join("")}</select></label></div>
    <div id="lib"></div></div>`;
  const fillFilter = () => {
    const opts = S.libTab === "videos" ? d.video_stages : d.image_groups;
    const counts = {}; (S.libTab === "videos" ? d.videos : d.images).forEach((x) => { const k = x.stage || x.group; counts[k] = (counts[k] || 0) + 1; });
    if (!opts[S.libFilter]) S.libFilter = "";
    $("#lf").innerHTML = `<option value="">Todo</option>` + Object.entries(opts).map(([k, v]) => `<option value="${k}" ${S.libFilter === k ? "selected" : ""}>${esc(v)} (${counts[k] || 0})</option>`).join("");
  };
  const draw = () => {
    const items = (S.libTab === "videos" ? d.videos : d.images).filter((x) => (!S.libFilter || (x.stage || x.group) === S.libFilter) && (!S.libVid || x.video_id === S.libVid));
    const el = $("#lib");
    if (!items.length) { el.innerHTML = emptyBox("No hay archivos con este filtro."); return; }
    el.innerHTML = `<div class="media-grid">${items.map((x, i) => `<div class="card media" data-i="${i}" tabindex="0" role="button" aria-label="${esc(x.name)}">
      <div class="thumb"><img loading="lazy" src="/thumb/${encPath(x.path)}" alt="">${x.type === "video" ? `<div class="play"><span>${ic("play")}</span></div>${x.duration ? `<span class="dur">${fmtDur(x.duration)}</span>` : ""}` : ""}</div>
      <div class="info"><div class="n" title="${esc(x.name)}">${esc(x.name)}</div>
        <div><span class="chip">${esc(x.stage_label || x.group_label)}</span></div>
        <div class="muted">${x.video_id ? esc(x.video_id) + " · " : ""}${fmtDate(x.created, false)}</div></div></div>`).join("")}</div>`;
    $$(".media", el).forEach((c) => { const o = () => mediaModal(items[+c.dataset.i]); c.onclick = o; c.onkeydown = (e) => { if (e.key === "Enter") o(); }; });
  };
  $$(".tab", view).forEach((t) => t.onclick = () => { S.libTab = t.dataset.t; S.libFilter = ""; history.replaceState(null, "", "#/biblioteca"); $$(".tab", view).forEach((x) => x.classList.toggle("active", x === t)); fillFilter(); draw(); });
  $("#lf").onchange = (e) => { S.libFilter = e.target.value; draw(); };
  $("#lv").onchange = (e) => { S.libVid = e.target.value; draw(); };
  fillFilter(); draw();
}

function mediaModal(x) {
  const isV = x.type === "video";
  const m = modal({
    title: esc(x.name), wide: true,
    body: `<div class="viewer"><div>${isV ? `<video controls autoplay playsinline preload="metadata" src="/media/${encPath(x.path)}"></video>` : `<img src="/media/${encPath(x.path)}" alt="${esc(x.name)}">`}</div>
      <div class="grid" style="gap:12px;align-content:start">
        <dl class="kv">
          <dt>Estado</dt><dd><span class="chip">${esc(x.stage_label || x.group_label)}</span>${x.status ? ` <span class="muted small">${esc(x.status)}</span>` : ""}</dd>
          <dt>Fecha</dt><dd>${fmtDate(x.created)}</dd>
          <dt>Idea / video</dt><dd>${x.idea ? `${esc(x.idea.id)} · ${esc(x.idea.title)}` : x.video_id ? esc(x.video_id) : "—"}${x.video_title && !x.idea ? ` · ${esc(x.video_title)}` : ""}</dd>
          <dt>Herramienta</dt><dd>${esc(x.tool)}${x.tool_inferred ? ` <span class="muted small" title="No hay registro de generación en la base: se infiere del nombre/ubicación del archivo">(inferida)</span>` : ""}</dd>
          <dt>Ubicación</dt><dd class="mono">${esc(x.path)}</dd>
          <dt>Formato</dt><dd>${esc(x.format)}${x.width ? ` · ${x.width}×${x.height}` : ""}${x.codec ? ` · ${esc(x.codec)}` : ""}${isV ? (x.audio ? " · con audio" : " · sin audio") : ""}</dd>
          ${isV ? `<dt>Duración</dt><dd>${x.duration ? fmtDur(x.duration) + ` (${num(x.duration, 2)} s)` : "—"}</dd>` : ""}
          <dt>Tamaño</dt><dd>${num(x.size_mb, 1)} MB</dd>
        </dl>
        <div style="display:flex;gap:8px;flex-wrap:wrap">
          <a class="btn" href="/media/${encPath(x.path)}" download>${ic("download")}Descargar</a>
          ${x.video_id ? `<button class="btn" id="mm-v">${ic("film")}Ver en producción</button>` : ""}
          ${isV && x.video_id ? `<button class="btn primary" id="mm-fb">${ic("chat")}Dejar feedback</button>` : ""}
        </div>
      </div></div>`,
  });
  const v = $("#mm-v", m.el); if (v) v.onclick = () => { m.close(); videoModal(x.video_id); };
  const f = $("#mm-fb", m.el); if (f) f.onclick = () => feedbackModal(x.video_id, x.path);
}

// ───────────────────────── APRENDIZAJE ─────────────────────────
const LEAN = { "te suele gustar": ["good", "thumbUp"], "tendés a rechazar": ["crit", "thumbDown"], neutral: ["neutral", "info"], "pocos datos": ["neutral", "clock"] };
async function renderLearning(view) {
  const p = await api("/api/learning");
  $("#topbar-actions").innerHTML = `<button class="btn" id="lr">${ic("refresh")}Recalcular</button>`;
  $("#lr").onclick = async (e) => { await act(e.currentTarget, () => api("/api/learning/refresh", {}), "Preferencias recalculadas"); route(); };
  const dims = Object.entries(p.dimensions).filter(([, d]) => d.items.length);
  view.innerHTML = `
    <div class="kpis">
      <div class="card kpi"><div class="label">Ideas decididas</div><div class="value">${num(p.decided)}</div></div>
      <div class="card kpi"><div class="label">Aprobadas</div><div class="value">${num(p.approved)}</div></div>
      <div class="card kpi"><div class="label">Rechazadas</div><div class="value">${num(p.rejected)}</div></div>
      <div class="card kpi"><div class="label">Feedback de videos</div><div class="value">${num((p.video_feedback || []).reduce((a, f) => a + f.pos + f.neu + f.neg, 0))}</div></div>
    </div>
    <div class="notice">${ic("info")}<p>Las tasas están suavizadas (prior Beta(1,1)) y sólo se marca una tendencia con al menos <b>${p.rules.min_sample}</b> decisiones y una diferencia de <b>${Math.round(p.rules.min_delta * 100)} pts</b> contra tu promedio. Rechazar una idea no prohíbe su categoría. Claude lee <span class="mono">analytics/PREFERENCES.md</span> antes de idear. Actualizado ${fmtDate(p.updated_at)}.</p></div>
    ${p.decided < p.rules.min_sample ? `<div class="notice warn">${ic("clock")}<p>Todavía hay muy pocas decisiones para sacar patrones. Aprobá o rechazá ideas y esto se va llenando.</p></div>` : ""}
    <div class="grid cols-2">${dims.map(([k, d]) => `<div class="card panel"><div class="panel-head"><h2>${esc(d.label)}</h2></div>
      <div class="legend"><span><i style="background:var(--s1)"></i>Aprobadas</span><span><i style="background:var(--s2)"></i>Rechazadas</span></div>
      ${d.items.map((it) => { const tot = Math.max(1, ...d.items.map((x) => x.approved + x.rejected)); const [c, i] = LEAN[it.lean] || LEAN.neutral;
        return `<div class="lrow" data-tip="${esc(it.label || it.value)}|${it.approved}|${it.rejected}|${Math.round(it.rate * 100)}">
          <span title="${esc(it.value)}">${esc(it.label || it.value)}</span>
          <div class="lbar">${it.approved ? `<div class="a" style="width:${(it.approved / tot) * 100}%"></div>` : ""}${it.rejected ? `<div class="r" style="width:${(it.rejected / tot) * 100}%"></div>` : ""}</div>
          <span class="badge ${c}">${ic(i)}${esc(it.lean)}</span></div>`; }).join("")}</div>`).join("") || emptyBox("Sin decisiones todavía.")}</div>
    <div class="grid cols-2">
      <div class="card panel"><div class="panel-head"><h2>Motivos de rechazo</h2></div>
        ${(p.rejection_reasons || []).length ? `<div class="feed">${p.rejection_reasons.map((r) => `<div class="item"><div class="when">${ic("x")}</div><div>${esc(r)}</div></div>`).join("")}</div>` : emptyBox("Todavía no rechazaste ideas con motivo.")}
        ${(p.rejection_terms || []).length ? `<p class="small"><b>Palabras frecuentes en lo rechazado:</b> ${p.rejection_terms.map((t) => `<span class="chip">${esc(t.term)} ×${t.n}</span>`).join(" ")}</p>` : ""}</div>
      <div class="card panel"><div class="panel-head"><h2>Pendientes parecidas a rechazadas</h2></div>
        ${(p.similar_to_rejected || []).length ? `<div class="feed">${p.similar_to_rejected.map((s) => `<div class="item"><div class="when">${esc(s.id)}</div><div>${esc(s.title)}<div class="note">se parece a ${esc(s.similar_to)} «${esc(s.similar_title)}» (${Math.round(s.score * 100)} %)${s.reason ? ` · motivo: ${esc(s.reason)}` : ""}</div></div></div>`).join("")}</div>` : emptyBox("Ninguna.")}</div>
      <div class="card panel"><div class="panel-head"><h2>Feedback de videos (resumen)</h2></div>
        ${(p.video_feedback || []).length ? `<div class="table-wrap"><table><thead><tr><th>Aspecto</th><th class="num">👍</th><th class="num">=</th><th class="num">👎</th><th>Último comentario</th></tr></thead><tbody>
          ${p.video_feedback.map((f) => `<tr><td>${esc(f.label)}</td><td class="num">${num(f.pos)}</td><td class="num">${num(f.neu)}</td><td class="num">${num(f.neg)}</td><td class="small">${esc((f.comments[0] || {}).comment || "")}</td></tr>`).join("")}</tbody></table></div>` : emptyBox("Sin feedback de videos todavía.")}</div>
      <div class="card panel"><div class="panel-head"><h2>Métricas de rendimiento</h2></div>
        ${p.metrics_rows ? `<p>${num(p.metrics_rows)} fila(s) de métricas cargadas.</p>` : emptyBox("Sin métricas cargadas.", "El aprendizaje por ahora sale sólo de tus decisiones y feedback.")}</div>
    </div>`;
  $$("[data-tip]", view).forEach((r) => {
    const [l, a, rj, rate] = r.dataset.tip.split("|");
    r.addEventListener("mousemove", (e) => showTip(e, tipRows(l, [{ color: "var(--s1)", label: "Aprobadas", value: a }, { color: "var(--s2)", label: "Rechazadas", value: rj }, { color: "transparent", label: "Tasa suavizada", value: rate + " %" }])));
    r.addEventListener("mouseleave", hideTip);
  });
}

// ───────────────────────── SISTEMA ─────────────────────────
async function renderSystem(view) {
  const [s, h] = await Promise.all([api("/api/system"), api("/api/history?limit=150")]);
  const hf = s.higgsfield || {};
  const stateBadge = (st) => /^funcionando|^disponible/.test(st) ? `<span class="badge good">${ic("check")}${esc(st)}</span>`
    : /requiere|no configurada|sin saldo/.test(st) ? `<span class="badge warn">${ic("alert")}${esc(st)}</span>` : `<span class="badge neutral">${ic("info")}${esc(st)}</span>`;
  $("#topbar-actions").innerHTML = `<button class="btn" id="bk">${ic("refresh")}Respaldar ahora</button><a class="btn primary" href="/api/export">${ic("download")}Exportar respaldo (.zip)</a>`;
  $("#bk").onclick = async (e) => { await act(e.currentTarget, () => api("/api/backup", {}), "Respaldo JSONL actualizado"); route(); };
  view.innerHTML = `
    <div class="grid cols-2">
      <div class="card panel"><div class="panel-head"><h2>Integraciones</h2></div>
        <div class="table-wrap"><table><tbody>${s.integrations.map((i) => `<tr><td>${esc(i.name)}</td><td>${stateBadge(i.state)}</td></tr>`).join("")}</tbody></table></div></div>
      <div class="card panel"><div class="panel-head"><h2>Higgsfield</h2><button class="btn sm" id="hfr">${ic("refresh")}Consultar</button></div>
        <dl class="kv"><dt>CLI</dt><dd>${hf.cli ? "instalada" : "no encontrada"}</dd><dt>Sesión</dt><dd>${hf.authenticated ? "iniciada" : "sin login (scripts/hf_login.sh)"}</dd>
          <dt>Cuenta</dt><dd>${esc(hf.workspace || "—")}</dd><dt>Créditos</dt><dd>${hf.credits == null ? "—" : num(hf.credits, 2)}</dd>
          <dt>Backend</dt><dd>${esc(s.generation_backend)}</dd><dt>Consultado</dt><dd>${s.higgsfield_checked_at ? fmtDate(s.higgsfield_checked_at) : "—"}</dd>
          ${hf.error ? `<dt>Error</dt><dd>${esc(hf.error)}</dd>` : ""}</dl>
        <h3>API de Claude (ideas)</h3>
        <dl class="kv"><dt>Estado</dt><dd>${s.claude_api.available ? "disponible" : esc(s.claude_api.reason)}</dd><dt>Modelo</dt><dd class="mono">${esc(s.claude_api.model)}</dd></dl>
        <h3>Presupuesto</h3>
        <dl class="kv"><dt>Gastado registrado</dt><dd>${usd(s.budget.spent_usd)}</dd><dt>Topes</dt><dd>por video ${usd(s.budget.limits.per_video)} · semana ${usd(s.budget.limits.per_week)} · mes ${usd(s.budget.limits.per_month)}</dd></dl>
        <h3>Respaldo</h3>
        <dl class="kv"><dt>Base</dt><dd class="mono">${esc(s.db)}</dd><dt>JSONL</dt><dd class="mono">${esc(s.backup.dir)} (${s.backup.files} archivos)</dd><dt>Último</dt><dd>${s.backup.last ? fmtDate(s.backup.last) : "—"}</dd></dl>
        <p class="muted small">El respaldo JSONL se versiona en git; si la base se borra, se reconstruye sola al arrancar.</p></div>
    </div>
    <div class="card panel"><div class="panel-head"><h2>Historial</h2><span class="muted small">últimos ${h.activity.length} eventos</span></div>
      <div class="table-wrap"><table><thead><tr><th>Fecha</th><th>Tipo</th><th>Ref.</th><th>Qué</th><th>Quién</th><th>Nota</th></tr></thead><tbody>
        ${h.activity.map((r) => `<tr><td style="white-space:nowrap">${fmtDate(r.at)}</td><td>${esc(KIND_LABEL[r.kind] || r.kind)}</td><td class="mono">${esc(r.ref)}</td><td>${esc(r.what)}</td><td>${esc(r.actor || "")}</td><td class="small">${esc(String(r.note || "").slice(-200))}</td></tr>`).join("")}
      </tbody></table></div></div>`;
  $("#hfr").onclick = async (e) => { await act(e.currentTarget, () => api("/api/system?refresh=1"), "Estado de Higgsfield actualizado"); route(); };
}

// ───────────────────────── arranque ─────────────────────────
// Los errores de acciones ya se mostraron como aviso: no ensuciar la consola con «promesa rechazada».
window.addEventListener("unhandledrejection", (e) => { if (e.reason && e.reason.shown) e.preventDefault(); });

async function boot() {
  $("#menu-btn").onclick = () => document.body.classList.toggle("nav-open");
  $("#scrim").onclick = () => document.body.classList.remove("nav-open");
  buildNav();
  try { S.meta = await api("/api/meta"); }
  catch (e) { $("#view").innerHTML = `<div class="notice crit">${ic("alert")}<p>No hay conexión con el servidor del dashboard (${esc(e.message)}). Arrancalo con <span class="mono">python -m studio dashboard</span>.</p></div>`; return; }
  $("#side-foot").innerHTML = `<span>Datos locales · ${esc(S.meta.character)}</span><span>Nada se publica ni gasta créditos sin tu OK.</span>`;
  window.addEventListener("hashchange", route);
  route();
}
boot();
