/* מאגר השאלות — online viewer for the question bank (no dependencies).
   Reads data/index.json (folder tree) and the bank's own Anki import files in bank/, exactly as the
   add-on ships them (tools/banktxt.py is the Python twin of parseBank). */
(() => {
  "use strict";

  const BANK = "bank/";
  const $ = (s, el = document) => el.querySelector(s);
  const app = $("#app"), view = $("#view"), treeEl = $("#tree"), outlineEl = $("#outline");
  const statusEl = $("#status"), tabEl = $("#tab");

  let INDEX = null;           // { notes, questions, tree }
  let FILES = [];             // flat list for search: { path, name, trail, c, norm }
  let current = null;         // { path, note }
  let studyMode = true;       // answers folded

  // ------------------------------------------------------------------ utilities
  const store = {
    get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } },
    set(k, v) { try { localStorage.setItem(k, v); } catch (e) { /* storage unavailable */ } },
  };
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  // strip niqqud, cantillation and quote marks so "ברכות" matches "בְּרָכוֹת" and ש"ס matches שס
  const norm = (s) => String(s).normalize("NFC").replace(/[\u0591-\u05C7]/g, "").replace(/["'׳״_%]/g, "").replace(/\s+/g, " ").trim().toLowerCase();
  const svg = {
    chev: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="m9 6 6 6-6 6"/></svg>',
    folder: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/></svg>',
    file: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/></svg>',
    q: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M9.5 9a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6V14"/><path d="M12 17h.01"/></svg>',
    ok: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/></svg>',
    info: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/></svg>',
    quote: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 6h16M4 12h10M4 18h7"/></svg>',
    tag: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="7.5" r="1.2"/></svg>',
    list: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01"/></svg>',
  };

  // ------------------------------------------------------------------ HTML sanitizer
  // Notes come from the repository; contributions could carry markup, so only a safe subset renders.
  const ALLOWED = new Set(["B", "STRONG", "I", "EM", "U", "S", "STRIKE", "SUB", "SUP", "BR", "HR", "DIV", "SPAN", "P", "FONT",
    "UL", "OL", "LI", "TABLE", "THEAD", "TBODY", "TR", "TD", "TH", "IMG", "A", "BLOCKQUOTE", "SMALL", "BIG", "CENTER", "H1", "H2", "H3", "H4", "MARK", "RUBY", "RT"]);
  const DROP = new Set(["SCRIPT", "STYLE", "IFRAME", "OBJECT", "EMBED", "LINK", "META", "BASE", "FORM", "INPUT", "BUTTON", "TEXTAREA", "SELECT", "SVG", "MATH", "TEMPLATE", "AUDIO", "VIDEO"]);
  function sanitize(html) {
    const doc = new DOMParser().parseFromString(`<body>${html}</body>`, "text/html");
    const walk = (node) => {
      for (const el of Array.from(node.children)) {
        if (DROP.has(el.tagName)) { el.remove(); continue; }
        if (!ALLOWED.has(el.tagName)) { walk(el); el.replaceWith(...el.childNodes); continue; }
        for (const a of Array.from(el.attributes)) {
          const n = a.name.toLowerCase(), v = a.value.trim().toLowerCase();
          const okAttr = ["style", "color", "size", "face", "dir", "align", "colspan", "rowspan", "src", "href", "alt", "title", "width", "height"].includes(n);
          if (!okAttr || /^(javascript|vbscript|data:text)/.test(v) || (n === "style" && /url\(|expression/.test(v))) el.removeAttribute(a.name);
        }
        if (el.tagName === "IMG") {
          const src = el.getAttribute("src") || "";
          if (src && !/^(https?:|data:image\/)/i.test(src)) el.setAttribute("src", BANK + "media/" + encodeURIComponent(src.split("/").pop()));
          el.setAttribute("loading", "lazy");
        }
        if (el.tagName === "A") { el.setAttribute("target", "_blank"); el.setAttribute("rel", "noopener noreferrer"); }
        walk(el);
      }
    };
    walk(doc.body);
    return doc.body.innerHTML;
  }

  // cloze {{c1::text}} / {{c1::text::hint}} -> hidden spans, revealed per question
  function renderCloze(html) {
    return html.replace(/\{\{c(\d+)::([\s\S]*?)(?:::([\s\S]*?))?\}\}/g, (_, n, text, hint) =>
      `<span class="cloze" data-c="${n}"><span class="cloze-hint">[${hint ? esc(hint) : "…"}]</span><span class="cloze-text">${text}</span></span>`);
  }
  const plain = (html) => { const d = document.createElement("div"); d.innerHTML = sanitize(html.replace(/\{\{c\d+::([\s\S]*?)(?:::[\s\S]*?)?\}\}/g, "$1")); return d.textContent.replace(/\s+/g, " ").trim(); };

  // ------------------------------------------------------------------ bank file parser (twin of tools/banktxt.py)
  function rolesFor(nt) {
    if (nt.startsWith("08 השלם את החסר")) return { 1: "cloze", 2: "extra", 3: "source" };
    if (nt === "Anki-Daf-cloze") return { 1: "cloze", 2: "source" };
    return { 1: "question", 2: "answer", 3: "source" };
  }
  function tagsIndex(headers) {
    for (const h of headers) { const m = /^#tags column:(\d+)/.exec(h.trim()); if (m) return +m[1]; }
    return null;
  }
  // tab-separated rows with the quoting rules of Python's csv module (quotes open only at a field start, "" inside)
  function parseRows(text) {
    const rows = [];
    let row = [], f = "", i = 0, quoted = false, fresh = true, any = false;   // fresh: at a field start
    const n = text.length;
    while (i < n) {
      const c = text[i];
      if (quoted) {
        if (c === '"') { if (text[i + 1] === '"') { f += '"'; i += 2; continue; } quoted = false; i++; continue; }
        f += c; i++; continue;
      }
      if (c === '"' && fresh) { quoted = true; fresh = false; any = true; i++; continue; }
      if (c === "\t") { row.push(f); f = ""; fresh = true; any = true; i++; continue; }
      if (c === "\r" || c === "\n") {
        if (any) { row.push(f); rows.push(row); }
        row = []; f = ""; fresh = true; any = false;
        i += c === "\r" && text[i + 1] === "\n" ? 2 : 1; continue;
      }
      f += c; fresh = false; any = true; i++;
    }
    if (any) { row.push(f); rows.push(row); }
    return rows;
  }
  function parseBank(text, path) {
    if (text.charCodeAt(0) === 0xfeff) text = text.slice(1);
    const headers = [];
    let pos = 0;
    while (text.startsWith("#", pos)) {
      let e = text.indexOf("\n", pos); e = e < 0 ? text.length : e + 1;
      headers.push(text.slice(pos, e).replace(/[\r\n]+$/, "")); pos = e;
    }
    const tix = tagsIndex(headers);
    const questions = parseRows(text.slice(pos)).map((r, qi) => {
      const roles = rolesFor(r[0] || ""), q = { nt: r[0] || "", id: "q" + (qi + 1), tags: tix !== null && tix < r.length ? r[tix] : "" };
      for (const [i, role] of Object.entries(roles)) q[role === "cloze" || role === "question" ? "main" : role] = r[+i] || "";
      q.cloze = Object.values(roles).includes("cloze");
      return q;
    });
    const name = path.split("/").pop();
    return { title: (FILES.find((f) => f.path === path) || {}).name || name.replace(/\.txt$/, ""), source: path, file: name, questions };
  }
  const bankUrl = (path) => BANK + path.split("/").map(encodeURIComponent).join("/");

  // ------------------------------------------------------------------ tree
  function flatten(nodes, trail) {
    for (const n of nodes) {
      if (n.k) flatten(n.k, trail.concat(n.n));
      else FILES.push({ path: n.p, name: n.n, trail: trail.join(" › "), c: n.c, norm: norm(trail.concat(n.n).join(" ")) });
    }
  }
  function nodeEl(n, depth) {
    const li = document.createElement("li");
    li.setAttribute("role", "treeitem");
    const row = document.createElement("div");
    row.className = "node " + (n.k ? "dir" : "file");
    row.innerHTML = n.k
      ? `<span class="chev">${svg.chev}</span><span class="name">${esc(n.n)}</span><span class="count">${n.c.toLocaleString("he-IL")}</span>`
      : `<span class="chev"></span><span class="name">${esc(n.n)}</span><span class="count">${n.c}</span>`;
    li.appendChild(row);
    if (n.k) {
      li.classList.add("collapsed");
      row.addEventListener("click", () => toggleDir(li, n, depth));
      li._node = n;
    } else {
      row.dataset.path = n.p;
      row.addEventListener("click", () => go("#/" + encodeURI(n.p)));
    }
    return li;
  }
  function toggleDir(li, n, depth, forceOpen) {
    const open = forceOpen ?? li.classList.contains("collapsed");
    if (open && !li._built) {
      const ul = document.createElement("ul");
      ul.className = "tree"; ul.setAttribute("role", "group");
      for (const k of n.k) ul.appendChild(nodeEl(k, depth + 1));
      li.appendChild(ul); li._built = true;
    }
    li.classList.toggle("collapsed", !open);
    li.firstChild.classList.toggle("open", open);
  }
  function renderTree() {
    treeEl.innerHTML = "";
    for (const n of INDEX.tree) treeEl.appendChild(nodeEl(n, 0));
  }
  function revealInTree(path) {
    const parts = path.split("/");
    let ul = treeEl;
    let nodes = INDEX.tree;
    for (let i = 0; i < parts.length - 1; i++) {
      const lis = Array.from(ul.children);
      const idx = nodes.findIndex((n) => n.k && dirContains(n, parts.slice(0, i + 1)));
      if (idx < 0) return;
      toggleDir(lis[idx], nodes[idx], i, true);
      ul = lis[idx].querySelector(":scope > ul");
      nodes = nodes[idx].k;
    }
    treeEl.querySelectorAll(".node.active").forEach((e) => e.classList.remove("active"));
    const el = treeEl.querySelector(`.node[data-path="${CSS.escape(path)}"]`);
    if (el) { el.classList.add("active"); el.scrollIntoView({ block: "nearest" }); }
  }
  function dirContains(n, prefixParts) {
    // a directory node "contains" a path prefix if any file below it starts with that prefix
    const prefix = prefixParts.join("/") + "/";
    const first = (node) => (node.p ? node.p : node.k && node.k.length ? first(node.k[0]) : "");
    return first(n).startsWith(prefix);
  }

  // sidebar filter: flat result list instead of the tree
  $("#filter").addEventListener("input", (e) => {
    const q = norm(e.target.value);
    if (!q) { renderTree(); if (current) revealInTree(current.path); return; }
    const words = q.split(" ");
    const hits = FILES.filter((f) => words.every((w) => f.norm.includes(w))).slice(0, 300);
    treeEl.innerHTML = hits.length ? "" : `<li class="node">אין תוצאות</li>`;
    for (const f of hits) {
      const li = document.createElement("li");
      li.innerHTML = `<div class="node file" data-path="${esc(f.path)}"><span class="name" title="${esc(f.trail)}">${esc(f.name)}</span><span class="count">${f.c}</span></div>`;
      li.firstChild.addEventListener("click", () => go("#/" + encodeURI(f.path)));
      treeEl.appendChild(li);
    }
  });
  $("#btn-collapse").addEventListener("click", () => { $("#filter").value = ""; renderTree(); });

  // ------------------------------------------------------------------ views
  function setStatus(parts) { statusEl.innerHTML = parts.map((p) => `<span>${p}</span>`).join(""); }

  function home() {
    current = null;
    tabEl.textContent = "דף הבית";
    $("#view-actions").hidden = true;
    outlineEl.innerHTML = "";
    document.title = "מאגר השאלות";
    const cards = INDEX.tree.map((n, i) => `<button class="card" data-i="${i}"><div class="t">${esc(n.n)}</div><div class="s">${n.c.toLocaleString("he-IL")} שאלות</div></button>`).join("");
    view.innerHTML = `<div class="home">
      <h1>מאגר השאלות</h1>
      <p>${INDEX.questions.toLocaleString("he-IL")} שאלות חזרה ב-${INDEX.notes.toLocaleString("he-IL")} דפים: ש"ס, משנה, שולחן ערוך, משנה ברורה ועוד.
      בחרו נושא מהסייר או חפשו דף (<kbd>Ctrl</kbd>+<kbd>K</kbd>). התשובות מוסתרות כברירת מחדל, כדי לחזור לפני שמציצים.</p>
      <div class="cards">${cards}</div>
      <p class="notice">המאגר מיועד לחזרה לאחר שהנושא נלמד היטב. השאלות לא עברו הגהה ואין לסמוך עליהן למעשה.
      כל דף אפשר להוריד כקובץ לייבוא באנקי (כפתור ההורדה בראש הדף).</p></div>`;
    view.querySelectorAll(".card").forEach((b) => b.addEventListener("click", () => folder(INDEX.tree[+b.dataset.i], [INDEX.tree[+b.dataset.i].n])));
    setStatus([`${INDEX.notes.toLocaleString("he-IL")} דפים`, `${INDEX.questions.toLocaleString("he-IL")} שאלות`]);
  }

  function folder(n, trail) {
    current = null;
    tabEl.textContent = n.n;
    $("#view-actions").hidden = true;
    outlineEl.innerHTML = "";
    view.innerHTML = `<div class="crumbs">${trail.map(esc).join(" › ")}</div><div class="doc"><h1>${esc(n.n)}</h1><ul class="folder-list"></ul></div>`;
    const ul = $(".folder-list", view);
    for (const k of n.k) {
      const li = document.createElement("li");
      li.innerHTML = `<button>${k.k ? svg.folder : svg.file}<span>${esc(k.n)}</span><span class="count">${k.c.toLocaleString("he-IL")} שאלות</span></button>`;
      li.firstChild.addEventListener("click", () => (k.k ? folder(k, trail.concat(k.n)) : go("#/" + encodeURI(k.p))));
      ul.appendChild(li);
    }
    setStatus([`${n.k.length} פריטים`, `${n.c.toLocaleString("he-IL")} שאלות`]);
    view.scrollTop = 0;
  }

  function callout(type, title, icon, body, foldable, folded, extraTitle = "") {
    return `<div class="callout ${type}${foldable ? " foldable" : ""}${folded ? " folded" : ""}">
      <div class="callout-title">${foldable ? `<span class="fold">${svg.chev}</span>` : ""}${icon}<span>${title}</span>${extraTitle}</div>
      <div class="callout-content">${body}</div></div>`;
  }

  async function openNote(path) {
    const trailNames = (FILES.find((f) => f.path === path) || {}).trail || "";
    view.innerHTML = `<div class="doc"><p style="color:var(--text-faint)">טוען…</p></div>`;
    let raw;
    try {
      const r = await fetch(bankUrl(path));
      if (!r.ok) throw new Error(r.status);
      raw = await r.text();
    } catch (e) {
      view.innerHTML = `<div class="doc"><h1>הדף לא נמצא</h1><p>${esc(path)}</p></div>`;
      return;
    }
    const note = parseBank(raw, path);
    current = { path, note };
    document.title = `${note.title} · מאגר השאלות`;
    tabEl.textContent = note.title;
    $("#view-actions").hidden = false;

    const tags = new Set();
    note.questions.forEach((q) => (q.tags || "").split(/\s+/).filter(Boolean).forEach((t) => tags.add(t)));
    const tagHtml = Array.from(tags).slice(0, 14).map((t) => `<span class="tag">#${esc(t)}</span>`).join("") + (tags.size > 14 ? ` <span class="tag">+${tags.size - 14}</span>` : "");
    const props = `<div class="props">
      <div class="prop"><span class="k">${svg.list}שאלות</span><span class="v">${note.questions.length}</span></div>
      <div class="prop"><span class="k">${svg.folder}מיקום</span><span class="v">${esc(trailNames)}</span></div>
      ${tags.size ? `<div class="prop"><span class="k">${svg.tag}תגיות</span><span class="v">${tagHtml}</span></div>` : ""}
    </div>`;

    const body = note.questions.map((q, i) => {
      let inner = q.cloze ? renderCloze(sanitize(q.main)) : sanitize(q.main);
      if (q.cloze) inner = `<div class="cloze-wrap">${inner}</div>`;
      if (q.answer) inner += callout("answer", "תשובה", svg.ok, sanitize(q.answer), true, studyMode);
      if (q.cloze) inner += callout("answer reveal", "הצג השלמה", svg.ok, "", true, studyMode);
      if (q.extra) inner += callout("info", "הרחבה", svg.info, sanitize(q.extra), true, studyMode);
      if (q.source) inner += callout("info source", "מקור", svg.quote, sanitize(q.source), false, false);
      return `<section id="${q.id}">` + callout("question", `שאלה ${i + 1}`, svg.q, inner, false, false) + `</section>`;
    }).join("");

    view.innerHTML = `<div class="crumbs">${esc(trailNames)}</div><article class="doc"><h1>${esc(note.title)}</h1>${props}${body}</article>`;
    // folding + cloze reveal
    view.querySelectorAll(".callout.foldable > .callout-title").forEach((t) => t.addEventListener("click", () => {
      const c = t.parentElement;
      c.classList.toggle("folded");
      if (c.classList.contains("reveal")) c.closest(".callout.question").classList.toggle("revealed", !c.classList.contains("folded"));
    }));
    view.querySelectorAll(".cloze").forEach((c) => c.addEventListener("click", () => c.classList.toggle("shown")));
    // outline
    outlineEl.innerHTML = "";
    note.questions.forEach((q, i) => {
      const b = document.createElement("button");
      b.className = "outline-item";
      b.innerHTML = `<span class="n">${i + 1}</span>${esc(plain(q.main).slice(0, 140))}`;
      b.addEventListener("click", () => document.getElementById(q.id).scrollIntoView({ behavior: "smooth", block: "start" }));
      outlineEl.appendChild(b);
    });
    setStatus([`${note.questions.length} שאלות`, studyMode ? "מצב חזרה: התשובות מוסתרות" : "התשובות גלויות", esc(note.source)]);
    view.scrollTop = 0;
    if (!$("#filter").value) revealInTree(path);
  }

  // ------------------------------------------------------------------ actions
  function setFoldAll(folded) {
    studyMode = folded;
    view.querySelectorAll(".callout.foldable").forEach((c) => c.classList.toggle("folded", folded));
    view.querySelectorAll(".callout.question").forEach((c) => c.classList.toggle("revealed", !folded));
    if (current) setStatus([`${current.note.questions.length} שאלות`, folded ? "מצב חזרה: התשובות מוסתרות" : "התשובות גלויות", esc(current.note.source)]);
  }
  $("#btn-expand").addEventListener("click", () => setFoldAll(false));
  $("#btn-fold").addEventListener("click", () => setFoldAll(true));
  $("#btn-anki").addEventListener("click", () => {
    if (!current) return;
    // the bank's own file, byte for byte, ready for File → Import in Anki
    const a = document.createElement("a");
    a.href = bankUrl(current.path);
    a.download = current.note.file;
    document.body.appendChild(a); a.click(); a.remove();
  });
  $("#btn-home").addEventListener("click", () => go("#/"));
  $("#btn-random").addEventListener("click", () => go("#/" + encodeURI(FILES[Math.floor(Math.random() * FILES.length)].path)));
  $("#btn-files").addEventListener("click", () => {
    if (!$("#search-pane").hidden) {          // coming from the search pane: just switch panes
      $("#search-pane").hidden = true; $("#files-pane").hidden = false;
      $("#btn-fulltext").classList.remove("active"); $("#btn-files").classList.add("active");
      app.classList.remove("no-sidebar");
      return;
    }
    if (matchMedia("(max-width: 900px)").matches) app.classList.toggle("mobile-sidebar");
    else app.classList.toggle("no-sidebar");
    $("#btn-files").classList.toggle("active");
  });
  // phone: a tap on the page closes the file drawer
  $(".main").addEventListener("click", () => app.classList.remove("mobile-sidebar"));
  $("#btn-outline").addEventListener("click", () => { app.classList.toggle("no-outline"); store.set("outline", app.classList.contains("no-outline") ? "0" : "1"); });
  if (store.get("outline") === "0") app.classList.add("no-outline");
  $("#btn-theme").addEventListener("click", () => {
    const t = document.documentElement.dataset.theme === "light" ? "dark" : "light";
    document.documentElement.dataset.theme = t;
    store.set("theme", t);
  });

  // ------------------------------------------------------------------ quick switcher (Ctrl+K / Ctrl+O)
  const sw = $("#switcher"), qIn = $("#q"), results = $("#results");
  let sel = 0, hits = [];
  function openSwitcher() { sw.hidden = false; qIn.value = ""; search(""); qIn.focus(); }
  function closeSwitcher() { sw.hidden = true; }
  function mark(text, words) {
    let h = esc(text);
    for (const w of words) if (w) h = h.replace(new RegExp(w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"), "g"), (m) => `<mark>${m}</mark>`);
    return h;
  }
  function search(q) {
    const words = norm(q).split(" ").filter(Boolean);
    hits = words.length ? FILES.filter((f) => words.every((w) => f.norm.includes(w))).slice(0, 60) : FILES.slice(0, 0);
    sel = 0;
    results.innerHTML = hits.length
      ? hits.map((f, i) => `<button class="result${i === 0 ? " sel" : ""}" role="option" data-i="${i}"><div>${mark(f.name, words)}</div><div class="p">${esc(f.trail)} · ${f.c} שאלות</div></button>`).join("")
      : `<div class="result" style="color:var(--text-faint)">${words.length ? "אין תוצאות" : "הקלידו שם דף, מסכת, סימן או נושא"}</div>`;
    results.querySelectorAll("button.result").forEach((b) => b.addEventListener("click", () => { closeSwitcher(); go("#/" + encodeURI(hits[+b.dataset.i].path)); }));
  }
  qIn.addEventListener("input", () => search(qIn.value));
  qIn.addEventListener("keydown", (e) => {
    const btns = results.querySelectorAll("button.result");
    if (e.key === "ArrowDown" || e.key === "ArrowUp") {
      e.preventDefault();
      if (!btns.length) return;
      btns[sel].classList.remove("sel");
      sel = (sel + (e.key === "ArrowDown" ? 1 : -1) + btns.length) % btns.length;
      btns[sel].classList.add("sel"); btns[sel].scrollIntoView({ block: "nearest" });
    } else if (e.key === "Enter" && hits[sel]) { closeSwitcher(); go("#/" + encodeURI(hits[sel].path)); }
  });
  sw.addEventListener("click", (e) => { if (e.target === sw) closeSwitcher(); });
  $("#btn-search").addEventListener("click", openSwitcher);
  document.addEventListener("keydown", (e) => {
    if ((e.ctrlKey || e.metaKey) && ["k", "o", "ל", "ם"].includes(e.key.toLowerCase())) { e.preventDefault(); openSwitcher(); }
    else if (e.key === "Escape" && !sw.hidden) closeSwitcher();
  });

  // ------------------------------------------------------------------ full-text search (index: tools/build_search.py)
  const FINALS = { "ך": "כ", "ם": "מ", "ן": "נ", "ף": "פ", "ץ": "צ" };
  const VARIANTS = { "כ": "כך", "מ": "מם", "נ": "נן", "פ": "פף", "צ": "צץ" };
  const ftNorm = (s) => s.toLowerCase().replace(/[\u0591-\u05C7"'׳״`]/g, "").replace(/[ךםןףץ]/g, (c) => FINALS[c]);
  const ftWords = (s) => ftNorm(s).match(/[\u05D0-\u05EAa-z0-9]+/g) || [];
  const shardName = (w) => Array.from(w.slice(0, 2)).map((c) => c.codePointAt(0).toString(16).padStart(4, "0")).join("");
  const shardCache = new Map();
  let fileStarts = null, COMMON = new Set(), lastTerms = [];

  function loadShard(name) {
    if (!shardCache.has(name)) {
      shardCache.set(name, fetch(`data/search/${name}.json`).then((r) => (r.ok ? r.json() : {})).catch(() => ({})));
    }
    return shardCache.get(name);
  }
  function decode(s) { let n = 0; return s.split(",").map((d) => (n += parseInt(d, 36))); }
  function intersect(a, b) {
    const out = []; let i = 0, j = 0;
    while (i < a.length && j < b.length) { if (a[i] === b[j]) { out.push(a[i]); i++; j++; } else if (a[i] < b[j]) i++; else j++; }
    return out;
  }
  // regex that finds a normalized term inside text that may carry niqqud, quote marks or final letters
  function termRegex(terms) {
    const parts = terms.map((t) => Array.from(t).map((c) => `[${(VARIANTS[c] || c).replace(/[\]\\^-]/g, "\\$&")}][\\u0591-\\u05C7"'׳״]*`).join(""));
    return new RegExp(parts.join("|"), "gi");
  }
  function locate(n) {           // global question number -> { file, qi }
    let lo = 0, hi = fileStarts.length - 1;
    while (lo < hi) { const mid = (lo + hi + 1) >> 1; if (fileStarts[mid] <= n) lo = mid; else hi = mid - 1; }
    return { file: FILES[lo], qi: n - fileStarts[lo] };
  }

  const ftIn = $("#ft-q"), ftRes = $("#ft-results"), ftStatus = $("#ft-status");
  let ftSeq = 0;
  async function fullText(query) {
    const seq = ++ftSeq;
    const all = Array.from(new Set(ftWords(query))).filter((w) => w.length >= 2);
    const skipped = all.filter((w) => COMMON.has(w));
    const terms = all.filter((w) => !COMMON.has(w));
    lastTerms = terms;
    ftRes.innerHTML = "";
    if (!terms.length) { ftStatus.textContent = skipped.length ? `"${skipped.join(" ")}" נפוצות מדי לחיפוש. הוסיפו מילה נוספת.` : ""; return; }
    ftStatus.textContent = "מחפש…";
    let hits = null;
    for (const w of terms) {
      const shard = await loadShard(shardName(w));
      let ids = [];
      for (const [k, v] of Object.entries(shard)) if (k.startsWith(w)) ids = ids.concat(decode(v));   // prefix match while typing
      ids.sort((a, b) => a - b);
      ids = ids.filter((x, i) => i === 0 || x !== ids[i - 1]);
      hits = hits === null ? ids : intersect(hits, ids);
      if (!hits.length) break;
    }
    if (seq !== ftSeq) return;
    const byFile = new Map();
    for (const n of hits) { const { file, qi } = locate(n); if (!byFile.has(file)) byFile.set(file, []); byFile.get(file).push(qi); }
    const files = Array.from(byFile.entries()).sort((a, b) => b[1].length - a[1].length);
    ftStatus.textContent = hits.length
      ? `${hits.length.toLocaleString("he-IL")} שאלות ב-${files.length.toLocaleString("he-IL")} דפים` + (skipped.length ? ` · דולגו מילים נפוצות: ${skipped.join(" ")}` : "")
      : "לא נמצאו שאלות";
    const re = termRegex(terms);
    files.slice(0, 40).forEach(([f, qis], rank) => {
      const box = document.createElement("div");
      box.className = "ft-file";
      box.innerHTML = `<button><span class="t">${esc(f.name)}</span><span class="p">${qis.length}</span></button><div class="hits"></div>`;
      box.firstChild.title = f.trail;
      box.firstChild.addEventListener("click", () => go("#/" + encodeURI(f.path)));
      ftRes.appendChild(box);
      if (rank < 12) snippets(f, qis, re, box.lastChild, seq);
    });
    if (files.length > 40) ftRes.insertAdjacentHTML("beforeend", `<div class="ft-more">ועוד ${files.length - 40} דפים. צמצמו את החיפוש עם מילה נוספת.</div>`);
  }
  async function snippets(f, qis, re, el, seq) {
    let note;
    try { note = parseBank(await (await fetch(bankUrl(f.path))).text(), f.path); } catch (e) { return; }
    if (seq !== ftSeq) return;
    for (const qi of qis.slice(0, 3)) {
      const q = note.questions[qi];
      if (!q) continue;
      const text = plain(q.main) + " · " + plain(q.answer || q.extra || "");
      re.lastIndex = 0;
      const m = re.exec(text);
      const at = m ? m.index : 0;
      const start = Math.max(0, at - 50);
      const snip = (start ? "…" : "") + text.slice(start, at + 110) + (text.length > at + 110 ? "…" : "");
      const b = document.createElement("button");
      b.className = "ft-hit";
      b.innerHTML = esc(snip).replace(termRegex(lastTerms), (x) => `<mark>${x}</mark>`);
      b.addEventListener("click", () => go("#/" + encodeURI(f.path) + "|" + q.id));
      el.appendChild(b);
    }
    if (qis.length > 3) el.insertAdjacentHTML("beforeend", `<div class="ft-more">ועוד ${qis.length - 3} שאלות בדף</div>`);
  }
  function highlightIn(root, terms) {
    if (!terms.length) return;
    const re = termRegex(terms);
    const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    const nodes = [];
    while (walker.nextNode()) nodes.push(walker.currentNode);
    for (const t of nodes) {
      re.lastIndex = 0;
      if (!re.test(t.data)) continue;
      const span = document.createElement("span");
      span.innerHTML = esc(t.data).replace(termRegex(terms), (x) => `<mark class="hl">${x}</mark>`);
      t.replaceWith(...span.childNodes);
    }
  }
  let ftTimer = null;
  ftIn.addEventListener("input", () => { clearTimeout(ftTimer); ftTimer = setTimeout(() => fullText(ftIn.value), 250); });
  function showSearchPane() {
    app.classList.remove("no-sidebar");
    if (matchMedia("(max-width: 900px)").matches) app.classList.add("mobile-sidebar");
    $("#search-pane").hidden = false; $("#files-pane").hidden = true;
    $("#btn-fulltext").classList.add("active"); $("#btn-files").classList.remove("active");
    ftIn.focus(); ftIn.select();
  }
  $("#btn-fulltext").addEventListener("click", showSearchPane);
  document.addEventListener("keydown", (e) => {
    if ((e.ctrlKey || e.metaKey) && e.shiftKey && ["f", "כ"].includes(e.key.toLowerCase())) { e.preventDefault(); showSearchPane(); }
  });

  // ------------------------------------------------------------------ routing
  function go(hash) { if (location.hash === hash) route(); else location.hash = hash; }
  async function route() {
    const [h, qid] = decodeURI(location.hash.replace(/^#\/?/, "")).split("|");
    app.classList.remove("mobile-sidebar");
    if (!h) { home(); return; }
    await openNote(h);
    if (qid) {
      const sec = document.getElementById(qid);
      if (sec) {
        const box = sec.querySelector(".callout.question");
        highlightIn(box, lastTerms);
        sec.scrollIntoView({ block: "start" });
        box.classList.add("flash");
        setTimeout(() => box.classList.remove("flash"), 1600);
      }
    }
  }
  window.addEventListener("hashchange", route);

  fetch("data/index.json")
    .then((r) => r.json())
    .then((idx) => {
      INDEX = idx;
      flatten(INDEX.tree, []);
      let acc = 0;
      fileStarts = FILES.map((f) => { const s = acc; acc += f.c; return s; });
      COMMON = new Set(((idx.search || {}).common) || []);
      if (!idx.search) $("#btn-fulltext").hidden = true;
      renderTree();
      route();
    })
    .catch(() => { view.innerHTML = `<div class="home"><h1>לא ניתן לטעון את המאגר</h1><p>הקובץ data/index.json חסר. הריצו <code>python tools/serve.py</code>.</p></div>`; });
})();
