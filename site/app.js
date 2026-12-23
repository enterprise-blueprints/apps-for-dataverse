'use strict'
// The Apps for Dataverse docs site. .scripts/site/build.py inlines this script into
// index.html with the site data: the modules, the docs and the search index. Each
// module's tables, choices and app come from data/<module>.js, loaded when a page
// needs them. Pages are routed on the URL hash, such as #investigations/tables/appbase_investigation,
// and a part after a colon names an element to scroll to, such as #docs/releasing:changelog.

const $ = id => document.getElementById(id)
const SITE = JSON.parse($('siteData').textContent)
const esc = x => String(x ?? '').replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;').replaceAll('"', '&quot;')
const plural = (n, one, many = one + 's') => `${n.toLocaleString()} ${n === 1 ? one : many}`
const byKey = Object.fromEntries(SITE.modules.map(m => [m.key, m]))
const docByRoute = Object.fromEntries(SITE.docs.map(d => [d.route, d]))
const arrow = '<span class="arrow" aria-hidden="true">→</span>'
const ext = '<span class="ext" aria-hidden="true">↗</span>'

// ---------- Module data ----------

const loaded = {}, waiting = {}
window.AFD = {
  loaded(key, data) {
    prepare(data)
    loaded[key] = data
    for (const resolve of waiting[key] || []) resolve(data)
    delete waiting[key]
  }
}
function load(key) {
  if (loaded[key]) return Promise.resolve(loaded[key])
  return new Promise((resolve, reject) => {
    const first = !waiting[key]
    ;(waiting[key] ||= []).push(resolve)
    if (!first) return
    const s = document.createElement('script')
    s.src = `data/${key}.js`
    s.onerror = () => { delete waiting[key]; reject(new Error(`Couldn't load data/${key}.js`)) }
    document.head.append(s)
  })
}

// Indexes the pages need: tables by name, each table's lookups and the tables that look it up,
// the app group each table sits in, and which columns use each choice.
function prepare(d) {
  d.byTable = Object.fromEntries(d.tables.map(t => [t.logical, t]))
  d.lookups = {}; d.children = {}
  for (const r of d.relationships) {
    ;(d.lookups[r.from] ||= {})[r.column] = r
    ;(d.children[r.to] ||= []).push(r)
  }
  d.groupOf = {}
  for (const g of d.app?.groups || []) for (const i of g.items) if (i.table && !d.groupOf[i.table]) d.groupOf[i.table] = g.title
  d.choiceUse = {}
  for (const t of d.tables) for (const c of t.columns) if (c.choice) (d.choiceUse[c.choice] ||= []).push([t, c])
}

// ---------- Small parts ----------

const TABLE_ICON = '<svg viewBox="0 0 24 24"><path d="M4 4h16v16H4zM4 9h16M4 14.5h16M10 9v11" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>'
function icon(svg, size = 24) {
  const src = svg || TABLE_ICON
  const root = src.slice(0, src.indexOf('>'))
  return src.replace('<svg', `<svg width="${size}" height="${size}"${root.includes(' fill=') ? '' : ' fill="currentColor"'} aria-hidden="true" focusable="false"`)
}
const badge = (svg, size = 30) => `<span class="badge">${icon(svg, size)}</span>`
const crumb = parts => `<nav class="crumb" aria-label="Breadcrumb">${parts.map(([href, title]) => href ? `<a href="${href}">${esc(title)}</a>` : `<span aria-current="page">${esc(title)}</span>`).join('<span aria-hidden="true">/</span>')}</nav>`
const tableHref = (module, logical) => `#${module}/tables/${logical}`

// A link to a table in this module or another one the site shows; plain text when it has no page.
function tableLink(ref, logical, here) {
  const module = ref.module
  if (!module) return `<span class="muted-link" title="${esc(logical)}">${esc(ref.title)}</span>`
  const other = module !== here ? ` <span class="tag">${esc(byKey[module].title)}</span>` : ''
  return `<a href="${tableHref(module, logical)}">${esc(ref.title)}</a>${other}`
}

function tiles(items, here) {
  return `<ul class="tiles">${items.map(i => {
    const inner = `${icon(i.icon, 20)}<span>${esc(i.title)}</span>`
    const other = i.module && i.module !== here ? `<span class="tag">${esc(byKey[i.module].title)}</span>` : ''
    return `<li>${i.module ? `<a class="tile" href="${tableHref(i.module, i.table)}">${inner}${other}</a>` : `<span class="tile tile--plain" title="The standard Dataverse ${esc(i.standardTitle || i.title)} table">${inner}<span class="tag">${esc(i.standardTitle && i.standardTitle !== i.title ? i.standardTitle : 'Standard')}</span></span>`}</li>`
  }).join('')}</ul>`
}

// ---------- Home ----------

const AREA_ORDER = ['core', 'features', 'foundation', 'administrative', 'compliance-security', 'external-engagement', 'financial', 'government', 'operations', 'workforce']
function moduleCard(m) {
  const latest = m.releases[0]
  return `<a href="#${m.key}" class="card area-${esc(m.area)}"><div class="line">${badge(m.icon, 32)}<span class="kicker">${esc(m.areaTitle)}</span></div>
  <h2>${esc(m.title)}</h2><p>${esc(m.summary)}</p>
  <div class="foot"><span>${plural(m.counts.tables, 'table')}</span><span>${plural(m.counts.choices, 'choice')}</span><span>${latest ? `Release ${esc(latest.version)}` : 'Not released yet'}</span>${arrow}</div></a>`
}

function home() {
  $('hero').innerHTML = `<section class="hero hero--plain" aria-labelledby="heroTitle"><div class="wrap hero__content">
  <p class="kicker">Enterprise Blueprints</p>
  <h1 id="heroTitle">Dataverse apps for public sector work</h1>
  <p>Open source solutions you can install in Microsoft Dataverse. Each module turns an area of agency work into tables, forms, views and a model-driven app, aligned to the Enterprise Blueprints library.</p>
  <label class="search"><svg width="22" height="22" viewBox="0 0 24 24" stroke="currentColor" fill="none" stroke-width="1.8" aria-hidden="true"><circle cx="10" cy="10" r="7"/><path d="m15 15 6 6"/></svg><input type="search" id="query" aria-label="Search tables, columns and choices" placeholder="Search tables, columns, choices and docs" autocomplete="off"></label>
  </div></section>`
  const groups = []
  const add = (id, title, lead, list) => list.length && groups.push(`<section class="catalog" id="${id}"><h2>${esc(title)}</h2>${lead ? `<p class="section-lead">${esc(lead)}</p>` : ''}<div class="cards">${list.map(moduleCard).join('')}</div></section>`)
  const order = m => AREA_ORDER.indexOf(m.area)
  add('base', 'Core and shared features', 'Install Core first. Every other module builds on its shared records and choices, and shared features add what several modules use.', SITE.modules.filter(m => m.area === 'core' || m.area === 'features'))
  add('foundation', 'Foundation solutions', 'Each foundation solution holds the records several domain modules in one area share, such as the case records that appeals and courts both use. A domain module brings the ones it needs.', SITE.modules.filter(m => m.area === 'foundation'))
  add('domains', 'Domain modules', 'Each domain module covers one area of agency work. Install only the ones you need.', SITE.modules.filter(m => !['core', 'features', 'foundation'].includes(m.area)).sort((a, b) => order(a) - order(b)))
  $('view').innerHTML = `<div id="results" aria-live="polite"></div><div id="catalog">${groups.join('')}</div>`
  $('bands').innerHTML = `<section class="section-band section-band--muted" aria-labelledby="layersHeading"><div class="wrap">
  <div class="section-intro"><h2 id="layersHeading">How the modules fit together</h2><p>The modules come in four layers. An agency installs Core, then any shared features and foundation solutions a module needs, then only the domain modules it uses. A domain module depends on the layers below it, never on another domain module.</p></div>
  <ol class="steps"><li><strong>Core</strong> holds the records every module shares, such as organization units, locations, programs and people.</li><li><strong>Shared features</strong> add capabilities several modules use, such as knowledge articles.</li><li><strong>Foundation solutions</strong> hold the records several domain modules in one area share, such as cases that appeals and courts both use.</li><li><strong>Domain modules</strong> each cover one area of agency work, such as investigations or asset management.</li></ol>
  <p class="hero__actions"><a class="button button--primary" href="#docs/design-conventions">Read the design conventions</a><a class="button" href="${esc(SITE.library)}" rel="noopener">Explore the library ${ext}</a></p></div></section>
  <section class="section-band" aria-labelledby="sourceHeading"><div class="wrap"><div class="section-intro"><p class="kicker">Built from the source</p><h2 id="sourceHeading">What you see is what installs</h2><p>Every module page is generated from the solution files in the repository: the tables, columns, choices, forms, views and navigation are the ones the solution installs. Where a column has no description yet, the page says so, and filling those in is ongoing work.</p></div></div></section>`
  const q = $('query')
  q.addEventListener('input', () => {
    showResults(q.value)
    // Keep the search in the address, so it can be shared, without re-rendering the page.
    history.replaceState(null, '', q.value.trim() ? `#search/${encodeURIComponent(q.value.trim())}` : '#')
    lastPath = q.value.trim() ? `search/${q.value.trim()}` : ''
  })
}

function searchIndex() {
  if (searchIndex.all) return searchIndex.all
  const all = SITE.search.map(([kind, title, logical, module, route, context]) => ({ kind, title, logical, module, route, context }))
  for (const d of SITE.docs) all.push({ kind: 'doc', title: d.title, logical: '', module: null, route: d.route, context: d.summary })
  return (searchIndex.all = all)
}
const KIND_ORDER = { table: 0, choice: 1, doc: 2, column: 3 }
const KIND_TITLE = { table: 'Tables', choice: 'Choices', doc: 'Docs', column: 'Columns' }
function showResults(query) {
  const words = query.toLowerCase().split(/\s+/).filter(Boolean)
  $('catalog').hidden = words.length > 0
  if (!words.length) { $('results').innerHTML = ''; return }
  const q = words.join(' ')
  const hits = searchIndex().filter(e => { const hay = `${e.title} ${e.logical}`.toLowerCase(); return words.every(w => hay.includes(w)) })
  const rank = e => { const t = e.title.toLowerCase(); return t === q ? 0 : t.startsWith(q) ? 1 : 2 }
  hits.sort((a, b) => KIND_ORDER[a.kind] - KIND_ORDER[b.kind] || rank(a) - rank(b) || a.title.localeCompare(b.title))
  if (!hits.length) { $('results').innerHTML = `<p class="empty">Nothing matches “${esc(query)}”. Try a shorter word, or part of a schema name such as <code>casestatus</code>.</p>`; return }
  const shown = hits.slice(0, 120)
  const sections = Object.keys(KIND_ORDER).map(kind => {
    const list = shown.filter(e => e.kind === kind)
    if (!list.length) return ''
    return `<div class="list"><h2>${KIND_TITLE[kind]} <span class="count">${hits.filter(e => e.kind === kind).length}</span></h2>${list.map(e => {
      const where = [e.module && byKey[e.module].title, e.context].filter(Boolean).join(' · ')
      return `<a class="item" href="#${esc(e.route)}"><div><strong>${esc(e.title)}</strong>${e.logical ? `<small><code>${esc(e.logical)}</code></small>` : ''}</div><p>${esc(where)}</p>${arrow}</a>`
    }).join('')}</div>`
  }).join('')
  $('results').innerHTML = `<p class="results-count">${plural(hits.length, 'match', 'matches')}${hits.length > shown.length ? `, showing the first ${shown.length}` : ''}</p>${sections}`
}

// ---------- Module pages ----------

const MODULE_TABS = [['', 'Overview'], ['tables', 'Data model'], ['choices', 'Choices'], ['app', 'App'], ['changes', 'Changes']]
function moduleHeader(m, tab, extraCrumbs = []) {
  const counts = { tables: m.counts.tables, choices: m.counts.choices }
  return `${crumb([['#', 'Modules'], ...(extraCrumbs.length || tab ? [[`#${m.key}`, m.title]] : [[null, m.title]]), ...extraCrumbs])}
  <div class="heading area-${esc(m.area)}">${badge(m.icon, 40)}<div><p class="kicker">${esc(kicker(m))}</p><h1>${esc(m.title)}</h1></div></div>
  <p class="lead">${esc(m.summary)}</p>
  <nav class="tabs" aria-label="${esc(m.title)} pages">${MODULE_TABS.map(([k, title]) => `<a href="#${m.key}${k ? '/' + k : ''}"${k === tab ? ' class="active" aria-current="page"' : ''}>${title}${counts[k] != null ? ` <span class="count">${counts[k]}</span>` : ''}</a>`).join('')}</nav>`
}

const kicker = m => m.area === 'core' ? 'Core · installs first' : m.area === 'features' ? 'Shared feature' : m.area === 'foundation' ? 'Foundation solution' : `${m.areaTitle} · Domain module`

// The module's downloads, requirements, library links and source. On a wide screen the Details panel
// starts on these; on a narrow one they sit on the page.
function moduleAbout(m) {
  const latest = m.releases[0]
  const download = latest
    ? `<div class="box download"><h3>Download</h3><p class="small">Release ${esc(latest.version)}${latest.date ? ` · ${esc(formatDate(latest.date))}` : ''}</p>
      <p class="download__buttons"><a class="button button--primary" href="${esc(latest.managed)}">Managed solution</a><a class="button" href="${esc(latest.unmanaged)}">Unmanaged</a></p>
      <p class="small">Install the managed solution in test and production. Use the unmanaged one in a development environment where you customize the module.</p>
      <p class="small"><a href="${esc(latest.page)}" rel="noopener">Release notes ${ext}</a> · <a href="${esc(SITE.repo)}/releases" rel="noopener">All releases ${ext}</a></p></div>`
    : `<div class="box download"><h3>Download</h3><p class="small">This module hasn't been released from this repository yet. Version ${esc(m.version)} is in the source, and you can build it from there.</p><p class="small"><a href="${esc(SITE.repo)}/tree/main/${esc(m.path)}" rel="noopener">Source folder ${ext}</a></p></div>`
  const requires = m.requires.length
    ? `<div class="box"><h3>Install first</h3><ul class="plain">${m.requires.map(r => `<li>${r.module ? `<a href="#${r.module}">${esc(r.title)}</a>` : esc(r.title)} ${esc(r.version)} or later</li>`).join('')}</ul></div>` : ''
  const usedBy = m.usedBy.length
    ? `<div class="box"><h3>Used by</h3><p class="small">${plural(m.usedBy.length, 'solution')} in the repository require this one.</p><ul class="plain columns">${m.usedBy.map(t => `<li>${byKeyTitle(t)}</li>`).join('')}</ul></div>` : ''
  const library = m.library || m.crosswalk
    ? `<div class="box"><h3>In the library</h3><p class="small">How this module compares with the matching domain in the Enterprise Blueprints library.</p><ul class="plain">${m.library ? `<li><a href="${esc(m.library)}" rel="noopener">Library domain ${ext}</a></li>` : ''}${m.crosswalk ? `<li><a href="#${esc(m.crosswalk)}">Crosswalk with the library</a></li>` : ''}</ul></div>` : ''
  const source = `<div class="box"><h3>Source</h3><ul class="plain"><li><a href="${esc(SITE.repo)}/tree/main/${esc(m.path)}" rel="noopener">Solution folder ${ext}</a></li><li><code>${esc(m.unique)}</code></li>${m.sampleData ? `<li><a href="${esc(SITE.repo)}/tree/main/${esc(m.path)}/sample-data" rel="noopener">Sample data ${ext}</a></li>` : ''}</ul></div>`
  return download + requires + usedBy + library + source
}

function overview(m, d) {
  const c = m.counts
  const stats = `<dl class="stats"><div><dt>Tables</dt><dd><a href="#${m.key}/tables">${c.tables}</a></dd></div><div><dt>Columns</dt><dd>${c.columns.toLocaleString()}</dd></div><div><dt>Choices</dt><dd><a href="#${m.key}/choices">${c.choices}</a></dd></div><div><dt>Forms</dt><dd>${c.forms}</dd></div><div><dt>Views</dt><dd>${c.views}</dd></div></dl>
  <p class="small described">${c.described} of ${c.columns} columns have a description so far.</p>`
  const notes = d.design
    ? `<h2 class="section-title">Design notes</h2><div class="prose">${d.design}</div>`
    : `<h2 class="section-title">What's in it</h2><p class="section-lead">This module has no design notes yet. Here are its tables, grouped as they appear in the app.</p>${groupMap(m, d)}`
  return `${stats}<div class="about-narrow">${moduleAbout(m)}</div>${notes}`
}
function byKeyTitle(title) {
  const m = SITE.modules.find(x => x.title === title)
  return m ? `<a href="#${m.key}">${esc(title)}</a>` : esc(title)
}
function formatDate(iso) {
  const [y, mo, da] = iso.split('-').map(Number)
  return new Date(y, mo - 1, da).toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' })
}

function groupMap(m, d) {
  const placed = new Set(), groups = []
  for (const g of d.app?.groups || []) {
    const items = g.items.filter(i => i.table)
    items.forEach(i => placed.add(i.table))
    if (items.length) groups.push([g.title, items])
  }
  const rest = d.tables.filter(t => !placed.has(t.logical)).map(t => ({ table: t.logical, title: t.title, icon: t.icon, module: m.key }))
  if (rest.length) groups.push([groups.length ? 'Other tables' : 'Tables', rest])
  return `<div class="groups">${groups.map(([title, items]) => `<section class="group"><h2>${esc(title)}</h2>${tiles(items, m.key)}</section>`).join('')}</div>`
}

const DM_VIEWS = [['map', 'Map'], ['diagram', 'Diagram'], ['list', 'List']]
function dataModel(m, d) {
  const list = [...d.tables].sort((a, b) => a.title.localeCompare(b.title)).map(t =>
    `<a class="item" href="${tableHref(m.key, t.logical)}"><div><strong>${esc(t.title)}</strong><small><code>${esc(t.logical)}</code></small></div><p>${t.description ? esc(t.description) : '<span class="none">No description yet.</span>'}<small>${plural(t.columns.length, 'column')}${d.groupOf[t.logical] ? ` · ${esc(d.groupOf[t.logical])}` : ''}${t.extends ? ' · Adds columns to a standard table' : ''}</small></p>${arrow}</a>`).join('')
  let view = 'map'
  try { view = DM_VIEWS.some(([k]) => k === localStorage.getItem('afd-dm-view')) ? localStorage.getItem('afd-dm-view') : 'map' } catch {}
  const panels = {
    map: `<p class="section-lead">The module's ${plural(d.tables.length, 'table')}, grouped as they appear in the app's navigation.</p>${groupMap(m, d)}`,
    diagram: `<div class="erd-tools"><p class="section-lead">Each line joins a table, at the crow's foot, to a table it looks up. Hover over a table to trace its relationships, and select it to preview it.</p>
      <label class="check"><input type="checkbox" id="erdExternal"> Include tables from Core and standard tables</label></div><div class="erd" id="erd"></div>`,
    list: `<div class="list"><h2>All tables <span class="count">${d.tables.length}</span></h2>${list}</div>`,
  }
  return `<div class="viewTabs" role="tablist" aria-label="Data model views">${DM_VIEWS.map(([k, title]) => `<button type="button" role="tab" id="dmtab-${k}" aria-controls="dm-${k}" aria-selected="${k === view}" tabindex="${k === view ? 0 : -1}" data-view="${k}">${title}</button>`).join('')}</div>
  ${DM_VIEWS.map(([k]) => `<div class="viewPanel" role="tabpanel" id="dm-${k}" aria-labelledby="dmtab-${k}"${k === view ? '' : ' hidden'}>${panels[k]}</div>`).join('')}`
}

// Switches the Data model views, remembers the choice and draws the diagram when it shows.
function wireDataModel(m, d) {
  const tabs = [...document.querySelectorAll('.viewTabs [data-view]')]
  if (!tabs.length) return
  const show = key => {
    for (const t of tabs) { const on = t.dataset.view === key; t.setAttribute('aria-selected', on); t.tabIndex = on ? 0 : -1; $('dm-' + t.dataset.view).hidden = !on }
    try { localStorage.setItem('afd-dm-view', key) } catch {}
    if (key === 'diagram') drawErd(m, d)
  }
  for (const t of tabs) {
    t.addEventListener('click', () => show(t.dataset.view))
    t.addEventListener('keydown', e => {
      const i = tabs.indexOf(t), next = e.key === 'ArrowRight' ? tabs[(i + 1) % tabs.length] : e.key === 'ArrowLeft' ? tabs[(i + tabs.length - 1) % tabs.length] : null
      if (next) { e.preventDefault(); next.focus(); show(next.dataset.view) }
    })
  }
  $('erdExternal').addEventListener('change', () => drawErd(m, d))
  // Redraw when the column changes width, such as when Details is hidden or the window resizes.
  let last = 0
  new ResizeObserver(() => {
    const w = $('erd')?.clientWidth || 0
    if (w && Math.abs(w - last) > 8 && !$('dm-diagram').hidden) { last = w; drawErd(m, d) }
  }).observe($('erd'))
  if (!$('dm-diagram').hidden) drawErd(m, d)
}

// ---------- Relationship diagram ----------
// A layered diagram of the module's tables. A table sits below every table it looks up, so setup and
// reference tables are at the top. Each layer wraps into rows that fit the column, so text stays at
// full size. Within a layer, tables move toward the ones they connect to, to cut down crossings.

const ERD = { W: 196, H: 40, GX: 20, GY: 14, GAP: 56, PAD: 12 }
let erdSelected = null
function erdGraph(m, d, external) {
  const own = new Set(d.tables.map(t => t.logical))
  const nodes = new Map(d.tables.map(t => [t.logical, { id: t.logical, title: t.title, module: m.key, own: true, icon: t.icon }]))
  const edges = new Map()
  for (const r of d.relationships) {
    if (!own.has(r.from) || (!own.has(r.to) && !external)) continue
    if (!nodes.has(r.to)) nodes.set(r.to, { id: r.to, title: r.toRef.title, module: r.toRef.module, own: false, icon: d.externalIcons?.[r.to] })
    const key = `${r.from}>${r.to}`
    const col = d.byTable[r.from]?.columns.find(c => c.logical === r.column)?.title || r.column
    if (edges.has(key)) edges.get(key).columns.push(col)
    else edges.set(key, { from: r.from, to: r.to, columns: [col] })
  }
  return { nodes, edges: [...edges.values()] }
}

function erdLayout(graph, d, width) {
  const { W, H, GX, GY, GAP, PAD } = ERD
  const ids = [...graph.nodes.keys()]
  const parents = new Map(ids.map(id => [id, []])), children = new Map(ids.map(id => [id, []]))
  for (const e of graph.edges) if (e.from !== e.to) { parents.get(e.from).push(e.to); children.get(e.to).push(e.from) }
  // Layer: one below the lowest table it looks up. A lookup that closes a loop doesn't count.
  const rank = new Map(), state = new Map()
  const visit = id => {
    if (rank.has(id)) return rank.get(id)
    if (state.get(id)) return -1
    state.set(id, true)
    let r = 0
    for (const p of parents.get(id)) { const pr = visit(p); if (pr >= 0) r = Math.max(r, pr + 1) }
    rank.set(id, r)
    return r
  }
  const linked = ids.filter(id => parents.get(id).length || children.get(id).length)
  const loose = ids.filter(id => !linked.includes(id))
  linked.forEach(visit)
  const layers = []
  const groupIndex = id => { const g = d.groupOf[id]; const i = (d.app?.groups || []).findIndex(x => x.title === g); return i < 0 ? 99 : i }
  for (const id of linked) (layers[rank.get(id)] ||= []).push(id)
  for (const layer of layers) layer?.sort((a, b) => groupIndex(a) - groupIndex(b) || graph.nodes.get(a).title.localeCompare(graph.nodes.get(b).title))
  const perRow = Math.max(1, Math.floor((width - 2 * PAD + GX) / (W + GX)))
  const place = () => {
    const pos = new Map()
    let y = PAD
    const rows = []
    for (const layer of [...layers.filter(Boolean), ...(loose.length ? [loose] : [])]) {
      for (let i = 0; i < layer.length; i += perRow) {
        const row = layer.slice(i, i + perRow)
        const x0 = Math.max(PAD, (width - (row.length * W + (row.length - 1) * GX)) / 2)
        row.forEach((id, j) => pos.set(id, { x: x0 + j * (W + GX), y }))
        y += H + GY
      }
      rows.push(y)
      y += GAP - GY
    }
    return { pos, height: y - GAP + GY + PAD }
  }
  // Move each table toward the average position of the tables it connects to, a few times each way.
  const center = (pos, list) => list.length ? list.reduce((s, id) => s + pos.get(id).x, 0) / list.length : null
  for (let sweep = 0; sweep < 4; sweep++) {
    const { pos } = place()
    const order = sweep % 2 ? [...layers.keys()].reverse() : [...layers.keys()]
    for (const r of order) {
      const layer = layers[r]
      if (!layer) continue
      const key = id => center(pos, sweep % 2 ? children.get(id) : parents.get(id)) ?? pos.get(id).x
      layer.sort((a, b) => key(a) - key(b))
    }
  }
  const { pos, height } = place()
  return { pos, height, loose, looseY: loose.length ? pos.get(loose[0]).y : null }
}

function wrapTitle(title, max = 24) {
  const words = title.split(' '), lines = ['']
  for (const w of words) {
    const line = lines.at(-1)
    if (!line || (line + ' ' + w).length <= max) lines[lines.length - 1] = line ? line + ' ' + w : w
    else lines.push(w)
  }
  if (lines.length > 2) lines.splice(2, lines.length, lines[1].length > max - 1 ? lines[1].slice(0, max - 1) + '…' : lines[1] + '…')
  return lines.map(l => l.length > max ? l.slice(0, max - 1) + '…' : l)
}

function drawErd(m, d) {
  const host = $('erd')
  if (!host || !host.clientWidth) return
  const { W, H } = ERD
  const graph = erdGraph(m, d, $('erdExternal')?.checked)
  const width = Math.max(host.clientWidth, W + 2 * ERD.PAD)
  const { pos, height, loose, looseY } = erdLayout(graph, d, width)
  // Spread each table's line ends along its top and bottom edges, in the order of the other ends.
  const ends = new Map()
  const slot = (id, side, e, other) => { const k = id + side; if (!ends.has(k)) ends.set(k, []); ends.get(k).push({ e, other }) }
  for (const e of graph.edges) {
    if (e.from === e.to) continue
    const a = pos.get(e.from), b = pos.get(e.to)
    if (b.y + H <= a.y) { slot(e.from, 'top', e, b.x); slot(e.to, 'bottom', e, a.x) }
    else if (b.y >= a.y + H) { slot(e.from, 'bottom', e, b.x); slot(e.to, 'top', e, a.x) }
  }
  const offset = new Map()
  for (const [k, list] of ends) {
    list.sort((p, q) => p.other - q.other)
    list.forEach(({ e }, i) => offset.set(k + '|' + e.from + '>' + e.to, (i + 1) / (list.length + 1)))
  }
  const at = (id, side, e) => {
    const p = pos.get(id), f = offset.get(id + side + '|' + e.from + '>' + e.to) ?? .5
    return { x: p.x + W * (.15 + .7 * f), y: side === 'top' ? p.y : p.y + H }
  }
  let lines = ''
  for (const e of graph.edges) {
    const a = pos.get(e.from), b = pos.get(e.to)
    const tip = `<title>${esc(graph.nodes.get(e.from).title)} looks up ${esc(graph.nodes.get(e.to).title)} (${esc(e.columns.join(', '))})</title>`
    let path, marks = ''
    if (e.from === e.to) {
      path = `M${a.x + W} ${a.y + 10} C ${a.x + W + 15} ${a.y + 6}, ${a.x + W + 15} ${a.y + H - 6}, ${a.x + W} ${a.y + H - 10}`
    } else if (b.y + H <= a.y || b.y >= a.y + H) {
      const up = b.y + H <= a.y
      const s = at(e.from, up ? 'top' : 'bottom', e), t = at(e.to, up ? 'bottom' : 'top', e)
      const k = Math.max(24, Math.abs(s.y - t.y) / 2), dir = up ? -1 : 1
      path = `M${s.x} ${s.y} C ${s.x} ${s.y + dir * k}, ${t.x} ${t.y - dir * k}, ${t.x} ${t.y}`
      marks = `<path class="erd-mark" d="M${s.x - 6} ${s.y} L${s.x} ${s.y + dir * 10} L${s.x + 6} ${s.y} M${t.x - 6} ${t.y - dir * 7} L${t.x + 6} ${t.y - dir * 7}"/>`
    } else {
      const right = b.x > a.x
      const sx = right ? a.x + W : a.x, tx = right ? b.x : b.x + W
      path = `M${sx} ${a.y + H / 2} C ${(sx + tx) / 2} ${a.y + H / 2}, ${(sx + tx) / 2} ${b.y + H / 2}, ${tx} ${b.y + H / 2}`
    }
    lines += `<g class="erd-edge" data-from="${esc(e.from)}" data-to="${esc(e.to)}">${tip}<path class="erd-hit" d="${path}"/><path class="erd-line" d="${path}"/>${marks}</g>`
  }
  let boxes = ''
  for (const [id, n] of graph.nodes) {
    const p = pos.get(id)
    const text = wrapTitle(n.title)
    const ty = p.y + H / 2 + (text.length === 1 ? 4.5 : -2.5)
    const glyph = n.icon || TABLE_ICON
    const iconSvg = glyph.replace('<svg', `<svg x="${p.x + 10}" y="${p.y + H / 2 - 9}" width="18" height="18"${glyph.slice(0, glyph.indexOf('>')).includes(' fill=') ? '' : ' fill="currentColor"'}`)
    const label = `<rect class="erd-box${n.own ? '' : ' erd-box--other'}" x="${p.x}" y="${p.y}" width="${W}" height="${H}" rx="7"/><g class="erd-icon">${iconSvg}</g>${text.map((l, i) => `<text x="${p.x + 36}" y="${ty + i * 14}">${esc(l)}</text>`).join('')}`
    const tip = `<title>${esc(n.title)}${n.own ? '' : n.module ? ` (${esc(byKey[n.module].title)})` : ' (standard table)'}</title>`
    boxes += n.module ? `<a class="erd-node" href="${tableHref(n.module, id)}" data-id="${esc(id)}">${tip}${label}</a>` : `<g class="erd-node erd-node--plain" data-id="${esc(id)}">${tip}${label}</g>`
  }
  const looseLabel = loose.length ? `<text class="erd-note" x="${ERD.PAD}" y="${looseY - 10}">Not linked to other tables in this module</text>` : ''
  host.innerHTML = `<svg viewBox="0 0 ${width} ${height}" width="${width}" height="${height}" role="img" aria-label="Relationships between the tables in ${esc(m.title)}">${lines}${looseLabel}${boxes}</svg>`
  const svg = host.querySelector('svg')
  const focus = id => {
    svg.classList.toggle('focusing', !!id)
    const near = new Set(id ? [id] : [])
    for (const g of svg.querySelectorAll('.erd-edge')) {
      const lit = !!id && (g.dataset.from === id || g.dataset.to === id)
      g.classList.toggle('lit', lit)
      if (lit) { near.add(g.dataset.from); near.add(g.dataset.to) }
    }
    for (const n of svg.querySelectorAll('.erd-node')) n.classList.toggle('lit', near.has(n.dataset.id))
  }
  svg.addEventListener('mouseover', e => { const n = e.target.closest('.erd-node'); if (n) focus(n.dataset.id) })
  svg.addEventListener('mouseleave', () => focus(erdSelected))
  svg.addEventListener('focusin', e => { const n = e.target.closest('.erd-node'); if (n) focus(n.dataset.id) })
  svg.addEventListener('click', e => { const n = e.target.closest('.erd-node'); erdSelected = n ? n.dataset.id : null; focus(erdSelected) })
  if (erdSelected && !graph.nodes.has(erdSelected)) erdSelected = null
  focus(erdSelected)
}

// ---------- Table page ----------

function tablePage(m, d, logical) {
  const t = d.byTable[logical]
  if (!t) return notFound(`The ${m.title} module has no table named ${logical}.`)
  const lookups = d.lookups[logical] || {}
  const rows = t.columns.map(c => {
    let type = esc(c.type)
    const rel = lookups[c.logical]
    if (rel) type += ` to ${tableLink(rel.toRef, rel.to, m.key)}`
    if (c.options) {
      const name = c.choiceTitle ? (c.choiceModule ? `<a href="#${c.choiceModule}/choices:${esc(c.choice)}">${esc(c.choiceTitle)}</a>${c.choiceModule !== m.key ? ` <span class="tag">${esc(byKey[c.choiceModule].title)}</span>` : ''}` : esc(c.choiceTitle)) : 'its own values'
      type += `: ${name}<details><summary>${plural(c.options.length, 'value')}</summary><ul class="opts">${c.options.map(o => `<li>${esc(o.label)}</li>`).join('')}</ul></details>`
    }
    if (c.maxLength && c.type !== 'Multiple lines of text') type += ` <span class="small">· up to ${c.maxLength.toLocaleString()} characters</span>`
    return `<tr id="col-${esc(c.logical)}"><th scope="row"><a class="col-link" href="#${m.key}/tables/${logical}:col-${esc(c.logical)}"><strong>${esc(c.title)}</strong></a>${c.logical === t.primary ? ' <span class="tag">Primary name</span>' : ''}<code>${esc(c.logical)}</code></th><td>${type}</td><td>${c.required ? `<span class="req req--${c.required.toLowerCase()}">${esc(c.required)}</span>` : ''}</td><td>${c.description ? esc(c.description) : '<span class="none">No description yet.</span>'}</td></tr>`
  }).join('')
  const columns = `<h2 class="section-title" id="columns">Columns <span class="count">${t.columns.length}</span></h2>
  <div class="table-scroll"><table class="cols"><thead><tr><th scope="col">Column</th><th scope="col">Type</th><th scope="col">Required</th><th scope="col">Description</th></tr></thead><tbody>${rows}</tbody></table></div>
  <p class="small">${t.extends ? 'This is a standard Dataverse table. The list shows only the columns this module adds.' : 'Every table also has the standard columns Owner, Status, Status Reason, Created On, Created By, Modified On and Modified By, which aren\'t listed here.'}</p>`
  const forms = t.forms.map(f => `<h3>${esc(f.title || 'Main form')}</h3>${f.tabs.map(tab => `<div class="form-tab">${f.tabs.length > 1 ? `<h4>${esc(tab.title)}</h4>` : ''}<div class="form-sections">${tab.sections.map(s => `<section class="form-section"><h5>${esc(s.title)}</h5>${s.fields.length ? `<ul class="plain">${s.fields.map(x => `<li><a href="#${m.key}/tables/${logical}:col-${esc(x.logical)}">${esc(x.title)}</a></li>`).join('')}</ul>` : ''}${s.grids.map(g => `<p class="grid-ref">${icon(gridIcon, 16)} ${esc(g.title || 'Related records')}${g.table ? `: ${tableLink(refOf(d, g.table), g.table, m.key)}` : ''}</p>`).join('')}</section>`).join('')}</div></div>`).join('')}`).join('')
  const views = t.views.length ? `<h2 class="section-title" id="views">Views <span class="count">${t.views.length}</span></h2><ul class="views">${t.views.map(v => `<li><strong>${esc(v.title)}</strong>${v.default ? ' <span class="tag">Default</span>' : ''}<div class="chips">${v.columns.map(c => `<span>${esc(c)}</span>`).join('')}</div></li>`).join('')}</ul>` : ''
  const facts = `<dl class="facts"><div><dt>Schema name</dt><dd><code>${esc(t.schema)}</code></dd></div>${t.plural ? `<div><dt>Plural</dt><dd>${esc(t.plural)}</dd></div>` : ''}<div><dt>Ownership</dt><dd>${esc(t.ownership)}</dd></div>${d.groupOf[logical] ? `<div><dt>In the app</dt><dd>${esc(d.groupOf[logical])}</dd></div>` : ''}</dl>`
  return `${crumb([['#', 'Modules'], [`#${m.key}`, m.title], [`#${m.key}/tables`, 'Data model'], [null, t.title]])}
  <div class="heading area-${esc(m.area)}">${badge(t.icon, 40)}<div><p class="kicker">Table${t.extends ? ' · Standard table this module extends' : ''}</p><h1>${esc(t.title)}</h1></div></div>
  <p class="lead">${t.description ? esc(t.description) : '<span class="none">No description yet.</span>'}</p>${facts}
  ${relationshipSection(m, d, t)}${columns}${t.forms.length ? `<h2 class="section-title" id="form">Form</h2>${forms}` : ''}${views}`
}
const gridIcon = '<svg viewBox="0 0 24 24"><path d="M3 5h18v14H3zM3 10h18M3 14.5h18" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>'
function refOf(d, logical) {
  if (d.byTable[logical]) return { title: d.byTable[logical].title, module: d.key }
  const r = d.relationships.find(r => r.to === logical) || d.relationships.find(r => r.from === logical)
  return r ? (r.to === logical ? r.toRef : r.fromRef) : { title: logical, module: null }
}

// The table in the middle, the tables it looks up on the right and the tables that look it up on the left.
function relationshipSection(m, d, t) {
  const group = (rels, side) => {
    const map = new Map()
    for (const r of rels) {
      const logical = side === 'to' ? r.to : r.from
      const ref = side === 'to' ? r.toRef : r.fromRef
      if (!map.has(logical)) map.set(logical, { logical, ref, via: [] })
      const col = side === 'to' ? d.byTable[r.from]?.columns.find(c => c.logical === r.column) : d.byTable[r.from]?.columns.find(c => c.logical === r.column)
      map.get(logical).via.push(col ? col.title : r.column)
    }
    return [...map.values()].sort((a, b) => a.ref.title.localeCompare(b.ref.title))
  }
  const parents = group(Object.values(d.lookups[t.logical] || {}), 'to')
  const children = group((d.children[t.logical] || []).filter(r => r.from !== t.logical), 'from')
  if (!parents.length && !children.length) return ''
  const W = 270, H = 36, GAP = 10, TOP = 34, X = [0, 340, 680], total = 950
  const rows = Math.max(parents.length, children.length, 1)
  const height = TOP + rows * (H + GAP)
  const cy = TOP + (rows * (H + GAP) - GAP) / 2
  const fit = s => s.length > 34 ? s.slice(0, 33) + '…' : s
  const box = (x, y, item, cls) => {
    const label = `<rect class="${cls}" x="${x}" y="${y}" width="${W}" height="${H}" rx="7"/><text x="${x + 12}" y="${y + H / 2 + 5}">${esc(fit(item.ref.title))}</text>`
    const tip = `<title>${esc(item.ref.title)}: ${esc(item.via.join(', '))}</title>`
    if (!item.ref.module) return `<g class="rd-plain">${tip}${label}</g>`
    return `<a href="${tableHref(item.ref.module, item.logical)}">${tip}${label}</a>`
  }
  const startY = n => TOP + (rows - n) * (H + GAP) / 2
  let svg = `<text class="rd-head" x="${X[0]}" y="18">Looked up by</text><text class="rd-head" x="${X[2]}" y="18">Looks up</text>`
  children.forEach((c, i) => { const y = startY(children.length) + i * (H + GAP); svg += `<path class="rd-line" d="M${X[0] + W} ${y + H / 2} C ${X[0] + W + 35} ${y + H / 2}, ${X[1] - 35} ${cy}, ${X[1]} ${cy}"/>` })
  parents.forEach((p, i) => { const y = startY(parents.length) + i * (H + GAP); svg += `<path class="rd-line" d="M${X[1] + W} ${cy} C ${X[1] + W + 35} ${cy}, ${X[2] - 35} ${y + H / 2}, ${X[2]} ${y + H / 2}"/>` })
  children.forEach((c, i) => { svg += box(X[0], startY(children.length) + i * (H + GAP), c, 'rd-box') })
  parents.forEach((p, i) => { svg += box(X[2], startY(parents.length) + i * (H + GAP), p, 'rd-box') })
  svg += `<rect class="rd-center" x="${X[1]}" y="${cy - H / 2 - 4}" width="${W}" height="${H + 8}" rx="8"/><text class="rd-center-text" x="${X[1] + W / 2}" y="${cy + 5}" text-anchor="middle">${esc(fit(t.title))}</text>`
  const empty = side => `<text class="rd-none" x="${X[side]}" y="${TOP + 22}">None</text>`
  if (!children.length) svg += empty(0)
  if (!parents.length) svg += empty(2)
  return `<h2 class="section-title" id="relationships">Relationships</h2>
  <p class="small">${plural(parents.length, 'table')} this table looks up, and ${plural(children.length, 'table')} that look it up. Hover over a table to see the lookup columns.</p>
  <div class="diagram"><svg viewBox="0 0 ${total} ${height}" width="${total}" role="img" aria-label="Relationships of ${esc(t.title)}">${svg}</svg></div>`
}

// ---------- Choices, app and changes ----------

function choicesPage(m, d) {
  const card = (c, own) => {
    const use = own ? (d.choiceUse[c.name] || []) : d.tables.flatMap(t => t.columns.filter(x => x.choice === c.name).map(x => [t, x]))
    const where = own ? '' : `<p class="small">Defined in ${c.module ? `<a href="#${c.module}/choices:${esc(c.name)}">${esc(c.moduleTitle)}</a>` : esc(c.moduleTitle)}.</p>`
    return `<section class="box choice" id="${esc(c.name)}"><div class="line"><h3>${esc(c.title)}</h3><code>${esc(c.name)}</code></div>${c.description ? `<p>${esc(c.description)}</p>` : ''}${where}
    ${use.length ? `<p class="small used">Used by ${use.map(([t, x]) => `<a href="#${m.key}/tables/${t.logical}:col-${esc(x.logical)}">${esc(t.title)}: ${esc(x.title)}</a>`).join(', ')}</p>` : '<p class="small used">No column in this module uses it yet.</p>'}
    <table class="opts-table"><thead><tr><th scope="col">Value</th><th scope="col">Number</th></tr></thead><tbody>${c.options.map(o => `<tr><td>${esc(o.label)}</td><td><code>${o.value}</code></td></tr>`).join('')}</tbody></table></section>`
  }
  const own = [...d.choices].sort((a, b) => a.title.localeCompare(b.title))
  return `<p class="section-lead">The global choices this module defines. Each column that uses one lists its values on its table's page too.</p>
  <div class="choice-grid">${own.map(c => card(c, true)).join('') || '<p>This module defines no global choices.</p>'}</div>
  ${d.externalChoices.length ? `<h2 class="section-title">Choices from other modules</h2><p class="section-lead">Choices this module's columns use from the modules it builds on. The design conventions favor reusing a Core choice when one fits.</p><div class="choice-grid">${d.externalChoices.map(c => card(c, false)).join('')}</div>` : ''}`
}

function appPage(m, d) {
  if (!d.app) return '<p>This module has no model-driven app.</p>'
  return `<div class="app-intro"><h2>${esc(d.app.title || m.title)}</h2>${d.app.description ? `<p>${esc(d.app.description)}</p>` : ''}<p class="small">The app's navigation, in the order it appears in the left pane. Open a table to see its form and views.</p></div>
  <div class="groups">${d.app.groups.map(g => `<section class="group"><h2>${esc(g.title)}</h2>${tiles(g.items.filter(i => i.table), m.key)}</section>`).join('')}</div>`
}

const changesPage = (m, d) => d.changelog ? `<div class="prose changelog">${d.changelog}</div>` : '<p>This module has no changelog yet.</p>'

// ---------- Docs ----------

function docsIndex() {
  const item = d => `<a class="item" href="#${esc(d.route)}"><div><strong>${esc(d.title)}</strong></div><p>${esc(d.summary)}</p>${arrow}</a>`
  return `${crumb([['#', 'Modules'], [null, 'Docs']])}<h1 class="page-title">Docs</h1><p class="lead">How the modules are designed, built and released.</p>
  <div class="list"><h2>Guides</h2>${SITE.docs.filter(d => !d.crosswalk).map(item).join('')}</div>
  <div class="list"><h2>Crosswalks with the library</h2>${SITE.docs.filter(d => d.crosswalk).map(item).join('')}</div>`
}
function docPage(route) {
  const d = docByRoute[route]
  if (!d) return notFound('There is no doc at this address.')
  return `${crumb([['#', 'Modules'], ['#docs', 'Docs'], [null, d.title]])}<h1 class="page-title">${esc(d.title)}</h1><article class="prose doc">${d.html}</article>`
}

const notFound = why => `${crumb([['#', 'Modules'], [null, 'Not found']])}<h1 class="page-title">Page not found</h1><p class="lead">${esc(why)}</p><p><a class="button" href="#">Back to the modules</a></p>`

// ---------- Details panel ----------
// Module and table pages have a Details panel on the right, as in the library site. Until an item is
// selected it says how to use the page (the module Overview starts on the module's downloads instead).
// Selecting a link to a table, a column, a choice or a module previews that item there, with a link to
// its own page. Links inside the preview open in the panel too, and Back returns to the one before.
// On a wide screen the panel can shrink to a strip at the right edge, and the choice holds from page to
// page. On a narrower screen it floats over the page while it shows an item.

const withDetails = html => `<div class="withDetails"><div class="pageMain">${html}</div><aside id="inspector" aria-label="Details" tabindex="-1"></aside></div>`
const TAB_HELP = {
  tables: 'Select a table to preview its columns and relationships here. The preview links to the table\'s own page.',
  choices: 'Select a column under Used by to preview it here.',
  app: 'Select a table to preview it here. The preview links to the table\'s own page.',
  changes: 'Select a link to a table or a choice to preview it here.',
  '': 'Select a table or a link to another module to preview it here.',
}

// What a link points to, when it's something the panel can preview.
function targetOf(href) {
  if (!href?.startsWith('#')) return null
  const [path, anchor] = decodeURIComponent(href.slice(1)).split(':')
  const parts = path.split('/')
  const m = byKey[parts[0]]
  if (!m) return null
  if (parts.length === 1 && !anchor) return { kind: 'module', m }
  if (parts[1] === 'tables' && parts[2] && parts.length === 3) {
    if (!anchor) return { kind: 'table', m, table: parts[2] }
    if (anchor.startsWith('col-')) return { kind: 'column', m, table: parts[2], column: anchor.slice(4) }
  }
  if (parts[1] === 'choices' && anchor && parts.length === 2) return { kind: 'choice', m, name: anchor }
  return null
}

const inspectLink = (href, title, note = '') => `<a href="${href}">${esc(title)}${note ? `<small>${esc(note)}</small>` : ''}</a>`
const inspectPlain = (title, note = '') => `<span class="inspectPlain">${esc(title)}${note ? `<small>${esc(note)}</small>` : ''}</span>`
const inspectList = (title, items) => items.length ? `<h3>${title} <span class="count">${items.length}</span></h3><div class="inspectList">${items.join('')}</div>` : ''
const description = text => `<p class="inspectDesc">${text ? esc(text) : '<span class="none">No description yet.</span>'}</p>`

// Each preview: { kind, title, body, full } where full is the address of the item's own page.
function previewOf(target, d) {
  const { m } = target
  if (target.kind === 'module') {
    const c = m.counts, latest = m.releases[0]
    return {
      kind: kicker(m), title: m.title, full: `#${m.key}`,
      body: `<p class="inspectDesc">${esc(m.summary)}</p><dl class="inspectFacts"><div><dt>Tables</dt><dd>${c.tables}</dd></div><div><dt>Choices</dt><dd>${c.choices}</dd></div><div><dt>Release</dt><dd>${latest ? esc(latest.version) : 'Not yet'}</dd></div></dl>
      ${inspectList('Install first', m.requires.map(r => r.module ? inspectLink(`#${r.module}`, r.title, `${r.version} or later`) : inspectPlain(r.title, `${r.version} or later`)))}`
    }
  }
  if (target.kind === 'table' || target.kind === 'column') {
    const t = d.byTable[target.table]
    if (!t) return null
    const lookups = d.lookups[t.logical] || {}
    if (target.kind === 'column') {
      const c = t.columns.find(x => x.logical === target.column)
      if (!c) return null
      const rel = lookups[c.logical]
      let type = esc(c.type)
      if (rel) type += ` to ${rel.toRef.module ? `<a href="${tableHref(rel.toRef.module, rel.to)}">${esc(rel.toRef.title)}</a>` : esc(rel.toRef.title)}`
      if (c.choiceTitle) type += `: ${c.choiceModule ? `<a href="#${c.choiceModule}/choices:${esc(c.choice)}">${esc(c.choiceTitle)}</a>` : esc(c.choiceTitle)}`
      const sections = t.forms.flatMap(f => f.tabs.flatMap(tab => tab.sections.filter(s => s.fields.some(x => x.logical === c.logical)).map(s => s.title)))
      const views = t.views.filter(v => v.columns.includes(c.title)).map(v => v.title)
      return {
        kind: `Column · ${t.title}`, title: c.title, full: `${tableHref(m.key, t.logical)}:col-${c.logical}`,
        body: `<p><code>${esc(c.logical)}</code></p>${description(c.description)}
        <dl class="inspectFacts"><div><dt>Type</dt><dd>${type}</dd></div>${c.required ? `<div><dt>Required</dt><dd>${esc(c.required)}</dd></div>` : ''}${c.maxLength && c.type !== 'Multiple lines of text' ? `<div><dt>Length</dt><dd>Up to ${c.maxLength.toLocaleString()} characters</dd></div>` : ''}</dl>
        ${c.options ? `<h3>Values <span class="count">${c.options.length}</span></h3><ul class="inspectValues">${c.options.map(o => `<li>${esc(o.label)}</li>`).join('')}</ul>` : ''}
        ${sections.length ? `<h3>On the form</h3><p>${sections.map(esc).join(', ')}</p>` : '<h3>On the form</h3><p class="none">Not on the main form.</p>'}
        ${views.length ? `<h3>In views</h3><p>${views.map(esc).join(', ')}</p>` : ''}
        <p class="inspectUp"><a href="${tableHref(m.key, t.logical)}">${icon(t.icon, 16)} ${esc(t.title)}</a></p>`
      }
    }
    const parents = [...new Map(Object.values(lookups).map(r => [r.to, r])).values()]
    const children = [...new Map((d.children[t.logical] || []).filter(r => r.from !== t.logical).map(r => [r.from, r])).values()]
    const ref = (logical, r) => r.module ? inspectLink(tableHref(r.module, logical), r.title, r.module !== m.key ? byKey[r.module].title : '') : inspectPlain(r.title, 'Standard table')
    return {
      kind: `Table · ${m.title}`, title: t.title, icon: t.icon, full: tableHref(m.key, t.logical),
      body: `${description(t.description)}<dl class="inspectFacts"><div><dt>Schema name</dt><dd><code>${esc(t.schema)}</code></dd></div>${d.groupOf[t.logical] ? `<div><dt>In the app</dt><dd>${esc(d.groupOf[t.logical])}</dd></div>` : ''}</dl>
      ${inspectList('Looks up', parents.map(r => ref(r.to, r.toRef)))}
      ${inspectList('Looked up by', children.map(r => ref(r.from, r.fromRef)))}
      ${inspectList('Columns', t.columns.map(c => inspectLink(`${tableHref(m.key, t.logical)}:col-${c.logical}`, c.title, c.type)))}`
    }
  }
  if (target.kind === 'choice') {
    const c = d.choices.find(x => x.name === target.name)
    if (!c) return null
    const use = d.choiceUse[c.name] || []
    return {
      kind: `Choice · ${m.title}`, title: c.title, full: `#${m.key}/choices:${c.name}`,
      body: `<p><code>${esc(c.name)}</code></p>${c.description ? `<p class="inspectDesc">${esc(c.description)}</p>` : ''}
      <h3>Values <span class="count">${c.options.length}</span></h3><table class="opts-table"><tbody>${c.options.map(o => `<tr><td>${esc(o.label)}</td><td><code>${o.value}</code></td></tr>`).join('')}</tbody></table>
      ${inspectList(`Used in ${esc(m.title)}`, use.map(([t, x]) => inspectLink(`${tableHref(m.key, t.logical)}:col-${x.logical}`, x.title, t.title)))}
      ${use.length ? '' : `<p class="small">No column in ${esc(m.title)} uses it. Other modules may.</p>`}`
    }
  }
  return null
}

function createInspector() {
  let panel = null, ctx = null, source = null, stack = []
  const root = document.documentElement
  const panelIcon = '<svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="1.5" y="3" width="17" height="14" rx="2"/><path d="M12 3v14"/></svg>'
  const hideIcon = '<svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M6 5l5 5-5 5M11 5l5 5-5 5"/></svg>'
  const titleBar = active => `<button type="button" class="inspectExpand" data-expand aria-label="Show details" title="Show details">${panelIcon}<span>Details</span></button>
    <div class="inspectBar">${stack.length > 1 ? '<button type="button" data-back>← Back</button>' : `${panelIcon}<span>Details</span>`}<span class="barSpace"></span><button type="button" data-collapse aria-label="Hide details" title="Hide details">${hideIcon}</button>${active ? '<button type="button" data-close aria-label="Close details" title="Close (Esc)">×</button>' : ''}</div>`
  try { if (localStorage.getItem('afd-details-collapsed')) root.classList.add('detailsCollapsed') } catch {}

  const wide = () => panel && getComputedStyle(panel).position === 'sticky'
  function size() {
    if (!panel?.isConnected || !wide()) return
    const top = Math.max(14, panel.getBoundingClientRect().top)
    panel.style.setProperty('--available', `${Math.max(260, innerHeight - top - 14)}px`)
  }
  function collapse(on, focus = true) {
    root.classList.toggle('detailsCollapsed', on)
    try { localStorage.setItem('afd-details-collapsed', on ? '1' : '') } catch {}
    size()
    if (focus) panel?.querySelector(on ? '[data-expand]' : '[data-collapse]')?.focus({ preventScroll: true })
  }
  function mark(el, on) { el?.classList.toggle('inspected', on) }
  function home() {
    const m = ctx.m
    if (ctx.home === 'about') return `<p class="kicker">${esc(kicker(m))}</p><h2>About ${esc(m.title)}</h2><div class="inspectAbout">${moduleAbout(m)}</div>`
    return `<h2>Using this page</h2><p>${esc(ctx.help)}</p>`
  }
  function close(restore = true) {
    mark(source, false)
    const origin = source
    source = null; stack = []
    if (!panel?.isConnected) return
    panel.classList.remove('reading')
    panel.innerHTML = `${titleBar(false)}<div class="inspectBody">${home()}</div>`
    size()
    if (restore && origin?.isConnected) origin.focus({ preventScroll: true })
  }
  function mount(context) {
    mark(source, false)
    source = null; stack = []
    ctx = context
    panel = context ? $('inspector') : null
    if (panel) close(false)
  }
  function render(back = false) {
    const top = stack.at(-1)
    panel.classList.add('reading')
    const p = top.preview
    const body = p
      ? `<p class="kicker">${esc(p.kind)}</p><h2 tabindex="-1">${p.icon ? `<span class="inspectIcon">${icon(p.icon, 22)}</span>` : ''}${esc(p.title)}</h2>${p.body}`
      : top.error ? `<h2 tabindex="-1">Not found</h2><p>${esc(top.error)}</p>` : '<p class="loading">Loading…</p>'
    panel.innerHTML = `${titleBar(true)}<div class="inspectBody">${body}</div>${p ? `<div class="inspectFoot"><small>${esc(top.target.m.title)}</small><a data-full href="${esc(p.full)}">Open full page →</a></div>` : ''}`
    size()
    const scroller = panel.querySelector('.inspectBody')
    scroller.scrollTop = top.offset || 0
    const focus = back && top.previous != null ? scroller.querySelectorAll('a')[top.previous] : scroller.querySelector('h2')
    focus?.focus({ preventScroll: true })
  }
  function open(el, href) {
    const target = targetOf(href)
    if (!panel || !target) return false
    if (stack.length && panel.contains(el)) {
      const scroller = panel.querySelector('.inspectBody')
      stack.at(-1).offset = scroller.scrollTop
      stack.at(-1).previous = [...scroller.querySelectorAll('a')].indexOf(el)
    } else {
      mark(source, false)
      stack = []
      source = panel.contains(el) ? null : el
      mark(source, true)
    }
    const entry = { target, preview: null }
    stack.push(entry)
    if (root.classList.contains('detailsCollapsed')) collapse(false, false)
    const show = d => {
      entry.preview = previewOf(target, d)
      if (!entry.preview) entry.error = 'This item isn\'t in the module.'
      if (stack.at(-1) === entry) render()
    }
    if (target.kind === 'module') show(null)
    else if (loaded[target.m.key]) show(loaded[target.m.key])
    else { render(); load(target.m.key).then(show, e => { entry.error = e.message; if (stack.at(-1) === entry) render() }) }
    return true
  }

  document.addEventListener('click', e => {
    if (!panel?.isConnected || e.defaultPrevented || e.button !== 0 || e.ctrlKey || e.metaKey || e.altKey || e.shiftKey) return
    const el = e.target.closest('a,button')
    if (!el) {
      if (stack.length && !wide() && !panel.contains(e.target)) close(false)
      return
    }
    if (el.hasAttribute('data-back')) { stack.pop(); render(true); return }
    if (el.hasAttribute('data-close')) { close(); return }
    if (el.hasAttribute('data-collapse')) { collapse(true); return }
    if (el.hasAttribute('data-expand')) { collapse(false); return }
    const href = el.getAttribute('href')
    if (el.hasAttribute('data-full')) {
      // The item's page may be this page, scrolled to the item: close the preview and scroll there.
      if (href === location.hash) { e.preventDefault(); close(false); route() }
      return
    }
    if (href?.startsWith('#') && !el.closest('.crumb,.tabs,#rail') && open(el, href)) { e.preventDefault(); return }
    if (stack.length && !wide() && !panel.contains(el)) close(false)
  })
  document.addEventListener('keydown', e => {
    if (!e.defaultPrevented && e.key === 'Escape' && stack.length) { e.preventDefault(); close() }
  })
  addEventListener('scroll', size, { passive: true })
  addEventListener('resize', size)
  return { mount, open, close }
}
const inspector = createInspector()

// ---------- Rail ----------
// The list of modules and docs on the left of module, table and docs pages, as in the library site.
// The current module is marked. The rail stays mounted from page to page, so it keeps its
// scroll position; on a narrow screen it folds into a Browse button.

const railIcon = '<svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M3 5h14M3 10h14M3 15h14"/></svg>'
function railGroups() {
  const groups = [['Core and shared features', SITE.modules.filter(m => m.area === 'core' || m.area === 'features')]]
  for (const area of AREA_ORDER.slice(2)) {
    const list = SITE.modules.filter(m => m.area === area)
    if (list.length) groups.push([list[0].areaTitle, list])
  }
  return groups.filter(([, list]) => list.length)
}
function showRail(current) {
  const rail = $('rail')
  if (!current) { rail.hidden = true; return }
  const { module, doc } = current
  const here = (cond) => cond ? ' aria-current="page"' : ''
  const moduleLink = m => `<li class="area-${esc(m.area)}"><a class="railModule" href="#${m.key}"${here(m.key === module)}>${icon(m.icon, 18)}<span>${esc(m.title)}</span></a></li>`
  const scroll = [rail.scrollTop, rail.querySelector('.railList')?.scrollTop || 0]
  const wasOpen = rail.classList.contains('open')
  rail.innerHTML = `<button type="button" class="railToggle" aria-expanded="${wasOpen}" aria-controls="railList">${railIcon}<span>${module ? esc(byKey[module].title) : 'Docs'}</span><small>Browse modules and docs</small></button>
  <div class="railList" id="railList">${railGroups().map(([title, list]) => `<p class="kicker">${esc(title)}</p><ul>${list.map(moduleLink).join('')}</ul>`).join('')}
  <p class="kicker">Docs</p><ul>${SITE.docs.map(d => `<li><a class="railDoc" href="#${esc(d.route)}"${here(d.route === doc)}>${esc(d.title)}</a></li>`).join('')}</ul></div>`
  rail.hidden = false
  rail.scrollTop = scroll[0]
  rail.querySelector('.railList').scrollTop = scroll[1]
  rail.querySelector('.railToggle').addEventListener('click', e => {
    const open = rail.classList.toggle('open')
    e.currentTarget.setAttribute('aria-expanded', String(open))
  })
}
// Following a link in the folded rail closes it.
$('rail').addEventListener('click', e => { if (e.target.closest('a')) { $('rail').classList.remove('open'); $('rail').querySelector('.railToggle')?.setAttribute('aria-expanded', 'false') } })

// ---------- Router ----------

let lastPath = null
async function route() {
  const raw = decodeURIComponent(location.hash.replace(/^#/, ''))
  const [path, anchor] = raw.split(':')
  const parts = path.split('/').filter(Boolean)
  const view = $('view')
  $('navModules').classList.toggle('active', parts[0] !== 'docs')
  $('navDocs').classList.toggle('active', parts[0] === 'docs')
  const homeLike = !parts.length || parts[0] === 'search'
  if (path !== lastPath && !(homeLike && $('catalog'))) { $('hero').innerHTML = ''; $('bands').innerHTML = '' }
  let title = 'Apps for Dataverse'
  if (!parts.length || parts[0] === 'search') showRail(null)
  else if (parts[0] === 'docs') showRail({ doc: parts.join('/') })
  else if (byKey[parts[0]]) showRail({ module: parts[0] })
  else showRail({})
  if (!parts.length) {
    inspector.mount(null)
    if (path !== lastPath || !$('catalog')) home()
  } else if (parts[0] === 'search') {
    const query = parts.slice(1).join('/')
    if (!$('catalog')) home()
    if ($('query').value !== query) $('query').value = query
    showResults(query)
    title = `Search: ${query} · ${title}`
  } else if (parts[0] === 'docs') {
    inspector.mount(null)
    view.innerHTML = parts.length === 1 ? docsIndex() : docPage(parts.join('/'))
    title = `${parts.length === 1 ? 'Docs' : docByRoute[parts.join('/')]?.title || 'Not found'} · ${title}`
  } else if (byKey[parts[0]]) {
    const m = byKey[parts[0]], tab = parts[1] || ''
    if (path !== lastPath) view.innerHTML = `${moduleHeader(m, tab)}<p class="loading">Loading ${esc(m.title)}…</p>`
    let d
    try { d = await load(m.key) } catch (e) { view.innerHTML = notFound(e.message); return }
    if (decodeURIComponent(location.hash.replace(/^#/, '')).split(':')[0] !== path) return // the reader moved on
    if (tab === 'tables' && parts[2]) {
      const t = d.byTable[parts[2]]
      view.innerHTML = t ? withDetails(tablePage(m, d, parts[2])) : notFound(`The ${m.title} module has no table named ${parts[2]}.`)
      if (t) inspector.mount({ m, help: `Select a column, a related table or a choice to preview it here. The preview links to its own page.` })
      title = `${t?.title || 'Not found'} · ${m.title}`
    } else {
      const body = { '': overview, tables: dataModel, choices: choicesPage, app: appPage, changes: changesPage }[tab]
      view.innerHTML = body ? withDetails(`${moduleHeader(m, tab)}<div class="tab-body">${body(m, d)}</div>`) : notFound(`The ${m.title} module has no page called ${tab}.`)
      if (body) inspector.mount({ m, home: tab === '' ? 'about' : null, help: TAB_HELP[tab] })
      if (tab === 'tables') { erdSelected = null; wireDataModel(m, d) }
      title = `${m.title}${tab ? ' · ' + MODULE_TABS.find(([k]) => k === tab)?.[1] : ''} · ${title}`
    }
  } else {
    view.innerHTML = notFound(`There is no module called ${parts[0]}.`)
  }
  document.title = title
  const target = anchor && document.getElementById(anchor)
  if (target) {
    for (let p = target.parentElement; p; p = p.parentElement) if (p.tagName === 'DETAILS') p.open = true
    target.scrollIntoView({ block: 'start' })
    target.classList.remove('flash'); void target.offsetWidth; target.classList.add('flash')
  } else if (path !== lastPath) {
    window.scrollTo(0, 0)
    if (lastPath !== null) view.focus({ preventScroll: true })
  }
  lastPath = path
}

// ---------- Theme ----------

$('themeToggle').addEventListener('click', () => {
  const root = document.documentElement
  const dark = root.dataset.theme ? root.dataset.theme === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches
  root.dataset.theme = dark ? 'light' : 'dark'
  try { localStorage.setItem('afd-theme', root.dataset.theme) } catch {}
})

$('built').textContent = `Built from the solution source on ${formatDate(SITE.built)}.`
addEventListener('hashchange', route)
route()
