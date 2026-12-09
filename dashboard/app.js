/* First Care Hospital dashboard. Plain JavaScript, no libraries.
 * Data: data.js (built by build.py) and map.js (built by tools/make_map.py). */
(() => {
  'use strict';
  const D = window.FCH_DATA;
  const MAP = window.FCH_MAP;
  const BRANCH_COLOR = { Riyadh: '#338CED', Jeddah: '#E76624', Khobar: '#9887EF', Abha: '#00A888' };
  const YEAR_COLOR = { 2023: '#2F5A9E', 2024: '#5E8FD6', 2025: '#47CD89' };
  const C = { blue: '#338CED', green: '#47CD89', alert: '#F18A59', grid: '#1A2D52', muted: '#93A6CC', track: 'rgba(26,45,82,.55)' };
  const MONTHS = {
    ar: ['يناير', 'فبراير', 'مارس', 'أبريل', 'مايو', 'يونيو', 'يوليو', 'أغسطس', 'سبتمبر', 'أكتوبر', 'نوفمبر', 'ديسمبر'],
    en: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
  };
  const YEARS = ['2023', '2024', '2025'];
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ------------------------------------------------------------------ text
  const STR = {
    title: { ar: 'مستشفى الرعاية الأولى', en: 'First Care Hospital' },
    langBtn: { ar: 'English', en: 'العربية' },
    langLabel: { ar: 'Switch to English', en: 'التبديل إلى العربية' },
    overviewH: { ar: 'نظرة عامة على الفروع الأربعة', en: 'All four branches at a glance' },
    mapH: { ar: 'الفروع على خريطة المملكة', en: 'Branches across the Kingdom' },
    kPatients: { ar: 'المرضى في 2025', en: 'Patients in 2025' },
    kSpend: { ar: 'إنفاق المرضى', en: 'Patient spend' },
    kSat: { ar: 'رضا المرضى', en: 'Patient satisfaction' },
    kIns: { ar: 'موافقات التأمين', en: 'Insurance approval' },
    kComp: { ar: 'الشكاوى', en: 'Complaints' },
    kNet: { ar: 'الفروع', en: 'Branches' },
    kSpp: { ar: 'إنفاق المريض الواحد', en: 'Spend per patient' },
    kRate: { ar: 'معدل الشكاوى', en: 'Complaint rate' },
    million: { ar: 'مليون ريال', en: 'SAR m' },
    riyal: { ar: 'ريال', en: 'SAR' },
    of5: { ar: 'من 5', en: 'of 5' },
    per1000: { ar: 'لكل ألف مريض', en: 'per 1,000 patients' },
    per1000s: { ar: 'لكل ألف مريض', en: 'per 1,000' },
    vs2024: { ar: (v) => `${v} عن 2024`, en: (v) => `${v} vs 2024` },
    perPatient: { ar: (v) => `${v} ريال لكل مريض`, en: (v) => `SAR ${v} per patient` },
    weighted: { ar: 'مرجّحة بعدد المرضى', en: 'weighted by patients' },
    rateSub: { ar: (v) => `${v} لكل ألف مريض`, en: (v) => `${v} per 1,000 patients` },
    netSub: { ar: '5 عيادات تخصصية في كل فرع', en: '5 specialty clinics in each' },
    hospAvg: { ar: (v) => `متوسط المستشفى ${v}`, en: (v) => `hospital average ${v}` },
    shareOf: { ar: (v) => `${v}% من مرضى المستشفى`, en: (v) => `${v}% of hospital patients` },
    cPatients: { ar: 'المرضى حسب الفرع، 2025', en: 'Patients by branch, 2025' },
    cTrend: { ar: 'المرضى شهريًا، 2023 إلى 2025', en: 'Monthly patients, 2023 to 2025' },
    cSat: { ar: 'رضا المرضى، 2024 و2025', en: 'Patient satisfaction, 2024 and 2025' },
    cClinics: { ar: 'الشكاوى لكل ألف مريض حسب العيادة', en: 'Complaints per 1,000 patients by clinic' },
    cIns: { ar: 'موافقات التأمين حسب الفرع', en: 'Insurance approval by branch' },
    cSpend: { ar: 'إنفاق المريض الواحد (ريال)', en: 'Spend per patient (SAR)' },
    cMap: { ar: 'توزيع المرضى على الفروع', en: 'Where the patients are' },
    cList: { ar: 'الفروع', en: 'Branches' },
    actual: { ar: 'الفعلي', en: 'Actual' },
    expected: { ar: 'المتوقع حسب الموسم', en: 'Expected for the season' },
    flagged: { ar: 'أعلى من المتوقع بأكثر من 10%', en: 'More than 10% above expected' },
    overall: { ar: 'المستشفى', en: 'Hospital' },
    bubble: { ar: 'حجم الدائرة يمثل عدد المرضى', en: 'Circle size shows patients' },
    redSea: { ar: 'البحر الأحمر', en: 'Red Sea' },
    gulf: { ar: 'الخليج العربي', en: 'Arabian Gulf' },
    back: { ar: 'العودة إلى النظرة العامة', en: 'Back to overview' },
    branchOf: { ar: (n) => `فرع ${n}`, en: (n) => `${n} branch` },
    clinicsH: { ar: 'العيادات التخصصية', en: 'Specialty clinics' },
    bClinicPatients: { ar: 'المرضى حسب العيادة', en: 'Patients by clinic' },
    bClinicRates: { ar: 'الشكاوى لكل ألف مريض', en: 'Complaints per 1,000 patients' },
    bShare: { ar: 'نصيب الفرع من المستشفى، 2025', en: 'Branch share of the hospital, 2025' },
    hMetric: { ar: 'المؤشر', en: 'Measure' }, hBranchV: { ar: 'الفرع', en: 'Branch' }, hHospV: { ar: 'المستشفى', en: 'Hospital' },
    sPatients: { ar: 'المرضى', en: 'Patients' }, sSpend: { ar: 'الإنفاق', en: 'Spend' }, sComplaints: { ar: 'الشكاوى', en: 'Complaints' },
    ofHosp: { ar: (a, b) => `${a} من ${b}`, en: (a, b) => `${a} of ${b}` },
    chipSat: { ar: 'الرضا', en: 'Satisfaction' }, chipIns: { ar: 'التأمين', en: 'Insurance' }, chipRate: { ar: 'شكاوى لكل ألف', en: 'Complaints per 1,000' },
    bMonthly: { ar: 'المرضى شهريًا في الفرع', en: 'Monthly patients at the branch' },
    withheld: { ar: 'محجوب', en: 'Withheld' },
    withheldWhy: { ar: 'محجوب لصغر العينة', en: 'Withheld: too few cases' },
    patientsW: { ar: 'مريض', en: 'patients' },
    complaintsW: { ar: 'شكاوى', en: 'complaints' },
    showData: { ar: 'عرض البيانات', en: 'Show data' },
    showChart: { ar: 'عرض المخطط', en: 'Show chart' },
    open: { ar: (n) => `افتح فرع ${n}`, en: (n) => `Open the ${n} branch` },
    hBranch: { ar: 'الفرع', en: 'Branch' }, hClinic: { ar: 'العيادة', en: 'Clinic' }, hMonth: { ar: 'الشهر', en: 'Month' },
    hPatients: { ar: 'المرضى', en: 'Patients' }, hShare: { ar: 'الحصة', en: 'Share' }, hComplaints: { ar: 'الشكاوى', en: 'Complaints' },
    hRate: { ar: 'المعدل', en: 'Rate' }, hDiff: { ar: 'الفرق', en: 'Difference' }, hApproval: { ar: 'نسبة الموافقة', en: 'Approval' },
    hSpend: { ar: 'الإنفاق (ريال)', en: 'Spend (SAR)' }, hPer: { ar: 'لكل مريض', en: 'Per patient' },
  };

  let lang = 'ar';
  try { lang = localStorage.getItem('fch-lang') || 'ar'; } catch (e) { /* private mode */ }
  const urlLang = new URLSearchParams(location.search).get('lang');
  if (urlLang === 'ar' || urlLang === 'en') lang = urlLang;
  const s = (k, ...a) => { const v = STR[k][lang]; return typeof v === 'function' ? v(...a) : v; };
  const L = (o) => o[lang];
  const rtl = () => lang === 'ar';
  const nf = (v, d = 0) => Number(v).toLocaleString('en-US', { minimumFractionDigits: d, maximumFractionDigits: d });
  const num = (v) => `<span class="num">${v}</span>`;
  const signed = (v, d = 1, unit = '%') => `${v > 0 ? '+' : v < 0 ? '−' : ''}${nf(Math.abs(v), d)}${unit}`;
  const esc = (t) => String(t).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

  // ------------------------------------------------------------------ icons
  const ICONS = {
    users: '<circle cx="9" cy="8" r="3.2"/><path d="M3 19.5c0-3.3 2.7-5.6 6-5.6s6 2.3 6 5.6"/><circle cx="17" cy="9" r="2.4"/><path d="M16 13.8c2.6.3 4.6 2.3 4.6 5.2"/>',
    wallet: '<rect x="3" y="6" width="18" height="13" rx="3"/><path d="M3 10h18"/><circle cx="16.5" cy="14.5" r="1.1"/>',
    smile: '<circle cx="12" cy="12" r="9"/><path d="M8.5 14.5c.9 1.3 2.1 2 3.5 2s2.6-.7 3.5-2"/><path d="M9 9.5h.01M15 9.5h.01"/>',
    shield: '<path d="M12 3l7 3v5c0 4.6-3 8.3-7 10-4-1.7-7-5.4-7-10V6z"/><path d="M9 12l2 2 4-4"/>',
    msg: '<path d="M4 5h16v11H9l-5 4z"/><path d="M12 8v4M12 14.5h.01"/>',
    hospital: '<rect x="4" y="4" width="16" height="17" rx="2"/><path d="M12 8v6M9 11h6M9.5 21v-3h5v3"/>',
    coin: '<circle cx="12" cy="12" r="9"/><path d="M15 9.5c-.5-1-1.6-1.5-3-1.5-1.7 0-3 .8-3 2s1.3 1.7 3 2 3 .8 3 2-1.3 2-3 2c-1.4 0-2.5-.5-3-1.5M12 6.5V8M12 16v1.5"/>',
    pin: '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    cal: '<rect x="3.5" y="5" width="17" height="15" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/>',
    moon: '<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/>',
    trend: '<path d="M4 19h16"/><path d="M5 15l4-4 3 3 6-7"/><path d="M14 7h4v4"/>',
    globe: '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/>',
    table: '<rect x="3.5" y="4.5" width="17" height="15" rx="2"/><path d="M3.5 9.5h17M3.5 14.5h17M10 9.5v10"/>',
    chart: '<path d="M4 20V10M10 20V4M16 20v-7M21 20H3"/>',
    chev: '<path d="M15 6l-6 6 6 6"/>',
    back: '<path d="M5 12h14M13 6l6 6-6 6"/>',
    up: '<path d="M12 19V5M6 11l6-6 6 6"/>',
    down: '<path d="M12 5v14M6 13l6 6 6-6"/>',
    map: '<path d="M9 4L3 6.5v13.5l6-2.5 6 2.5 6-2.5V4l-6 2.5z"/><path d="M9 4v13.5M15 6.5V20"/>',
    stetho: '<path d="M6 3v5a4 4 0 0 0 8 0V3"/><path d="M10 12v2a5 5 0 0 0 10 0v-1"/><circle cx="20" cy="11" r="2"/>',
    Orthopedic: '<path d="M8 16l8-8"/><circle cx="6.2" cy="15.3" r="2.1"/><circle cx="8.7" cy="17.8" r="2.1"/><circle cx="15.3" cy="6.2" r="2.1"/><circle cx="17.8" cy="8.7" r="2.1"/>',
    Dental: '<path d="M7.5 4C5 4 4 6.2 4.5 8.8c.4 2.2 1.4 3.4 1.8 5.7.4 2.4.8 5.5 2.2 5.5 1.6 0 1.6-4.5 3.5-4.5s1.9 4.5 3.5 4.5c1.4 0 1.8-3.1 2.2-5.5.4-2.3 1.4-3.5 1.8-5.7C20 6.2 19 4 16.5 4c-2 0-2.8 1.2-4.5 1.2S9.5 4 7.5 4z"/>',
    Physiotherapy: '<circle cx="12" cy="4.6" r="2"/><path d="M5 8.5l7 2 7-2M12 10.5v5M12 15.5l-3 5.5M12 15.5l3 5.5"/>',
    Surgery: '<path d="M3.5 20.5l7.5-7.5"/><path d="M11 13l7.4-7.4a2.1 2.1 0 0 1 3 3L14 16z"/>',
    Emergency: '<path d="M6 18v-6a6 6 0 0 1 12 0v6"/><path d="M4 18h16v3H4z"/><path d="M12 2.5v2M4.2 5.8l1.4 1.4M19.8 5.8l-1.4 1.4M12 10v4M10 12h4"/>',
  };
  const icon = (n, cls = '') => `<svg class="ic ${cls}" viewBox="0 0 24 24" aria-hidden="true">${ICONS[n]}</svg>`;

  // ------------------------------------------------------------------ svg helpers
  const NS = 'http://www.w3.org/2000/svg';
  function el(tag, attrs = {}, parent) {
    const e = document.createElementNS(NS, tag);
    for (const [k, v] of Object.entries(attrs)) {
      if (v == null) continue;
      if (k === 'text') e.textContent = v; else e.setAttribute(k, v);
    }
    if (parent) parent.appendChild(e);
    return e;
  }
  function svgIn(box, h) {
    box.innerHTML = '';
    const w = Math.max(280, Math.round(box.clientWidth));
    const svg = el('svg', { viewBox: `0 0 ${w} ${h}`, height: h, 'aria-hidden': 'true' }, box);
    const defs = el('defs', {}, svg);
    const p = el('pattern', { id: 'hatch', width: 6, height: 6, patternUnits: 'userSpaceOnUse', patternTransform: 'rotate(45)' }, defs);
    el('rect', { width: 6, height: 6, fill: '#10213F' }, p);
    el('line', { x1: 0, y1: 0, x2: 0, y2: 6, stroke: '#3A5582', 'stroke-width': 2 }, p);
    return { svg, defs, w, h };
  }
  const origin = () => `--origin:${rtl() ? 'right' : 'left'}`;

  // ------------------------------------------------------------------ tooltip
  const tip = document.getElementById('tip');
  function moveTip(ev) {
    const r = tip.getBoundingClientRect();
    let x = ev.clientX + 14;
    let y = ev.clientY + 14;
    if (x + r.width > window.innerWidth - 8) x = ev.clientX - r.width - 14;
    if (y + r.height > window.innerHeight - 8) y = ev.clientY - r.height - 14;
    tip.style.left = `${Math.max(8, x)}px`;
    tip.style.top = `${Math.max(8, y)}px`;
  }
  function bindTip(node, html, onEnter, onLeave) {
    node.addEventListener('pointerenter', (ev) => {
      tip.dir = rtl() ? 'rtl' : 'ltr';
      tip.innerHTML = typeof html === 'function' ? html(ev) : html;
      tip.classList.add('on');
      moveTip(ev);
      if (onEnter) onEnter(ev);
    });
    node.addEventListener('pointermove', (ev) => { if (typeof html === 'function') tip.innerHTML = html(ev); moveTip(ev); if (onEnter) onEnter(ev); });
    node.addEventListener('pointerleave', () => { tip.classList.remove('on'); if (onLeave) onLeave(); });
  }

  // ------------------------------------------------------------------ cards and reveal
  let charts = [];
  const io = new IntersectionObserver((entries) => {
    for (const en of entries) {
      if (!en.isIntersecting) continue;
      reveal(en.target);
      io.unobserve(en.target);
    }
  }, { threshold: 0.12 });

  function countUp(node) {
    const end = Number(node.dataset.count);
    const dec = Number(node.dataset.dec || 0);
    const suf = node.dataset.suffix || '';
    if (reduce) { node.textContent = nf(end, dec) + suf; return; }
    const t0 = performance.now();
    const dur = 1400;
    const step = (now) => {
      const p = Math.min(1, (now - t0) / dur);
      node.textContent = nf(end * (1 - Math.pow(1 - p, 3)), dec) + suf;
      if (p < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  }
  function reveal(node) {
    node.classList.add('on');
    node.querySelectorAll('[data-count]').forEach(countUp);
    setTimeout(() => node.classList.add('done'), 3400);
  }
  let cardIndex = 0;
  const CH = 280; // one chart height for every card, so cards side by side match
  function card({ title, ico, span = 's6', legend = '', insight, draw, table, cls = '' }) {
    const art = document.createElement('article');
    art.className = `card ${span} ${cls}`;
    art.style.setProperty('--d', cardIndex++);
    art.innerHTML = `
      <div class="card-h"><span class="badge">${icon(ico)}</span><h3>${title}</h3>
        <div class="tools"><button class="icon-btn" type="button" aria-pressed="false" title="${s('showData')}" aria-label="${s('showData')}">${icon('table')}</button></div>
      </div>
      <div class="legend">${legend}</div>
      <div class="chart" role="img" aria-label="${esc(title)}"></div>
      <div class="table-wrap" hidden></div>
      ${insight ? `<p class="insight">${esc(insight)}</p>` : ''}`;
    const box = art.querySelector('.chart');
    const btn = art.querySelector('.icon-btn');
    const tw = art.querySelector('.table-wrap');
    btn.addEventListener('click', () => {
      const on = !art.classList.contains('show-table');
      art.classList.toggle('show-table', on);
      tw.hidden = !on;
      btn.setAttribute('aria-pressed', String(on));
      btn.title = btn.ariaLabel = on ? s('showChart') : s('showData');
      btn.innerHTML = icon(on ? 'chart' : 'table');
      if (on) {
        const t = table();
        tw.innerHTML = `<table><thead><tr>${t.head.map((h) => `<th>${h}</th>`).join('')}</tr></thead><tbody>${
          t.rows.map((r) => `<tr>${r.map((c) => `<td>${c}</td>`).join('')}</tr>`).join('')}</tbody></table>`;
      }
    });
    charts.push({ art, box, draw });
    return art;
  }
  function legendItem(color, label, kind = '') {
    return `<span><i class="${kind}" style="background:${kind === 'dash' ? 'none' : color}"></i>${label}</span>`;
  }

  // ------------------------------------------------------------------ chart: horizontal bars
  function hbars(box, items, { max, labelW = 112 } = {}) {
    const rowH = (CH - 6) / items.length;
    const { svg, w } = svgIn(box, CH);
    const R = rtl();
    const span = w - labelW - 78;
    const m = max ?? Math.max(...items.map((d) => d.value || 0));
    const x0 = R ? w - labelW : labelW;
    items.forEach((d, i) => {
      const cy = i * rowH + rowH / 2 + 3;
      const bh = Math.min(28, Math.round(rowH * 0.5));
      el('text', { x: R ? w : 0, y: cy + 4.5, 'text-anchor': R ? 'end' : 'start', class: 'cat', text: d.label }, svg);
      el('rect', { x: R ? x0 - span : x0, y: cy - bh / 2, width: span, height: bh, rx: 5, fill: C.track }, svg);
      const held = d.value == null;
      const bw = held ? Math.max(42, span * 0.15) : Math.max(3, (d.value / m) * span);
      const bar = el('rect', {
        x: R ? x0 - bw : x0, y: cy - bh / 2, width: bw, height: bh, rx: 5,
        fill: held ? 'url(#hatch)' : d.color, class: 'gx mark', style: `--i:${i};${origin()}`,
      }, svg);
      el('text', {
        x: R ? x0 - bw - 8 : x0 + bw + 8, y: cy + 4.5, 'text-anchor': R ? 'end' : 'start',
        class: held ? 'lbl fade' : 'val-t fade', style: `--i:${i}`, text: d.valueLabel,
      }, svg);
      const hit = el('rect', { x: 0, y: cy - rowH / 2, width: w, height: rowH, class: 'hit' }, svg);
      bindTip(hit, d.tip, () => bar.classList.add('hl'), () => bar.classList.remove('hl'));
    });
  }

  // ------------------------------------------------------------------ chart: grouped columns
  function columns(box, groups, series, { max, h = CH, fmt = (v) => nf(v, 2), ticks = [] } = {}) {
    const { svg, w } = svgIn(box, h);
    const R = rtl();
    const axisW = 30;
    const top = 18;
    const bottom = 32;
    const left = R ? 6 : axisW;
    const right = R ? w - axisW : w - 6;
    const plotH = h - top - bottom;
    const y = (v) => top + plotH - (v / max) * plotH;
    for (const t of ticks) {
      el('line', { x1: left, x2: right, y1: y(t), y2: y(t), class: 'gridline' }, svg);
      el('text', { x: R ? w : 0, y: y(t) + 4, 'text-anchor': R ? 'end' : 'start', class: 'lbl', text: String(t) }, svg);
    }
    const band = (right - left) / groups.length;
    const bw = Math.min(34, band * 0.3);
    groups.forEach((g, gi) => {
      const cx = R ? right - band * (gi + 0.5) : left + band * (gi + 0.5);
      const marks = [];
      series.forEach((sr, si) => {
        const v = g.values[sr.key];
        const x = cx + (si - (series.length - 1) / 2) * (bw + 4) - bw / 2;
        marks.push(el('rect', { x, y: y(v), width: bw, height: top + plotH - y(v), rx: 4, fill: sr.color, class: 'gy mark', style: `--i:${gi * 2 + si}` }, svg));
        el('text', { x: x + bw / 2, y: y(v) - 6, 'text-anchor': 'middle', class: si === series.length - 1 ? 'val-t fade' : 'lbl fade', style: `--i:${gi * 2 + si}`, text: fmt(v) }, svg);
      });
      el('text', { x: cx, y: h - 8, 'text-anchor': 'middle', class: 'cat', text: g.label }, svg);
      const hit = el('rect', { x: cx - band / 2, y: top, width: band, height: plotH + bottom, class: 'hit' }, svg);
      bindTip(hit, g.tip, () => marks.forEach((m) => m.classList.add('hl')), () => marks.forEach((m) => m.classList.remove('hl')));
    });
  }

  // ------------------------------------------------------------------ chart: lines over months (time runs left to right)
  function niceTicks(max) {
    const step = max > 8000 ? 2000 : max > 3000 ? 1000 : max > 1200 ? 500 : 200;
    const out = [];
    for (let v = 0; v <= max; v += step) out.push(v);
    return out;
  }
  function lines(box, { series, labels, tipFor, flagged = [], area = false, endLabels = false, h = CH }) {
    const { svg, defs, w } = svgIn(box, h);
    const padL = 46;
    const padR = endLabels ? 52 : 14;
    const top = 22;
    const bottom = 34;
    const n = labels.length;
    const all = series.flatMap((sr) => sr.values);
    const max = Math.max(...all) * 1.16;
    const x = (i) => padL + (i / (n - 1)) * (w - padL - padR);
    const y = (v) => top + (h - top - bottom) * (1 - v / max);
    for (const t of niceTicks(max)) {
      el('line', { x1: padL, x2: w - padR, y1: y(t), y2: y(t), class: 'gridline' }, svg);
      el('text', { x: padL - 8, y: y(t) + 4, 'text-anchor': 'end', class: 'lbl', text: nf(t) }, svg);
    }
    labels.forEach((lb, i) => {
      if (!lb) return;
      el('text', { x: x(i), y: h - 10, 'text-anchor': 'middle', class: 'lbl', text: lb }, svg);
    });
    const g = el('linearGradient', { id: 'areaG', x1: 0, y1: 0, x2: 0, y2: 1 }, defs);
    el('stop', { offset: 0, 'stop-color': C.blue, 'stop-opacity': 0.32 }, g);
    el('stop', { offset: 1, 'stop-color': C.blue, 'stop-opacity': 0 }, g);
    const path = (vals) => vals.map((v, i) => `${i ? 'L' : 'M'}${x(i).toFixed(1)},${y(v).toFixed(1)}`).join('');
    series.forEach((sr, si) => {
      if (area && sr.area) {
        el('path', { d: `${path(sr.values)}L${x(n - 1)},${y(0)}L${x(0)},${y(0)}Z`, fill: 'url(#areaG)', class: 'fade', style: '--i:2' }, svg);
      }
      el('path', {
        d: path(sr.values), fill: 'none', stroke: sr.color, 'stroke-width': sr.width || 2.2,
        'stroke-dasharray': sr.dash || null, 'stroke-linejoin': 'round', 'stroke-linecap': 'round',
        pathLength: sr.dash ? null : 1, class: sr.dash ? 'fade' : 'draw', style: `--i:${si}`,
      }, svg);
    });
    if (endLabels) {
      const ends = series.map((sr, si) => ({ sr, si, y: y(sr.values[n - 1]) })).sort((p, q) => q.y - p.y);
      for (let j = 1; j < ends.length; j += 1) ends[j].y = Math.min(ends[j].y, ends[j - 1].y - 15);
      ends.forEach(({ sr, si, y: yy }) => el('text', { x: w - padR + 8, y: yy + 4, class: 'val-t fade', fill: sr.color, style: `--i:${si}`, text: sr.label }, svg));
    }
    flagged.forEach(({ i, label }, k) => {
      const v = series[0].values[i];
      el('circle', { cx: x(i), cy: y(v), r: 5.5, fill: C.alert, stroke: '#0B1A36', 'stroke-width': 2, class: 'fade', style: `--i:${6 + k}` }, svg);
      el('text', { x: x(i), y: y(v) - 12, 'text-anchor': 'middle', class: 'val-t fade', style: `--i:${6 + k}`, text: label }, svg);
    });
    const xh = el('line', { x1: 0, x2: 0, y1: top, y2: h - bottom, class: 'xh' }, svg);
    const dots = series.map((sr) => el('circle', { r: 4.5, fill: sr.color, stroke: '#0B1A36', 'stroke-width': 2, opacity: 0 }, svg));
    const hit = el('rect', { x: padL, y: top, width: w - padL - padR, height: h - top - bottom, class: 'hit' }, svg);
    const idxOf = (ev) => {
      const r = svg.getBoundingClientRect();
      const px = ((ev.clientX - r.left) / r.width) * w;
      return Math.max(0, Math.min(n - 1, Math.round(((px - padL) / (w - padL - padR)) * (n - 1))));
    };
    bindTip(hit, (ev) => tipFor(idxOf(ev)), (ev) => {
      const i = idxOf(ev);
      xh.setAttribute('x1', x(i)); xh.setAttribute('x2', x(i)); xh.style.opacity = 1;
      dots.forEach((d, si) => { d.setAttribute('cx', x(i)); d.setAttribute('cy', y(series[si].values[i])); d.setAttribute('opacity', 1); });
    }, () => { xh.style.opacity = 0; dots.forEach((d) => d.setAttribute('opacity', 0)); });
  }

  // ------------------------------------------------------------------ chart: rings
  function rings(box, items) {
    const h = CH;
    const { svg, w } = svgIn(box, h);
    const R = rtl();
    const cell = w / items.length;
    const rad = Math.min(56, cell / 2 - 16);
    const top = (h - (2 * rad + 36)) / 2;
    items.forEach((d, i) => {
      const cx = R ? w - cell * (i + 0.5) : cell * (i + 0.5);
      const cy = top + rad;
      const len = 2 * Math.PI * rad;
      el('circle', { cx, cy, r: rad, fill: 'none', stroke: C.track, 'stroke-width': 11 }, svg);
      const arc = el('circle', {
        cx, cy, r: rad, fill: 'none', stroke: d.color, 'stroke-width': 11, 'stroke-linecap': 'round',
        'stroke-dasharray': len.toFixed(1), 'stroke-dashoffset': (len * (1 - d.pct / 100)).toFixed(1),
        transform: `rotate(-90 ${cx} ${cy})`, class: 'ring-arc mark', style: `--i:${i};--len:${len.toFixed(1)}`,
      }, svg);
      el('text', { x: cx, y: cy + 8, 'text-anchor': 'middle', class: 'val-t fade', style: `--i:${i};font-size:22px;font-weight:600`, text: `${d.pct}%` }, svg);
      el('text', { x: cx, y: cy + rad + 28, 'text-anchor': 'middle', class: 'cat', text: d.label }, svg);
      const hit = el('rect', { x: cx - cell / 2, y: 0, width: cell, height: h, class: 'hit' }, svg);
      bindTip(hit, d.tip, () => arc.classList.add('hl'), () => arc.classList.remove('hl'));
    });
  }

  // ------------------------------------------------------------------ chart: map
  function project(lon, lat) {
    const o = MAP.origin;
    return [(lon - o.lon0) * o.cos * o.k, (o.lat1 - lat) * o.k];
  }
  function ksaMap(box) {
    box.innerHTML = '';
    const svg = el('svg', { viewBox: MAP.viewBox, 'aria-hidden': 'false', role: 'group', 'aria-label': s('cMap') }, box);
    const defs = el('defs', {}, svg);
    const rg = el('radialGradient', { id: 'ksaFill', cx: '55%', cy: '42%', r: '65%' }, defs);
    el('stop', { offset: 0, 'stop-color': '#173E7A' }, rg);
    el('stop', { offset: 1, 'stop-color': '#0B1E42' }, rg);
    const f = el('filter', { id: 'glow', x: '-10%', y: '-10%', width: '120%', height: '120%' }, defs);
    el('feGaussianBlur', { stdDeviation: 4, result: 'b' }, f);
    const fm = el('feMerge', {}, f);
    el('feMergeNode', { in: 'b' }, fm);
    el('feMergeNode', { in: 'SourceGraphic' }, fm);
    MAP.neighbours.forEach((d) => el('path', { d, class: 'nb' }, svg));
    el('path', { d: MAP.saudi, class: 'ksa-fill fade', style: '--i:0' }, svg);
    el('path', { d: MAP.saudi, fill: 'none', stroke: '#7FB5FF', 'stroke-width': 1.6, pathLength: 1, class: 'draw', style: '--i:0' }, svg);
    const sea = (txt, lon, lat, rot) => {
      const [x, y] = project(lon, lat);
      el('text', { x, y, 'text-anchor': 'middle', class: 'sea fade', style: '--i:3', transform: `rotate(${rot} ${x} ${y})`, text: txt }, svg);
    };
    sea(s('redSea'), 37.1, 23.1, 57);
    sea(s('gulf'), 52.1, 26.9, 30);
    const max = Math.max(...D.branches.map((b) => b.patients['2025']));
    const total = D.kpis.patients_2025;
    const side = { Riyadh: 1, Jeddah: -1, Khobar: 1, Abha: 1 };
    D.branches.forEach((b, i) => {
      const [x, y] = project(b.lon, b.lat);
      const r = 12 + 30 * Math.sqrt(b.patients['2025'] / max);
      const g = el('g', { class: 'pin fade', style: `--i:${4 + i}`, tabindex: 0, role: 'link', 'aria-label': s('open', L(b.name)) }, svg);
      el('circle', { cx: x, cy: y, r, class: 'pulse', style: `--i:${i}` }, g);
      el('circle', { cx: x, cy: y, r, class: 'core' }, g);
      el('circle', { cx: x, cy: y, r: 3.5, fill: '#EAF1FF' }, g);
      const dir = side[b.id];
      const tx = x + dir * (r + 10);
      const anchor = dir > 0 ? 'start' : 'end';
      el('text', { x: tx, y: y - 4, 'text-anchor': anchor, class: 'nm', text: L(b.name) }, g);
      el('text', { x: tx, y: y + 22, 'text-anchor': anchor, class: 'ct', text: nf(b.patients['2025']) }, g);
      const go = () => { location.hash = `#/branch/${b.id}`; };
      g.addEventListener('click', go);
      g.addEventListener('keydown', (ev) => { if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); go(); } });
      bindTip(g, `<b>${L(b.name)}</b><br>${s('hPatients')}: ${num(nf(b.patients['2025']))}<br>${s('shareOf', nf((b.patients['2025'] / total) * 100, 1))}`);
    });
  }

  // ------------------------------------------------------------------ KPI tile
  function kpiTile({ ico, label, value, dec = 0, unit = '', sub = '', i = 0 }) {
    const a = document.createElement('article');
    a.className = 'card kpi enter';
    a.style.setProperty('--i', i);
    a.style.setProperty('--d', cardIndex++);
    a.innerHTML = `<div class="k-top"><span class="badge">${icon(ico)}</span><span>${label}</span></div>
      <div class="val"><span class="num" data-count="${value}" data-dec="${dec}" data-suffix="${unit === '%' ? '%' : ''}">${nf(value, dec)}${unit === '%' ? '%' : ''}</span>${unit && unit !== '%' ? `<small>${unit}</small>` : ''}</div>
      <div class="sub">${sub}</div>`;
    return a;
  }
  const delta = (v, d = 1, unit = '%', good = true) => {
    const up = v > 0;
    const cls = (up === good) ? 'up' : 'down';
    return `<span class="${cls}">${icon(up ? 'up' : 'down')}</span><span class="${cls}">${num(signed(v, d, unit))}</span>`;
  };

  // ------------------------------------------------------------------ views
  function sectionHead(h, id) {
    const d = document.createElement('div');
    d.className = 'sec-h';
    if (id) d.id = id;
    d.innerHTML = `<h2>${h}</h2>`;
    return d;
  }
  const div = (cls) => { const d = document.createElement('div'); d.className = cls; return d; };
  const monthLabel = (i) => `${MONTHS[lang][i % 12]} ${YEARS[Math.floor(i / 12)]}`;

  function overview(app) {
    const k = D.kpis;
    const I = D.insights;
    app.append(sectionHead(s('overviewH')));
    const kp = div('kpis');
    kp.append(
      kpiTile({ ico: 'users', label: s('kPatients'), value: k.patients_2025, sub: `${delta(k.patients_change_pct)}<span>${s('vs2024', '')}</span>`, i: 0 }),
      kpiTile({ ico: 'wallet', label: s('kSpend'), value: k.spend_sar / 1e6, dec: 2, unit: s('million'), sub: `<span>${s('perPatient', num(nf(k.spend_per_patient, 2)))}</span>`, i: 1 }),
      kpiTile({ ico: 'smile', label: s('kSat'), value: k.satisfaction_2025, dec: 2, unit: s('of5'), sub: `${delta(k.satisfaction_2025 - k.satisfaction_2024, 2, '')}<span>${s('vs2024', '')}</span>`, i: 2 }),
      kpiTile({ ico: 'shield', label: s('kIns'), value: k.insurance_approval_pct, dec: 1, unit: '%', sub: `<span>${s('weighted')}</span>`, i: 3 }),
      kpiTile({ ico: 'msg', label: s('kComp'), value: k.complaints, sub: `<span>${s('rateSub', num(nf(k.complaint_rate, 1)))}</span>`, i: 4 }),
      kpiTile({ ico: 'hospital', label: s('kNet'), value: k.branches, sub: `<span>${s('netSub')}</span>`, i: 5 }),
    );
    app.append(kp);

    const grid = div('grid');
    grid.style.marginTop = '18px';
    const total = k.patients_2025;
    const branchItems = (fn, label) => D.branches.map((b) => ({ ...fn(b), label: L(b.name), color: BRANCH_COLOR[b.id] }));

    grid.append(card({
      title: s('cPatients'), ico: 'users', span: 's6', insight: L(I.patients),
      draw: (box) => hbars(box, branchItems((b) => ({
        value: b.patients['2025'], valueLabel: nf(b.patients['2025']),
        tip: `<b>${L(b.name)}</b><br>${s('hPatients')}: ${num(nf(b.patients['2025']))}<br>${s('shareOf', nf((b.patients['2025'] / total) * 100, 1))}`,
      }))),
      table: () => ({ head: [s('hBranch'), s('hPatients'), s('hShare')], rows: D.branches.map((b) => [L(b.name), num(nf(b.patients['2025'])), num(`${nf((b.patients['2025'] / total) * 100, 1)}%`)]) }),
    }));

    const hm = D.hospital_monthly;
    const actual = YEARS.flatMap((y) => hm.patients[y]);
    const expected = YEARS.flatMap((y) => hm.expected[y]);
    const keys = YEARS.flatMap((y) => MONTHS.en.map((_, m) => `${y}-${String(m + 1).padStart(2, '0')}`));
    grid.append(card({
      title: s('cTrend'), ico: 'trend', span: 's6', insight: L(I.trend),
      legend: legendItem(C.blue, s('actual')) + legendItem(C.muted, s('expected'), 'dash') + legendItem(C.alert, s('flagged'), 'dot'),
      draw: (box) => lines(box, {
        series: [
          { values: actual, color: C.blue, area: true },
          { values: expected, color: C.muted, dash: '5 5', width: 1.6 },
        ],
        area: true,
        labels: keys.map((kk, i) => (i % 12 === 0 ? YEARS[i / 12] : i % 12 === 6 ? MONTHS[lang][6] : '')),
        flagged: hm.flagged.map((f) => ({ i: keys.indexOf(f), label: `+${nf(hm.excess[f], 0)}%` })),
        tipFor: (i) => `<b>${monthLabel(i)}</b><br>${s('actual')}: ${num(nf(actual[i]))}<br>${s('expected')}: ${num(nf(expected[i]))}<br>${s('hDiff')}: ${num(signed(hm.excess[keys[i]]))}`,
      }),
      table: () => ({ head: [s('hMonth'), s('actual'), s('expected'), s('hDiff')], rows: keys.map((kk, i) => [monthLabel(i), num(nf(actual[i])), num(nf(expected[i])), num(signed(hm.excess[kk]))]) }),
    }));

    const satGroups = D.branches.map((b) => ({
      label: L(b.name), values: b.satisfaction,
      tip: `<b>${L(b.name)}</b><br>2024: ${num(nf(b.satisfaction['2024'], 1))}<br>2025: ${num(nf(b.satisfaction['2025'], 1))}`,
    }));
    satGroups.push({ label: s('overall'), values: { 2024: k.satisfaction_2024, 2025: k.satisfaction_2025 }, tip: `<b>${s('overall')}</b><br>${s('weighted')}<br>2024: ${num(nf(k.satisfaction_2024, 2))}<br>2025: ${num(nf(k.satisfaction_2025, 2))}` });
    grid.append(card({
      title: s('cSat'), ico: 'smile', span: 's6', insight: L(I.satisfaction),
      legend: legendItem(YEAR_COLOR[2024], '2024') + legendItem(YEAR_COLOR[2025], '2025'),
      draw: (box) => columns(box, satGroups, [{ key: '2024', color: YEAR_COLOR[2024] }, { key: '2025', color: YEAR_COLOR[2025] }], { max: 5.4, ticks: [1, 2, 3, 4, 5], fmt: (v) => nf(v, 1) }),
      table: () => ({ head: [s('hBranch'), '2024', '2025'], rows: satGroups.map((g) => [g.label, num(nf(g.values['2024'], 2)), num(nf(g.values['2025'], 2))]) }),
    }));

    const clin = [...D.clinics].sort((a, b) => b.rate - a.rate);
    grid.append(card({
      title: s('cClinics'), ico: 'stetho', span: 's6', insight: L(I.clinics),
      draw: (box) => hbars(box, clin.map((c, i) => ({
        label: L(c.name), value: c.rate, valueLabel: nf(c.rate, 1), color: i === 0 ? C.green : C.blue,
        tip: `<b>${L(c.name)}</b><br>${s('hComplaints')}: ${num(nf(c.complaints))}<br>${s('hPatients')}: ${num(nf(c.patients))}<br>${s('hRate')}: ${num(nf(c.rate, 1))} ${s('per1000')}`,
      }))),
      table: () => ({ head: [s('hClinic'), s('hPatients'), s('hComplaints'), s('hRate')], rows: clin.map((c) => [L(c.name), num(nf(c.patients)), num(nf(c.complaints)), num(nf(c.rate, 1))]) }),
    }));

    grid.append(card({
      title: s('cIns'), ico: 'shield', span: 's6', insight: L(I.insurance),
      draw: (box) => rings(box, D.branches.map((b) => ({ label: L(b.name), pct: b.insurance, color: C.blue, tip: `<b>${L(b.name)}</b><br>${s('hApproval')}: ${num(`${b.insurance}%`)}` }))),
      table: () => ({ head: [s('hBranch'), s('hApproval')], rows: D.branches.map((b) => [L(b.name), num(`${b.insurance}%`)]) }),
    }));

    grid.append(card({
      title: s('cSpend'), ico: 'coin', span: 's6', insight: L(I.spend),
      draw: (box) => hbars(box, branchItems((b) => ({
        value: b.spend_per_patient, valueLabel: nf(b.spend_per_patient, 2),
        tip: `<b>${L(b.name)}</b><br>${s('hSpend')}: ${num(nf(b.spend))}<br>${s('hPer')}: ${num(nf(b.spend_per_patient, 2))}`,
      }))),
      table: () => ({ head: [s('hBranch'), s('hSpend'), s('hPer')], rows: D.branches.map((b) => [L(b.name), num(nf(b.spend)), num(nf(b.spend_per_patient, 2))]) }),
    }));
    app.append(grid);

    app.append(sectionHead(s('mapH'), 'map-sec'));
    const g2 = div('grid');
    g2.append(card({
      title: s('cMap'), ico: 'map', span: 's6', cls: 'map-card', insight: L(I.map),
      legend: legendItem(C.green, s('bubble'), 'dot'),
      draw: ksaMap,
      table: () => ({ head: [s('hBranch'), s('hPatients'), s('hShare')], rows: D.branches.map((b) => [L(b.name), num(nf(b.patients['2025'])), num(`${nf((b.patients['2025'] / total) * 100, 1)}%`)]) }),
    }));
    const listCard = document.createElement('article');
    listCard.className = 'card s6 list-card';
    listCard.style.setProperty('--d', cardIndex++);
    const maxP = Math.max(...D.branches.map((b) => b.patients['2025']));
    listCard.innerHTML = `<div class="card-h"><span class="badge">${icon('pin')}</span><h3>${s('cList')}</h3></div>
      <div class="blist">${D.branches.map((b, i) => `
        <button class="brow" type="button" data-id="${b.id}" aria-label="${esc(s('open', L(b.name)))}">
          <span class="sw" style="background:${BRANCH_COLOR[b.id]}"></span>
          <span><b>${L(b.name)}</b> <span class="meta">${num(nf(b.patients['2025']))} ${s('patientsW')}</span></span>
          <span class="go">${icon('chev', 'flip')}</span>
          <span class="bar"><span class="gx" style="width:${(b.patients['2025'] / maxP) * 100}%;--i:${i};${origin()}"></span></span>
          <span class="chips">
            <span>${s('chipSat')} <b>${num(nf(b.satisfaction['2025'], 1))}</b></span>
            <span>${s('chipIns')} <b>${num(`${b.insurance}%`)}</b></span>
            <span>${s('chipRate')} <b>${num(nf(b.complaint_rate, 1))}</b></span>
          </span>
        </button>`).join('')}</div>`;
    listCard.querySelectorAll('.brow').forEach((btn) => btn.addEventListener('click', () => { location.hash = `#/branch/${btn.dataset.id}`; }));
    g2.append(listCard);
    app.append(g2);
  }

  function branchView(app, id) {
    const b = D.branches.find((x) => x.id === id);
    const k = D.kpis;
    const I = b.insights;
    const head = div('b-head');
    head.innerHTML = `
      <button class="back" type="button">${icon('back', 'flip')}<span>${s('back')}</span></button>
      <div class="b-title"><h2>${s('branchOf', L(b.name))}</h2><p>${s('shareOf', num(nf((b.patients['2025'] / k.patients_2025) * 100, 1)))}</p></div>
      <nav class="tabs" aria-label="${s('cList')}">${D.branches.map((x) => `
        <button class="tab" type="button" data-id="${x.id}" ${x.id === id ? 'aria-current="page"' : ''}><i style="background:${BRANCH_COLOR[x.id]}"></i>${L(x.name)}</button>`).join('')}</nav>`;
    head.querySelector('.back').addEventListener('click', () => { sessionStorage.setItem('fch-back', '1'); location.hash = '#/'; });
    head.querySelectorAll('.tab').forEach((t) => t.addEventListener('click', () => { location.hash = `#/branch/${t.dataset.id}`; }));
    app.append(head);

    const kp = div('kpis');
    kp.append(
      kpiTile({ ico: 'users', label: s('kPatients'), value: b.patients['2025'], sub: `${delta(b.change_pct)}<span>${s('vs2024', '')}</span>`, i: 0 }),
      kpiTile({ ico: 'wallet', label: s('kSpp'), value: b.spend_per_patient, dec: 2, unit: s('riyal'), sub: `<span>${s('hospAvg', num(nf(k.spend_per_patient, 2)))}</span>`, i: 1 }),
      kpiTile({ ico: 'smile', label: s('kSat'), value: b.satisfaction['2025'], dec: 1, unit: s('of5'), sub: `${delta(b.satisfaction['2025'] - b.satisfaction['2024'], 1, '')}<span>${s('vs2024', '')}</span>`, i: 2 }),
      kpiTile({ ico: 'shield', label: s('kIns'), value: b.insurance, unit: '%', sub: `<span>${s('hospAvg', num(`${nf(k.insurance_approval_pct, 1)}%`))}</span>`, i: 3 }),
      kpiTile({ ico: 'msg', label: s('kComp'), value: b.complaints, sub: `<span>${s('rateSub', num(nf(b.complaint_rate, 1)))}</span>`, i: 4 }),
      kpiTile({ ico: 'trend', label: s('kRate'), value: b.complaint_rate, dec: 1, unit: s('per1000s'), sub: `<span>${s('hospAvg', num(nf(k.complaint_rate, 1)))}</span>`, i: 5 }),
    );
    app.append(kp);

    app.append(sectionHead(s('clinicsH')));
    const cl = div('clinics');
    const maxC = Math.max(...b.clinics.map((c) => c.patients));
    b.clinics.forEach((c, i) => {
      const a = document.createElement('article');
      a.className = 'card clinic enter';
      a.style.setProperty('--i', i);
      a.style.setProperty('--d', cardIndex++);
      const share = (c.patients / b.patients['2025']) * 100;
      a.innerHTML = `<div class="c-top"><span class="c-ic">${icon(c.id)}</span><b>${L(c.name)}</b></div>
        <div class="c-val"><span class="num" data-count="${c.patients}">${nf(c.patients)}</span><small>${s('patientsW')}</small></div>
        <div class="bar"><span class="gx" style="width:${(c.patients / maxC) * 100}%;--i:${i};${origin()}"></span></div>
        <div class="c-meta"><span>${num(`${nf(share, 1)}%`)}</span>${c.published
          ? `<span class="rate">${num(nf(c.rate, 1))} ${s('per1000')}</span>`
          : `<span class="held">${s('withheldWhy')}</span>`}</div>`;
      cl.append(a);
    });
    app.append(cl);

    const grid = div('grid');
    grid.style.marginTop = '18px';
    const byP = [...b.clinics].sort((x, y) => y.patients - x.patients);
    grid.append(card({
      title: s('bClinicPatients'), ico: 'users', span: 's6', insight: L(I.clinics),
      draw: (box) => hbars(box, byP.map((c, i) => ({
        label: L(c.name), value: c.patients, valueLabel: nf(c.patients), color: i === 0 ? C.green : C.blue,
        tip: `<b>${L(c.name)}</b><br>${s('hPatients')}: ${num(nf(c.patients))}<br>${s('hShare')}: ${num(`${nf((c.patients / b.patients['2025']) * 100, 1)}%`)}`,
      }))),
      table: () => ({ head: [s('hClinic'), s('hPatients'), s('hShare')], rows: byP.map((c) => [L(c.name), num(nf(c.patients)), num(`${nf((c.patients / b.patients['2025']) * 100, 1)}%`)]) }),
    }));
    const byR = [...b.clinics].sort((x, y) => (y.published - x.published) || (y.rate - x.rate));
    const topRate = Math.max(...byR.filter((c) => c.published).map((c) => c.rate));
    grid.append(card({
      title: s('bClinicRates'), ico: 'msg', span: 's6', insight: L(I.rates),
      draw: (box) => hbars(box, byR.map((c) => ({
        label: L(c.name), value: c.published ? c.rate : null, valueLabel: c.published ? nf(c.rate, 1) : s('withheld'),
        color: c.published && c.rate === topRate ? C.green : C.blue,
        tip: `<b>${L(c.name)}</b><br>${s('hComplaints')}: ${num(nf(c.complaints))}<br>${s('hPatients')}: ${num(nf(c.patients))}<br>${c.published ? `${s('hRate')}: ${num(nf(c.rate, 1))}` : s('withheldWhy')}`,
      })), { max: topRate }),
      table: () => ({ head: [s('hClinic'), s('hComplaints'), s('hPatients'), s('hRate')], rows: byR.map((c) => [L(c.name), num(nf(c.complaints)), num(nf(c.patients)), c.published ? num(nf(c.rate, 1)) : s('withheld')]) }),
    }));
    const shares = [
      { key: 'sPatients', part: b.patients['2025'], whole: k.patients_2025 },
      { key: 'sSpend', part: b.spend, whole: k.spend_sar },
      { key: 'sComplaints', part: b.complaints, whole: k.complaints },
    ].map((r) => ({ ...r, pct: (r.part / r.whole) * 100 }));
    grid.append(card({
      title: s('bShare'), ico: 'hospital', span: 's6', insight: L(I.share),
      draw: (box) => hbars(box, shares.map((r) => ({
        label: s(r.key), value: r.pct, valueLabel: `${nf(r.pct, 1)}%`, color: BRANCH_COLOR[b.id],
        tip: `<b>${s(r.key)}</b><br>${s('ofHosp', num(nf(r.part)), num(nf(r.whole)))}<br>${s('hShare')}: ${num(`${nf(r.pct, 1)}%`)}`,
      }))),
      table: () => ({ head: [s('hMetric'), s('hBranchV'), s('hHospV'), s('hShare')], rows: shares.map((r) => [s(r.key), num(nf(r.part)), num(nf(r.whole)), num(`${nf(r.pct, 1)}%`)]) }),
    }));
    grid.append(card({
      title: s('bMonthly'), ico: 'cal', span: 's6', insight: L(I.trend),
      legend: YEARS.map((y) => legendItem(YEAR_COLOR[y], y)).join(''),
      draw: (box) => lines(box, {
        series: YEARS.map((y) => ({ values: b.monthly[y], color: YEAR_COLOR[y], label: y, width: y === '2025' ? 2.6 : 1.8 })),
        labels: MONTHS[lang], endLabels: true,
        tipFor: (i) => `<b>${MONTHS[lang][i]}</b><br>${YEARS.map((y) => `${y}: ${num(nf(b.monthly[y][i]))}`).join('<br>')}`,
      }),
      table: () => ({ head: [s('hMonth'), ...YEARS], rows: MONTHS[lang].map((m, i) => [m, ...YEARS.map((y) => num(nf(b.monthly[y][i])))]) }),
    }));
    app.append(grid);
  }

  // ------------------------------------------------------------------ clock
  const tz = 'Asia/Riyadh';
  function tick() {
    const now = new Date();
    const ar = rtl();
    document.getElementById('clock-time').textContent = new Intl.DateTimeFormat(ar ? 'ar-SA-u-nu-latn' : 'en-US',
      { hour: '2-digit', minute: '2-digit', second: '2-digit', hourCycle: 'h23', timeZone: tz }).format(now);
    document.getElementById('clock-greg').innerHTML = icon('cal') + new Intl.DateTimeFormat(ar ? 'ar-SA-u-ca-gregory-nu-latn' : 'en-GB',
      { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric', timeZone: tz }).format(now);
    document.getElementById('clock-hijri').innerHTML = icon('moon') + new Intl.DateTimeFormat(ar ? 'ar-SA-u-ca-islamic-umalqura-nu-latn' : 'en-GB-u-ca-islamic-umalqura',
      { day: 'numeric', month: 'long', year: 'numeric', timeZone: tz }).format(now);
  }

  // ------------------------------------------------------------------ render and routing
  const app = document.getElementById('app');
  function render() {
    const m = location.hash.match(/^#\/branch\/(\w+)/);
    const id = m && D.branches.some((b) => b.id === m[1]) ? m[1] : null;
    const html = document.documentElement;
    html.lang = lang;
    html.dir = rtl() ? 'rtl' : 'ltr';
    html.style.setProperty('--dir', rtl() ? 1 : -1);
    html.style.setProperty('--start', rtl() ? 'right' : 'left');
    document.title = `${s('title')} | ${rtl() ? 'First Care Hospital' : 'مستشفى الرعاية الأولى'}`;
    document.getElementById('t-title').textContent = s('title');
    const lb = document.getElementById('lang-btn');
    lb.innerHTML = `${icon('globe')}<span>${s('langBtn')}</span>`;
    lb.setAttribute('aria-label', s('langLabel'));
    lb.lang = rtl() ? 'en' : 'ar';
    tick();

    io.disconnect();
    charts = [];
    cardIndex = 0;
    app.innerHTML = '';
    const view = div('view');
    app.append(view);
    if (id) branchView(view, id); else overview(view);
    charts.forEach((c) => c.draw(c.box));
    view.querySelectorAll('.card').forEach((c) => io.observe(c));
    if (!id && sessionStorage.getItem('fch-back')) {
      sessionStorage.removeItem('fch-back');
      document.getElementById('map-sec').scrollIntoView({ block: 'start' });
    } else {
      window.scrollTo(0, 0);
    }
  }

  document.getElementById('lang-btn').addEventListener('click', () => {
    lang = rtl() ? 'en' : 'ar';
    try { localStorage.setItem('fch-lang', lang); } catch (e) { /* private mode */ }
    render();
  });
  window.addEventListener('hashchange', render);
  let rz;
  window.addEventListener('resize', () => {
    clearTimeout(rz);
    rz = setTimeout(() => charts.forEach((c) => { if (c.draw !== ksaMap) c.draw(c.box); }), 160);
  });
  setInterval(tick, 1000);
  render();
})();
