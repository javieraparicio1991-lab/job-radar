const I18N = {
  es: {
    tagline: "Panel local de candidaturas",
    new_app: "+ Candidatura",
    new_rec: "+ Recomendación",
    summary_title: "Resumen",
    tiers_title: "Equilibrio 3 niveles",
    quick_filter: "Filtrar por nivel",
    tier_all: "Todos los niveles",
    tier_1: "Nivel 1 · Ambicioso",
    tier_2: "Nivel 2 · Intermedio",
    tier_3: "Nivel 3 · Puente",
    tab_apps: "Candidaturas",
    tab_chat: "Chat Agente",
    tab_eval: "Evaluar oferta",
    chat_title: "Chat con tu Agente",
    clear_chat: "Limpiar chat",
    send: "Enviar",
    tab_recs: "Recomendaciones",
    tab_archived: "Descartadas",
    tab_profile: "Perfil & CVs",
    tab_radar: "Agente & Rastreo",
    eval_title: "Evaluador honesto de ofertas",
    eval_sub: "Pega la descripción completa de una oferta para analizar si encajas de verdad (sin adornos), qué te falta y qué CV usar.",
    eval_save_btn: "Guardar para evaluar",
    eval_copy_btn: "Copiar prompt honesto para Gemini / Claude",
    linkedin_title: "Perfil de LinkedIn (PDF)",
    linkedin_sub: "Sube el PDF exportado desde tu LinkedIn (Más → Guardar en PDF) para que el agente conozca toda tu trayectoria.",
    upload_pdf: "Subir PDF de LinkedIn",
    cv_lib_title: "Librería de CVs (variantes)",
    cv_lib_sub: "Guarda tus distintas versiones de CV (PDF, TXT o MD) para que el agente elija la mejor o sugiera retoques por oferta.",
    upload_cv: "+ Añadir CV a la librería",
    md_profile_title: "Resumen y objetivos (mi_perfil.md)",
    md_profile_sub: "Editable en cualquier momento; es privado y nunca se sube a GitHub.",
    agent_cfg_title: "Configuración del agente proactivo",
    agent_cfg_sub: "Define cada cuánto revisar Gmail y plataformas, y el nivel de honestidad al evaluarte.",
    save_changes: "Guardar",
    radar_title: "Perfiles de rastreo",
    radar_sub: "Palabras clave, países y plataformas para que tu agente revise ofertas cada día.",
    new_profile: "+ Nuevo perfil",
    prompt_summary: "Ver prompt diario para Gemini / Claude",
    copy_prompt: "Copiar prompt",
    copied: "Copiado",
    search_ph: "Buscar puesto o empresa...",
    country_ph: "País...",
    kpi_sent: "Enviadas",
    kpi_pending: "Pendientes",
    kpi_progress: "En proceso",
    kpi_stale: "Sin resp. +14d",
    rate_suffix: "respuesta",
    empty_apps: "No hay candidaturas activas que coincidan.",
    empty_archived: "No hay candidaturas descartadas o rechazadas.",
    empty_recs: "No hay recomendaciones pendientes en el buzón.",
    empty_profiles: "Aún no hay perfiles de rastreo.",
    today: "hoy",
    days_ago: (d) => (d === 0 ? "Hoy" : `Hace ${d} día${d === 1 ? "" : "s"}`),
    promote_btn: "Pasar a candidaturas enviadas",
    touch_btn: "Marcar contacto hoy",
    open_offer: "Abrir oferta ↗",
    sec_ratings: "Valoraciones",
    sec_details: "Detalles",
    sec_ai: "Análisis IA",
    sec_notes: "Notas personales",
    lbl_interest: "Interés",
    lbl_company: "Empresa",
    lbl_fit: "Encaje",
    lbl_salary: "Salario",
    lbl_last_contact: "Último contacto",
    lbl_applied: "Fecha de envío",
    lbl_last_email: "Último email",
    unspecified: "Sin especificar",
    edit: "Editar",
    delete: "Eliminar",
    discard: "Descartar",
    pause: "Pausar",
    activate: "Activar",
    confirm_delete: "¿Eliminar este registro?",
    confirm_delete_profile: "¿Eliminar este perfil?",
    ghost_short: "Fantasma",
    review_short: "Revisar",
    tiers: { ambicioso: "Ambicioso", intermedio: "Intermedio", puente: "Puente" },
    statuses: {
      recomendada: "Recomendada",
      pendiente: "Pendiente",
      respondida: "Respondida",
      entrevista: "Entrevista",
      oferta: "Oferta",
      rechazada: "Rechazada",
      ghosting: "Ghosting",
      descartada: "Descartada",
    },
    flags: { fiable: "Fiable", precaucion: "Precaución", fantasma: "Posible fantasma" },
    diags: {
      buen_encaje: "Buen encaje",
      stretch: "Stretch",
      sobrecualificado: "Sobrecualificado",
      faltan_requisitos: "Faltan requisitos",
    },
  },
  en: {
    tagline: "Local job application hub",
    new_app: "+ Application",
    new_rec: "+ Recommendation",
    summary_title: "Overview",
    tiers_title: "3-Tier Balance",
    quick_filter: "Filter by tier",
    tier_all: "All tiers",
    tier_1: "Tier 1 · Stretch",
    tier_2: "Tier 2 · Target",
    tier_3: "Tier 3 · Bridge",
    tab_apps: "Applications",
    tab_chat: "Agent Chat",
    tab_eval: "Evaluate job",
    chat_title: "Chat with your Agent",
    clear_chat: "Clear chat",
    send: "Send",
    tab_recs: "Recommendations",
    tab_archived: "Archived",
    tab_profile: "Profile & CVs",
    tab_radar: "Agent & Radar",
    eval_title: "Honest job fit evaluator",
    eval_sub: "Paste a full job description to get a realistic, no-fluff verdict on your odds, gaps, and which CV variant to use.",
    eval_save_btn: "Save for evaluation",
    eval_copy_btn: "Copy honest prompt for Gemini / Claude",
    linkedin_title: "LinkedIn Profile (PDF)",
    linkedin_sub: "Upload your LinkedIn PDF export (More → Save to PDF) so the agent understands your full background.",
    upload_pdf: "Upload LinkedIn PDF",
    cv_lib_title: "CV Library (variants)",
    cv_lib_sub: "Store multiple CV versions (PDF, TXT, or MD) so the agent picks the best fit or suggests tailored edits.",
    upload_cv: "+ Add CV to library",
    md_profile_title: "Summary & goals (mi_perfil.md)",
    md_profile_sub: "Editable anytime; stays local and is never pushed to GitHub.",
    agent_cfg_title: "Proactive agent settings",
    agent_cfg_sub: "Configure check frequency for Gmail & job boards, plus strict honesty mode.",
    save_changes: "Save",
    radar_title: "Search Profiles",
    radar_sub: "Keywords, target countries, and platforms for your AI agent to scan daily.",
    new_profile: "+ New profile",
    prompt_summary: "View daily prompt for Gemini / Claude",
    copy_prompt: "Copy prompt",
    copied: "Copied",
    search_ph: "Search role or company...",
    country_ph: "Country...",
    kpi_sent: "Sent",
    kpi_pending: "Pending",
    kpi_progress: "In progress",
    kpi_stale: "No reply +14d",
    rate_suffix: "reply rate",
    empty_apps: "No active applications match.",
    empty_archived: "No rejected or discarded applications.",
    empty_recs: "No pending AI recommendations.",
    empty_profiles: "No search profiles configured yet.",
    today: "today",
    days_ago: (d) => (d === 0 ? "Today" : `${d} day${d === 1 ? "" : "s"} ago`),
    promote_btn: "Move to sent applications",
    touch_btn: "Mark contact today",
    open_offer: "Open listing ↗",
    sec_ratings: "Ratings",
    sec_details: "Details",
    sec_ai: "AI Analysis",
    sec_notes: "Personal Notes",
    lbl_interest: "Interest",
    lbl_company: "Company",
    lbl_fit: "Fit",
    lbl_salary: "Salary",
    lbl_last_contact: "Last contact",
    lbl_applied: "Applied date",
    lbl_last_email: "Last email",
    unspecified: "Unspecified",
    edit: "Edit",
    delete: "Delete",
    discard: "Discard",
    pause: "Pause",
    activate: "Activate",
    confirm_delete: "Delete this entry?",
    confirm_delete_profile: "Delete this search profile?",
    ghost_short: "Ghost",
    review_short: "Review",
    tiers: { ambicioso: "Stretch", intermedio: "Target", puente: "Bridge" },
    statuses: {
      recomendada: "Recommended",
      pendiente: "Pending",
      respondida: "Replied",
      entrevista: "Interview",
      oferta: "Offer",
      rechazada: "Rejected",
      ghosting: "Ghosted",
      descartada: "Discarded",
    },
    flags: { fiable: "Trusted", precaucion: "Caution", fantasma: "Possible ghost" },
    diags: {
      buen_encaje: "Strong fit",
      stretch: "Stretch",
      sobrecualificado: "Overqualified",
      faltan_requisitos: "Missing skills",
    },
  },
};

const ARCHIVED_STATUSES = new Set(["rechazada", "descartada", "ghosting"]);

let lang = localStorage.getItem("job_radar_lang") || "es";
let allApps = [];
let allRecs = [];
let allProfiles = [];
let allEvals = [];
let allCvs = [];
let chatHistory = [];
let userProfile = null;
let agentConfig = null;
let lastStats = null;
let currentDrawerId = null;

function t(key) {
  return I18N[lang][key] ?? key;
}

function esc(str) {
  return String(str ?? "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

function companyInitials(name) {
  const clean = String(name || "?").replace(/[^a-zA-Z0-9\s]/g, " ").trim();
  const words = clean.split(/\s+/).filter(Boolean);
  if (!words.length) return "?";
  if (words.length === 1) return words[0].slice(0, 2).toUpperCase();
  return (words[0][0] + words[1][0]).toUpperCase();
}

function avatarColorClass(name) {
  let hash = 0;
  const s = String(name || "");
  for (let i = 0; i < s.length; i++) hash = (hash * 31 + s.charCodeAt(i)) % 6;
  return `av-${Math.abs(hash)}`;
}

function applyStaticTranslations() {
  document.documentElement.lang = lang;
  document.getElementById("btn-lang").textContent = lang === "es" ? "EN" : "ES";
  document.querySelectorAll("[data-i18n]").forEach((el) => {
    const key = el.dataset.i18n;
    if (I18N[lang][key]) el.textContent = I18N[lang][key];
  });
  document.getElementById("filter-search").placeholder = t("search_ph");
  document.getElementById("arch-filter-search").placeholder = t("search_ph");
  document.getElementById("filter-country").placeholder = t("country_ph");
  document.getElementById("rec-filter-country").placeholder = t("country_ph");
}

function waitLabel(item) {
  const days = item.days_since_contact;
  if (days === null || days === undefined) return "";
  let cls = "wait-text";
  if (item.status === "pendiente") {
    if (days >= 14) cls += " wait-danger";
    else if (days >= 7) cls += " wait-warn";
  }
  return `<span class="${cls}">${days === 0 ? t("today") : days + "d"}</span>`;
}

async function api(path, options = {}) {
  const res = await fetch(path, {
    headers: { "Content-Type": "application/json", ...(options.headers || {}) },
    ...options,
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: res.statusText }));
    throw new Error(err.detail || "Request error");
  }
  return res.json();
}

async function loadAll() {
  const [stats, apps, recs, profiles, evals, cvs, prof, cfg, chat] = await Promise.all([
    api("/api/stats"),
    api("/api/opportunities?view=applications"),
    api("/api/opportunities?view=recommendations"),
    api("/api/search-profiles"),
    api("/api/evaluations"),
    api("/api/cvs"),
    api("/api/profile"),
    api("/api/agent-config"),
    api("/api/chat"),
  ]);

  lastStats = stats;
  allApps = apps;
  allRecs = recs;
  allProfiles = profiles;
  allEvals = evals;
  allCvs = cvs;
  userProfile = prof;
  agentConfig = cfg;
  chatHistory = chat;

  renderEverything();
}

function renderEverything() {
  applyStaticTranslations();
  if (lastStats) renderSidebar(lastStats);

  const activeApps = allApps.filter((a) => !ARCHIVED_STATUSES.has(a.status));
  const archivedApps = allApps.filter((a) => ARCHIVED_STATUSES.has(a.status));

  document.getElementById("badge-apps").textContent = activeApps.length;
  document.getElementById("badge-evals").textContent = allEvals.length;
  document.getElementById("badge-recs").textContent = allRecs.length;
  document.getElementById("badge-archived").textContent = archivedApps.length;
  document.getElementById("badge-cvs").textContent = allCvs.length;
  document.getElementById("badge-profiles").textContent = allProfiles.length;

  renderApplications();
  renderChat();
  renderEvaluations();
  renderRecommendations();
  renderArchived();
  renderProfileAndCvs();
  renderAgentConfig();
  renderProfiles();

  if (currentDrawerId) {
    const updated = [...allApps, ...allRecs].find((x) => x.id === currentDrawerId);
    if (updated) renderDrawer(updated);
    else closeDrawer();
  }
}

function renderSidebar(s) {
  document.getElementById("summary-rate").textContent = `${s.response_rate_pct}% ${t("rate_suffix")}`;

  document.getElementById("kpi-grid").innerHTML = `
    <div class="kpi-tile">
      <div class="kpi-num">${s.total_applications}</div>
      <div class="kpi-lbl">${t("kpi_sent")}</div>
    </div>
    <div class="kpi-tile">
      <div class="kpi-num">${s.pending}</div>
      <div class="kpi-lbl">${t("kpi_pending")}</div>
    </div>
    <div class="kpi-tile">
      <div class="kpi-num good">${s.in_progress}</div>
      <div class="kpi-lbl">${t("kpi_progress")}</div>
    </div>
    <div class="kpi-tile">
      <div class="kpi-num ${s.stale_pending_14d > 0 ? "warn" : ""}">${s.stale_pending_14d}</div>
      <div class="kpi-lbl">${t("kpi_stale")}</div>
    </div>
  `;

  const active = allApps.filter((a) => !ARCHIVED_STATUSES.has(a.status));
  const totalActive = Math.max(1, active.length);
  const counts = { ambicioso: 0, intermedio: 0, puente: 0 };
  active.forEach((a) => {
    if (counts[a.tier] !== undefined) counts[a.tier]++;
  });

  document.getElementById("tier-bars").innerHTML = ["ambicioso", "intermedio", "puente"]
    .map((tier) => {
      const pct = Math.round((counts[tier] / totalActive) * 100);
      return `
        <div class="tier-bar-row">
          <div class="tier-bar-meta">
            <span>${I18N[lang].tiers[tier]}</span>
            <strong>${counts[tier]}</strong>
          </div>
          <div class="tier-track">
            <div class="tier-fill fill-${tier}" style="width:${pct}%"></div>
          </div>
        </div>
      `;
    })
    .join("");
}

function renderRow(item, isRec = false) {
  const ghostAlert =
    item.company_flag === "fantasma"
      ? `<span class="tag flag-fantasma">${t("ghost_short")}</span>`
      : item.company_flag === "precaucion"
      ? `<span class="tag flag-precaucion">${t("review_short")}</span>`
      : "";

  const sub = [item.country, item.channel, item.salary_range].filter(Boolean).join(" · ");
  const tierLbl = I18N[lang].tiers[item.tier] || item.tier;
  const statusLbl = I18N[lang].statuses[item.status] || item.status;
  const diagLbl = I18N[lang].diags[item.fit_diagnosis] || item.fit_diagnosis;

  const right = isRec
    ? `
      ${ghostAlert}
      <span class="tag tier-${esc(item.tier)}">${esc(tierLbl)}</span>
      <span class="tag status-recomendada">${esc(diagLbl)}</span>
      <span class="chevron">›</span>
    `
    : `
      ${ghostAlert}
      <span class="tag tier-${esc(item.tier)}">${esc(tierLbl)}</span>
      <span class="tag status-${esc(item.status)}">${esc(statusLbl)}</span>
      ${waitLabel(item)}
      <span class="chevron">›</span>
    `;

  return `
    <div class="row-item" onclick="openDrawer(${item.id})">
      <div class="row-left">
        <div class="company-avatar ${avatarColorClass(item.company)}">${esc(companyInitials(item.company))}</div>
        <div class="row-main">
          <div class="row-company">${esc(item.company)}</div>
          <div class="row-title">${esc(item.title)}</div>
          ${sub ? `<div class="row-sub">${esc(sub)}</div>` : ""}
        </div>
      </div>
      <div class="row-right">${right}</div>
    </div>
  `;
}

function renderApplications() {
  const q = document.getElementById("filter-search").value.trim().toLowerCase();
  const tier = document.getElementById("filter-tier").value;
  const status = document.getElementById("filter-status").value;
  const country = document.getElementById("filter-country").value.trim().toLowerCase();

  const filtered = allApps.filter((a) => {
    if (ARCHIVED_STATUSES.has(a.status)) return false;
    if (tier && a.tier !== tier) return false;
    if (status && a.status !== status) return false;
    if (country && !(a.country || "").toLowerCase().includes(country)) return false;
    if (q) {
      const hay = `${a.title} ${a.company} ${a.notes} ${a.ai_summary}`.toLowerCase();
      if (!hay.includes(q)) return false;
    }
    return true;
  });

  const el = document.getElementById("applications-list");
  if (!filtered.length) {
    el.innerHTML = `<div class="empty">${t("empty_apps")}</div>`;
    return;
  }
  el.innerHTML = filtered.map((a) => renderRow(a, false)).join("");
}

function renderArchived() {
  const q = document.getElementById("arch-filter-search").value.trim().toLowerCase();
  const status = document.getElementById("arch-filter-status").value;

  const filtered = allApps.filter((a) => {
    if (!ARCHIVED_STATUSES.has(a.status)) return false;
    if (status && a.status !== status) return false;
    if (q) {
      const hay = `${a.title} ${a.company} ${a.notes} ${a.ai_summary}`.toLowerCase();
      if (!hay.includes(q)) return false;
    }
    return true;
  });

  const el = document.getElementById("archived-list");
  if (!filtered.length) {
    el.innerHTML = `<div class="empty">${t("empty_archived")}</div>`;
    return;
  }
  el.innerHTML = filtered.map((a) => renderRow(a, false)).join("");
}

function renderRecommendations() {
  const tier = document.getElementById("rec-filter-tier").value;
  const country = document.getElementById("rec-filter-country").value.trim().toLowerCase();

  const filtered = allRecs.filter((r) => {
    if (tier && r.tier !== tier) return false;
    if (country && !(r.country || "").toLowerCase().includes(country)) return false;
    return true;
  });

  const el = document.getElementById("recommendations-list");
  if (!filtered.length) {
    el.innerHTML = `<div class="empty">${t("empty_recs")}</div>`;
    return;
  }
  el.innerHTML = filtered.map((r) => renderRow(r, true)).join("");
}

function renderProfiles() {
  const el = document.getElementById("profiles-list");
  if (!allProfiles.length) {
    el.innerHTML = `<div class="empty">${t("empty_profiles")}</div>`;
  } else {
    el.innerHTML = allProfiles
      .map(
        (p) => `
      <div class="row-item" style="cursor:default">
        <div class="row-main">
          <div class="row-company" style="display:flex;align-items:center;gap:0.45rem;flex-wrap:wrap">
            ${esc(p.name)}
            <span class="tag tier-${esc(p.tier)}">${esc(I18N[lang].tiers[p.tier] || p.tier)}</span>
          </div>
          <div class="row-sub">
            ${esc(p.keywords || "—")} · ${esc(p.countries || "—")} · ${esc(p.platforms || "")}
          </div>
        </div>
        <div class="row-right">
          <button class="btn btn-ghost btn-sm" onclick="toggleProfile(${p.id}, ${!p.active})">
            ${p.active ? t("pause") : t("activate")}
          </button>
          <button class="btn btn-danger btn-sm" onclick="removeProfile(${p.id})">${t("delete")}</button>
        </div>
      </div>
    `
      )
      .join("");
  }

  const active = allProfiles.filter((p) => p.active);
  const lines = active.map(
    (p) =>
      `- [${I18N[lang].tiers[p.tier] || p.tier}] ${p.name}: "${p.keywords}" (${p.countries} / ${p.platforms}). ${p.notes || ""}`
  );
  document.getElementById("daily-prompt").textContent =
    lang === "es"
      ? `Lee mi perfil local (mi_perfil.md) y mis perfiles de rastreo en Job Radar.
Busca ofertas recientes en estos 3 niveles:
${lines.length ? lines.join("\n") : "- (Añade tus perfiles de rastreo)"}

Guarda las interesantes con guardar_recomendacion indicando:
1. Nivel (ambicioso / intermedio / puente) y salario estimado.
2. Fiabilidad de empresa (fiable / precaucion / fantasma).
3. Diagnóstico de encaje (buen_encaje / stretch / sobrecualificado / faltan_requisitos) y qué me falta o si estoy sobrecualificado.`
      : `Read my local profile (mi_perfil.md) and active search profiles in Job Radar.
Scan recent openings across these 3 tiers:
${lines.length ? lines.join("\n") : "- (Add your search profiles)"}

Save strong matches via guardar_recomendacion including:
1. Tier (ambicioso / intermedio / puente) and estimated salary.
2. Company reliability flag (fiable / precaucion / fantasma).
3. Fit diagnosis (buen_encaje / stretch / sobrecualificado / faltan_requisitos) explaining missing skills or overqualification.`;
}

/* --- DETAIL DRAWER --- */
window.openDrawer = (id) => {
  const item = [...allApps, ...allRecs].find((x) => x.id === id);
  if (!item) return;
  currentDrawerId = id;
  renderDrawer(item);
  document.getElementById("drawer-backdrop").classList.remove("hidden");
  document.getElementById("detail-drawer").classList.remove("hidden");
};

function closeDrawer() {
  currentDrawerId = null;
  document.getElementById("drawer-backdrop").classList.add("hidden");
  document.getElementById("detail-drawer").classList.add("hidden");
}

function renderDrawer(item) {
  const isRec = item.status === "recomendada";

  document.getElementById("drawer-tier").innerHTML = `
    <span class="tag tier-${esc(item.tier)}">${esc(I18N[lang].tiers[item.tier] || item.tier)}</span>
    <span class="tag status-${esc(item.status)}">${esc(I18N[lang].statuses[item.status] || item.status)}</span>
  `;
  document.getElementById("drawer-title").textContent = item.company;
  document.getElementById("drawer-subtitle").textContent = [
    item.title,
    item.country,
    item.channel,
  ]
    .filter(Boolean)
    .join(" · ");

  const statusControls = isRec
    ? `<button class="btn btn-primary" onclick="promoteRec(${item.id})">${t("promote_btn")}</button>`
    : `
      <select class="btn btn-ghost" onchange="quickStatus(${item.id}, this.value)">
        ${["pendiente", "respondida", "entrevista", "oferta", "rechazada", "ghosting", "descartada"]
          .map(
            (st) =>
              `<option value="${st}" ${item.status === st ? "selected" : ""}>${I18N[lang].statuses[st]}</option>`
          )
          .join("")}
      </select>
      <button class="btn btn-ghost" onclick="touchContact(${item.id})">${t("touch_btn")}</button>
    `;

  const urlLink = item.url
    ? `<a class="btn btn-ghost btn-sm" href="${esc(item.url)}" target="_blank" rel="noopener">${t("open_offer")}</a>`
    : "";

  const daysTxt =
    item.days_since_contact !== null && item.days_since_contact !== undefined
      ? I18N[lang].days_ago(item.days_since_contact)
      : "—";

  document.getElementById("drawer-body").innerHTML = `
    <div class="drawer-controls">
      ${statusControls}
      ${urlLink}
    </div>

    <div>
      <div class="drawer-section-title">${t("sec_ratings")}</div>
      <div class="metrics-3">
        <div class="metric-box">
          <div class="label">${t("lbl_interest")}</div>
          <div class="val">${item.interest_score} / 5</div>
        </div>
        <div class="metric-box">
          <div class="label">${t("lbl_company")}</div>
          <div class="val">${item.company_score} / 5</div>
          <div class="sub"><span class="tag flag-${esc(item.company_flag)}">${esc(I18N[lang].flags[item.company_flag] || item.company_flag)}</span></div>
        </div>
        <div class="metric-box">
          <div class="label">${t("lbl_fit")}</div>
          <div class="val">${item.fit_score} / 5</div>
          <div class="sub">${esc(I18N[lang].diags[item.fit_diagnosis] || item.fit_diagnosis)}</div>
        </div>
      </div>
    </div>

    <div>
      <div class="drawer-section-title">${t("sec_details")}</div>
      <div class="meta-grid">
        <div><span>${t("lbl_salary")}</span>${esc(item.salary_range || t("unspecified"))}</div>
        <div><span>${t("lbl_last_contact")}</span>${daysTxt}</div>
        <div><span>${t("lbl_applied")}</span>${esc(item.applied_at || "—")}</div>
        <div><span>${t("lbl_last_email")}</span>${esc(item.last_contact_at || "—")}</div>
      </div>
    </div>

    ${
      item.ai_summary
        ? `<div>
            <div class="drawer-section-title">${t("sec_ai")}</div>
            <div class="info-block">${esc(item.ai_summary)}</div>
          </div>`
        : ""
    }

    ${
      item.notes
        ? `<div>
            <div class="drawer-section-title">${t("sec_notes")}</div>
            <div class="info-block">${esc(item.notes)}</div>
          </div>`
        : ""
    }
  `;

  document.getElementById("drawer-footer").innerHTML = `
    <button class="btn btn-ghost" onclick="openEdit(${item.id})">${t("edit")}</button>
    <button class="btn btn-danger" onclick="removeOpp(${item.id})">${isRec ? t("discard") : t("delete")}</button>
  `;
}

/* --- SIDEBAR QUICK TIER FILTER --- */
document.querySelectorAll("[data-quick-tier]").forEach((btn) => {
  btn.addEventListener("click", () => {
    const val = btn.dataset.quickTier;
    document.querySelectorAll("[data-quick-tier]").forEach((b) => b.classList.remove("active"));
    btn.classList.add("active");
    document.getElementById("filter-tier").value = val;
    document.getElementById("rec-filter-tier").value = val;
    renderApplications();
    renderRecommendations();
  });
});

document.getElementById("btn-lang").addEventListener("click", () => {
  lang = lang === "es" ? "en" : "es";
  localStorage.setItem("job_radar_lang", lang);
  renderEverything();
});

document.getElementById("close-drawer").addEventListener("click", closeDrawer);
document.getElementById("drawer-backdrop").addEventListener("click", closeDrawer);
document.addEventListener("keydown", (e) => {
  if (e.key === "Escape") closeDrawer();
});

/* --- ACTIONS --- */
window.quickStatus = async (id, status) => {
  const today = new Date().toISOString().slice(0, 10);
  await api(`/api/opportunities/${id}`, {
    method: "PATCH",
    body: JSON.stringify({ status, last_contact_at: today }),
  });
  await loadAll();
};

window.touchContact = async (id) => {
  const today = new Date().toISOString().slice(0, 10);
  await api(`/api/opportunities/${id}`, {
    method: "PATCH",
    body: JSON.stringify({ last_contact_at: today }),
  });
  await loadAll();
};

window.promoteRec = async (id) => {
  const today = new Date().toISOString().slice(0, 10);
  await api(`/api/opportunities/${id}`, {
    method: "PATCH",
    body: JSON.stringify({ status: "pendiente", applied_at: today, last_contact_at: today }),
  });
  await loadAll();
};

window.removeOpp = async (id) => {
  if (!confirm(t("confirm_delete"))) return;
  await api(`/api/opportunities/${id}`, { method: "DELETE" });
  closeDrawer();
  await loadAll();
};

window.toggleProfile = async (id, active) => {
  await api(`/api/search-profiles/${id}`, {
    method: "PATCH",
    body: JSON.stringify({ active }),
  });
  await loadAll();
};

window.removeProfile = async (id) => {
  if (!confirm(t("confirm_delete_profile"))) return;
  await api(`/api/search-profiles/${id}`, { method: "DELETE" });
  await loadAll();
};

/* --- MODALS --- */
const modalOpp = document.getElementById("modal-opp");
const formOpp = document.getElementById("form-opp");

function openNewOpp(defaultStatus = "pendiente") {
  formOpp.reset();
  document.getElementById("opp-id").value = "";
  document.getElementById("opp-status").value = defaultStatus;
  document.getElementById("scrape-status").textContent = "";
  const today = new Date().toISOString().slice(0, 10);
  document.getElementById("opp-applied").value = defaultStatus === "recomendada" ? "" : today;
  document.getElementById("opp-last-contact").value = defaultStatus === "recomendada" ? "" : today;
  document.getElementById("modal-opp-title").textContent =
    defaultStatus === "recomendada" ? t("new_rec") : t("new_app");
  modalOpp.showModal();
}

window.openEdit = (id) => {
  const item = [...allApps, ...allRecs].find((x) => x.id === id);
  if (!item) return;
  document.getElementById("opp-id").value = item.id;
  document.getElementById("opp-url").value = item.url || "";
  document.getElementById("opp-title").value = item.title || "";
  document.getElementById("opp-company").value = item.company || "";
  document.getElementById("opp-country").value = item.country || "";
  document.getElementById("opp-channel").value = item.channel || "";
  document.getElementById("opp-tier").value = item.tier || "intermedio";
  document.getElementById("opp-status").value = item.status || "pendiente";
  document.getElementById("opp-salary").value = item.salary_range || "";
  document.getElementById("opp-applied").value = item.applied_at || "";
  document.getElementById("opp-last-contact").value = item.last_contact_at || "";
  document.getElementById("opp-interest").value = item.interest_score || 3;
  document.getElementById("opp-company-score").value = item.company_score || 3;
  document.getElementById("opp-company-flag").value = item.company_flag || "fiable";
  document.getElementById("opp-fit-score").value = item.fit_score || 3;
  document.getElementById("opp-fit-diagnosis").value = item.fit_diagnosis || "buen_encaje";
  document.getElementById("opp-ai-summary").value = item.ai_summary || "";
  document.getElementById("opp-notes").value = item.notes || "";
  document.getElementById("scrape-status").textContent = "";
  document.getElementById("modal-opp-title").textContent = t("edit");
  modalOpp.showModal();
};

document.getElementById("btn-new-app").addEventListener("click", () => openNewOpp("pendiente"));
document.getElementById("btn-new-rec").addEventListener("click", () => openNewOpp("recomendada"));
document.getElementById("close-modal-opp").addEventListener("click", () => modalOpp.close());
document.getElementById("cancel-modal-opp").addEventListener("click", () => modalOpp.close());

document.getElementById("btn-scrape").addEventListener("click", async () => {
  const url = document.getElementById("opp-url").value.trim();
  const statusEl = document.getElementById("scrape-status");
  if (!url) {
    statusEl.textContent = lang === "es" ? "Pega primero una URL." : "Paste a URL first.";
    return;
  }
  statusEl.textContent = lang === "es" ? "Extrayendo..." : "Extracting...";
  try {
    const data = await api("/api/scrape", { method: "POST", body: JSON.stringify({ url }) });
    if (data.title && !document.getElementById("opp-title").value) {
      document.getElementById("opp-title").value = data.title;
    }
    if (data.company && !document.getElementById("opp-company").value) {
      document.getElementById("opp-company").value = data.company;
    }
    if (data.country && !document.getElementById("opp-country").value) {
      document.getElementById("opp-country").value = data.country;
    }
    if (data.channel) document.getElementById("opp-channel").value = data.channel;
    statusEl.textContent = lang === "es" ? "Datos extraídos." : "Extracted.";
  } catch (err) {
    statusEl.textContent = err.message;
  }
});

formOpp.addEventListener("submit", async (e) => {
  e.preventDefault();
  const id = document.getElementById("opp-id").value;
  const payload = {
    url: document.getElementById("opp-url").value,
    title: document.getElementById("opp-title").value,
    company: document.getElementById("opp-company").value,
    country: document.getElementById("opp-country").value,
    channel: document.getElementById("opp-channel").value,
    tier: document.getElementById("opp-tier").value,
    status: document.getElementById("opp-status").value,
    salary_range: document.getElementById("opp-salary").value,
    applied_at: document.getElementById("opp-applied").value,
    last_contact_at: document.getElementById("opp-last-contact").value,
    interest_score: Number(document.getElementById("opp-interest").value),
    company_score: Number(document.getElementById("opp-company-score").value),
    company_flag: document.getElementById("opp-company-flag").value,
    fit_score: Number(document.getElementById("opp-fit-score").value),
    fit_diagnosis: document.getElementById("opp-fit-diagnosis").value,
    ai_summary: document.getElementById("opp-ai-summary").value,
    notes: document.getElementById("opp-notes").value,
  };

  if (id) {
    await api(`/api/opportunities/${id}`, { method: "PATCH", body: JSON.stringify(payload) });
  } else {
    await api("/api/opportunities", { method: "POST", body: JSON.stringify(payload) });
  }
  modalOpp.close();
  await loadAll();
});

const modalProfile = document.getElementById("modal-profile");
document.getElementById("btn-new-profile").addEventListener("click", () => {
  document.getElementById("form-profile").reset();
  modalProfile.showModal();
});
document.getElementById("close-modal-profile").addEventListener("click", () => modalProfile.close());
document.getElementById("cancel-modal-profile").addEventListener("click", () => modalProfile.close());

document.getElementById("form-profile").addEventListener("submit", async (e) => {
  e.preventDefault();
  await api("/api/search-profiles", {
    method: "POST",
    body: JSON.stringify({
      name: document.getElementById("prof-name").value,
      tier: document.getElementById("prof-tier").value,
      keywords: document.getElementById("prof-keywords").value,
      countries: document.getElementById("prof-countries").value,
      platforms: document.getElementById("prof-platforms").value,
      notes: document.getElementById("prof-notes").value,
    }),
  });
  modalProfile.close();
  await loadAll();
});

document.getElementById("btn-copy-prompt").addEventListener("click", async () => {
  const txt = document.getElementById("daily-prompt").textContent;
  await navigator.clipboard.writeText(txt);
  const btn = document.getElementById("btn-copy-prompt");
  btn.textContent = t("copied");
  setTimeout(() => (btn.textContent = t("copy_prompt")), 1500);
});

document.querySelectorAll(".tab").forEach((btn) => {
  btn.addEventListener("click", () => {
    document.querySelectorAll(".tab").forEach((b) => b.classList.remove("active"));
    document.querySelectorAll(".tab-panel").forEach((p) => p.classList.remove("active"));
    btn.classList.add("active");
    document.getElementById(`panel-${btn.dataset.tab}`).classList.add("active");
  });
});

["filter-search", "filter-tier", "filter-status", "filter-country"].forEach((id) => {
  document.getElementById(id).addEventListener("input", renderApplications);
});
["arch-filter-search", "arch-filter-status"].forEach((id) => {
  document.getElementById(id).addEventListener("input", renderArchived);
});
["rec-filter-tier", "rec-filter-country"].forEach((id) => {
  document.getElementById(id).addEventListener("input", renderRecommendations);
});

loadAll().catch(console.error);

/* --- EVALUADOR HONESTO --- */
function buildHonestEvalPrompt(company, title, desc) {
  const cvNames = allCvs.map((c) => `- ${c.name} (${c.role_focus || "general"}, ${c.language})`).join("\n");
  return `Actúa como un recruiter técnico y mentor brutalmente honesto. NO me animes irracionalmente ni suavices los problemas.
Lee mi perfil local (mi_perfil.md + PDF de LinkedIn si está cargado) y mi librería de CVs en Job Radar.
CVs disponibles:
${cvNames || "- (Ninguno subido aún)"}

Oferta a evaluar:
- Empresa: ${company || "(extraer del texto)"}
- Puesto: ${title || "(extraer del texto)"}
- Descripción:
${desc}

Devuélveme un análisis honesto y directo (y guárdalo con guardar_veredicto_evaluacion si usas MCP):
1. Probabilidad realista de conseguir entrevista (Alta / Media / Baja / Muy baja) y por qué.
2. Qué encaja de verdad de mi perfil.
3. Qué me falta, posibles filtros ATS que me descartarían o si estoy sobrecualificado.
4. Si ves señales de empresa fantasma o red flags.
5. Qué CV de mi librería debería usar y qué 3 cambios concretos hacerle para esta oferta.`;
}

function renderEvaluations() {
  const el = document.getElementById("evaluations-list");
  if (!allEvals.length) {
    el.innerHTML = `<div class="empty">${lang === "es" ? "Aún no has pegado ninguna oferta para evaluar." : "No job descriptions pasted yet."}</div>`;
    return;
  }
  el.innerHTML = allEvals
    .map((ev) => {
      const pending = ev.status === "pendiente_ia";
      const chanceTag = ev.realistic_chance
        ? `<span class="tag ${ev.realistic_chance === "alta" ? "flag-fiable" : ev.realistic_chance === "media" ? "tier-intermedio" : "flag-fantasma"}">Probabilidad: ${esc(ev.realistic_chance)}</span>`
        : `<span class="tag status-pendiente">${lang === "es" ? "Pendiente de evaluación IA" : "Pending AI review"}</span>`;
      return `
        <div class="eval-card">
          <div class="eval-card-head">
            <div>
              <div class="row-company">${esc(ev.company || (lang === "es" ? "Empresa sin indicar" : "Company TBD"))}</div>
              <div class="row-title">${esc(ev.title || (lang === "es" ? "Oferta pegada" : "Pasted job description"))}</div>
            </div>
            <div class="row-right">
              ${chanceTag}
              <button class="btn btn-primary btn-sm" onclick="runEvalAi(${ev.id}, this)">⚡ ${lang === "es" ? "Evaluar con IA" : "Evaluate with AI"}</button>
              <button class="btn btn-ghost btn-sm" onclick="copyEvalPromptById(${ev.id})">${lang === "es" ? "Copiar prompt" : "Copy prompt"}</button>
              <button class="btn btn-danger btn-sm" onclick="removeEval(${ev.id})">${t("delete")}</button>
            </div>
          </div>
          ${ev.honest_verdict ? `<div class="eval-verdict"><strong>Veredicto honesto:</strong> ${esc(ev.honest_verdict)}</div>` : ""}
          ${ev.gaps_and_risks ? `<div class="eval-gaps"><strong>Huecos / Riesgos:</strong> ${esc(ev.gaps_and_risks)}</div>` : ""}
          ${ev.recommended_cv || ev.cv_tweaks ? `<div class="eval-cv-tip"><strong>CV recomendado:</strong> ${esc(ev.recommended_cv || "—")} ${ev.cv_tweaks ? "· " + esc(ev.cv_tweaks) : ""}</div>` : ""}
          ${pending ? `<div class="row-sub" style="margin-top:0.45rem">${esc(ev.raw_description.slice(0, 220))}${ev.raw_description.length > 220 ? "..." : ""}</div>` : ""}
        </div>
      `;
    })
    .join("");
}

window.copyEvalPromptById = async (id) => {
  const ev = allEvals.find((x) => x.id === id);
  if (!ev) return;
  await navigator.clipboard.writeText(buildHonestEvalPrompt(ev.company, ev.title, ev.raw_description));
  alert(lang === "es" ? "Prompt copiado. Pégalo en Gemini o Claude." : "Prompt copied for Gemini / Claude.");
};

window.removeEval = async (id) => {
  if (!confirm(t("confirm_delete"))) return;
  await api(`/api/evaluations/${id}`, { method: "DELETE" });
  await loadAll();
};

window.runEvalAi = async (id, btnEl) => {
  const orig = btnEl.textContent;
  btnEl.disabled = true;
  btnEl.textContent = lang === "es" ? "Evaluando..." : "Evaluating...";
  try {
    await api(`/api/evaluations/${id}/run`, { method: "POST" });
    await loadAll();
  } catch (err) {
    alert(err.message);
    btnEl.disabled = false;
    btnEl.textContent = orig;
  }
};

document.getElementById("form-eval").addEventListener("submit", async (e) => {
  e.preventDefault();
  await api("/api/evaluations", {
    method: "POST",
    body: JSON.stringify({
      company: document.getElementById("eval-company").value,
      title: document.getElementById("eval-title").value,
      url: document.getElementById("eval-url").value,
      raw_description: document.getElementById("eval-desc").value,
    }),
  });
  document.getElementById("form-eval").reset();
  await loadAll();
});

document.getElementById("btn-copy-eval-prompt").addEventListener("click", async () => {
  const desc = document.getElementById("eval-desc").value.trim();
  if (!desc) {
    alert(lang === "es" ? "Pega primero la descripción de la oferta." : "Paste a job description first.");
    return;
  }
  const prompt = buildHonestEvalPrompt(
    document.getElementById("eval-company").value,
    document.getElementById("eval-title").value,
    desc
  );
  await navigator.clipboard.writeText(prompt);
  const btn = document.getElementById("btn-copy-eval-prompt");
  const orig = btn.textContent;
  btn.textContent = t("copied");
  setTimeout(() => (btn.textContent = orig), 1500);
});

/* --- PERFIL LINKEDIN & LIBRERÍA DE CVs --- */
function renderProfileAndCvs() {
  if (userProfile) {
    const badge = document.getElementById("linkedin-status");
    if (userProfile.linkedin_filename) {
      badge.className = "tag flag-fiable";
      badge.textContent = `${userProfile.linkedin_filename} (${userProfile.linkedin_chars} chars)`;
    } else {
      badge.className = "tag status-pendiente";
      badge.textContent = lang === "es" ? "Sin subir" : "Not uploaded";
    }
    const ed = document.getElementById("profile-md-editor");
    if (document.activeElement !== ed) ed.value = userProfile.markdown || "";
  }

  const list = document.getElementById("cvs-list");
  if (!allCvs.length) {
    list.innerHTML = `<div class="empty">${lang === "es" ? "Sube tus variantes de CV (ej. Python/Crawling, OSINT, Data) para construir tu librería." : "Upload your CV variants to build your library."}</div>`;
    return;
  }
  list.innerHTML = allCvs
    .map(
      (cv) => `
    <div class="row-item" style="cursor:default">
      <div class="row-main">
        <div class="row-company" style="display:flex;align-items:center;gap:0.45rem;flex-wrap:wrap">
          ${esc(cv.name)}
          <span class="tag tier-intermedio">${esc(cv.language)}</span>
          ${cv.role_focus ? `<span class="tag status-pendiente">${esc(cv.role_focus)}</span>` : ""}
        </div>
        <div class="row-sub">${esc(cv.filename)} · ${cv.chars} chars ${cv.notes ? "· " + esc(cv.notes) : ""}</div>
      </div>
      <div class="row-right">
        <a class="btn btn-ghost btn-sm" href="/api/cvs/${cv.id}/download">Descargar</a>
        <button class="btn btn-danger btn-sm" onclick="removeCv(${cv.id})">${t("delete")}</button>
      </div>
    </div>
  `
    )
    .join("");
}

document.getElementById("form-linkedin").addEventListener("submit", async (e) => {
  e.preventDefault();
  const fileInput = document.getElementById("linkedin-file");
  if (!fileInput.files.length) return;
  const fd = new FormData();
  fd.append("file", fileInput.files[0]);
  const res = await fetch("/api/profile/linkedin-pdf", { method: "POST", body: fd });
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: res.statusText }));
    alert(err.detail);
    return;
  }
  fileInput.value = "";
  await loadAll();
});

document.getElementById("form-cv").addEventListener("submit", async (e) => {
  e.preventDefault();
  const fileInput = document.getElementById("cv-file");
  if (!fileInput.files.length) return;
  const fd = new FormData();
  fd.append("file", fileInput.files[0]);
  fd.append("name", document.getElementById("cv-name").value);
  fd.append("role_focus", document.getElementById("cv-focus").value);
  fd.append("language", document.getElementById("cv-lang").value);
  fd.append("notes", document.getElementById("cv-notes").value);
  const res = await fetch("/api/cvs", { method: "POST", body: fd });
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: res.statusText }));
    alert(err.detail);
    return;
  }
  document.getElementById("form-cv").reset();
  await loadAll();
});

window.removeCv = async (id) => {
  if (!confirm(t("confirm_delete"))) return;
  await api(`/api/cvs/${id}`, { method: "DELETE" });
  await loadAll();
};

document.getElementById("btn-save-profile-md").addEventListener("click", async () => {
  await api("/api/profile", {
    method: "PUT",
    body: JSON.stringify({ markdown: document.getElementById("profile-md-editor").value }),
  });
  const btn = document.getElementById("btn-save-profile-md");
  btn.textContent = lang === "es" ? "Guardado ✓" : "Saved ✓";
  setTimeout(() => (btn.textContent = t("save_changes")), 1500);
});

/* --- CONFIGURACIÓN DEL AGENTE --- */
function renderAgentConfig() {
  if (!agentConfig) return;
  document.getElementById("cfg-provider").value = agentConfig.llm_provider || "gemini";
  document.getElementById("cfg-model").value = agentConfig.llm_model || "gemini-3.5-flash-lite";
  document.getElementById("cfg-ollama-url").value = agentConfig.ollama_url || "http://127.0.0.1:11434";
  document.getElementById("cfg-key-status").textContent = agentConfig.has_api_key
    ? (lang === "es" ? "✓ API Key guardada en local" : "✓ API Key saved locally")
    : (lang === "es" ? "Sin API Key configurada todavía" : "No API Key configured yet");
  document.getElementById("cfg-frequency").value = agentConfig.frequency || "daily";
  document.getElementById("cfg-honesty").value = agentConfig.honesty_mode || "brutal_honest";
  document.getElementById("cfg-gmail").checked = Boolean(agentConfig.check_gmail);
  document.getElementById("cfg-platforms").checked = Boolean(agentConfig.check_platforms);
  document.getElementById("cfg-proactive").checked = Boolean(agentConfig.proactive_questions);
  document.getElementById("cfg-rules").value = agentConfig.custom_rules || "";

  const badge = document.getElementById("chat-engine-badge");
  if (badge) {
    const prov = (agentConfig.llm_provider || "gemini").toUpperCase();
    const ok = agentConfig.llm_provider === "ollama" || agentConfig.has_api_key;
    badge.className = `tag ${ok ? "flag-fiable" : "flag-precaucion"}`;
    badge.textContent = ok ? `${prov} · Listo` : `${prov} · Falta API Key`;
  }
}

document.getElementById("btn-save-agent-cfg").addEventListener("click", async () => {
  const payload = {
    llm_provider: document.getElementById("cfg-provider").value,
    llm_model: document.getElementById("cfg-model").value,
    ollama_url: document.getElementById("cfg-ollama-url").value,
    frequency: document.getElementById("cfg-frequency").value,
    honesty_mode: document.getElementById("cfg-honesty").value,
    check_gmail: document.getElementById("cfg-gmail").checked,
    check_platforms: document.getElementById("cfg-platforms").checked,
    proactive_questions: document.getElementById("cfg-proactive").checked,
    custom_rules: document.getElementById("cfg-rules").value,
  };
  const keyVal = document.getElementById("cfg-apikey").value.trim();
  if (keyVal) payload.llm_api_key = keyVal;

  await api("/api/agent-config", {
    method: "PUT",
    body: JSON.stringify(payload),
  });
  document.getElementById("cfg-apikey").value = "";
  const btn = document.getElementById("btn-save-agent-cfg");
  btn.textContent = lang === "es" ? "Guardado ✓" : "Saved ✓";
  setTimeout(() => (btn.textContent = t("save_changes")), 1500);
  await loadAll();
});

/* --- CHAT AGENTE --- */
function renderMarkdownLite(text) {
  let html = esc(text);
  html = html.replace(/^###\s+(.+)$/gm, "<h4>$1</h4>");
  html = html.replace(/^##\s+(.+)$/gm, "<h4>$1</h4>");
  html = html.replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>");
  html = html.replace(/\*([^*\n]+)\*/g, "<em>$1</em>");
  return html;
}

function renderChat() {
  const el = document.getElementById("chat-messages");
  if (!el) return;
  if (!chatHistory.length) {
    el.innerHTML = `<div class="empty">${
      lang === "es"
        ? "Escribe aquí para hablar con tu agente. Conoce tu perfil, tu PDF de LinkedIn, tus CVs y tus candidaturas actuales."
        : "Write here to chat with your agent. It knows your profile, LinkedIn PDF, CVs, and active applications."
    }</div>`;
    return;
  }
  el.innerHTML = chatHistory
    .map(
      (m) =>
        `<div class="chat-bubble ${esc(m.role)}">${
          m.role === "assistant" ? renderMarkdownLite(m.content) : esc(m.content)
        }</div>`
    )
    .join("");
  el.scrollTop = el.scrollHeight;
}

async function sendChatMessage(text) {
  const msg = text.trim();
  if (!msg) return;
  const btn = document.getElementById("btn-send-chat");
  const input = document.getElementById("chat-input");
  btn.disabled = true;
  btn.textContent = "...";
  chatHistory.push({ role: "user", content: msg });
  renderChat();
  input.value = "";
  try {
    await api("/api/chat", { method: "POST", body: JSON.stringify({ message: msg }) });
    await loadAll();
  } catch (err) {
    chatHistory.push({ role: "assistant", content: "⚠ " + err.message });
    renderChat();
  } finally {
    btn.disabled = false;
    btn.textContent = t("send");
  }
}

document.getElementById("form-chat").addEventListener("submit", (e) => {
  e.preventDefault();
  sendChatMessage(document.getElementById("chat-input").value);
});

document.querySelectorAll("[data-starter]").forEach((chip) => {
  chip.addEventListener("click", () => sendChatMessage(chip.dataset.starter));
});

document.getElementById("btn-clear-chat").addEventListener("click", async () => {
  if (!confirm(lang === "es" ? "¿Limpiar el historial del chat?" : "Clear chat history?")) return;
  await api("/api/chat", { method: "DELETE" });
  await loadAll();
});
