// Keep the link in the article when scripts are disabled.
(() => {
  const menu = document.querySelector(".gwas-languages");
  const header = document.querySelector(".md-header__title");
  if (!menu || !header) return;
  header.after(menu);
  document.addEventListener("click", event => {
    if (!menu.contains(event.target)) menu.open = false;
  });
  menu.addEventListener("keydown", event => {
    if (event.key === "Escape" && menu.open) {
      menu.open = false;
      menu.querySelector("summary").focus();
    }
  });
  menu.addEventListener("focusout", event => {
    if (event.relatedTarget && !menu.contains(event.relatedTarget)) menu.open = false;
  });
  if (location.pathname.endsWith("/glossary/")) return;
  const links = document.querySelectorAll(".gwas-language, .translation-credit a[hreflang]");
  // Layout shifts from images and typesetting can move the tracked section.
  // Restore the incoming heading once, unless the reader has moved on.
  const incoming = location.hash;
  if (incoming) {
    const events = new AbortController();
    for (const type of ["wheel", "keydown", "pointerdown", "touchstart"]) {
      window.addEventListener(type, () => events.abort(), { signal: events.signal, passive: true });
    }
    window.addEventListener("load", async () => {
      await Promise.allSettled([document.fonts.ready, window.MathJax?.startup?.promise]);
      if (events.signal.aborted) return;
      events.abort();
      const target = document.getElementById(incoming.slice(1));
      if (target && target.matches("article :is(h1,h2,h3,h4,h5,h6)")) {
        if (location.hash !== incoming) return;
        target.scrollIntoView({ behavior: "instant" });
        syncSection();
      }
    }, { once: true });
  }
  function syncSection(hash = location.hash) {
    for (const link of links) link.hash = hash;
  }
  syncSection();
  window.addEventListener("hashchange", () => syncSection());

  // On manual scroll, update only the language links. Keep explicit URLs stable.
  function followReadingPosition() {
    const top = header.getBoundingClientRect().bottom + 48;
    let section = "";
    for (const heading of document.querySelectorAll("article :is(h2,h3,h4,h5,h6)[id]")) {
      if (!heading.getClientRects().length) continue;
      if (heading.getBoundingClientRect().top > top) break;
      section = heading.id;
    }
    syncSection(section);
  }
  function trackScroll() {
    window.addEventListener("scrollend", followReadingPosition, {once: true});
  }
  for (const type of ["wheel", "touchmove"]) {
    window.addEventListener(type, trackScroll, {passive: true});
  }
  window.addEventListener("keydown", event => {
    if (["ArrowDown", "ArrowUp", "PageDown", "PageUp", "Home", "End", " "].includes(event.key)) {
      trackScroll();
    }
  });
})();
// Correction 2026-12-21 Keep the active section across language changes.

(() => {
  const filter = document.querySelector(".term-filter");
  if (!filter) return;
  const input = filter.querySelector("input");
  const status = filter.querySelector('[role="status"]');
  const rows = Array.from(document.querySelectorAll(".term-list tbody tr"));
  const japanese = document.documentElement.lang === "ja";
  const normalize = value => value.normalize("NFKC").toLowerCase().replace(/\s+/g, "");
  const entries = rows.map(row => Array.from(row.cells).slice(0, 3)
    .map(cell => normalize(cell.textContent)).join(" "));
  function update() {
    const query = normalize(input.value);
    let count = 0;
    rows.forEach((row, i) => {
      row.hidden = !entries[i].includes(query);
      if (!row.hidden) count++;
    });
    status.textContent = japanese
      ? (count ? count + " 件" : "該当する用語はありません")
      : (count ? count + " 个词条" : "未找到词条");
  }
  filter.hidden = false;
  input.addEventListener("input", update);
  update();
})();

// The pinned theme ships the search dialog separately from its language pack.
if (["zh", "ja"].includes(document.documentElement.lang)) {
  const japanese = document.documentElement.lang === "ja";
  const labels = new Map(japanese ? [
    ["Search", "検索"], ["Close search", "検索を閉じる"], ["Filters", "絞り込み"],
    ["Tags", "タグ"], ["Search results", "検索結果"], ["No results", "一致する結果がありません"],
    ["Loading search…", "検索を準備しています…"]
  ] : [
    ["Search", "搜索"], ["Close search", "关闭搜索"], ["Filters", "筛选"],
    ["Tags", "标签"], ["Search results", "搜索结果"], ["No results", "没有找到结果"],
    ["Loading search…", "正在加载搜索…"]
  ]);
  labels.set("Use Up and Down arrow keys to move between tags. Press Space or Enter to toggle a tag.",
    japanese ? "上下の矢印キーでタグを移動し、スペースキーまたは Enter キーで選択を切り替えます。"
             : "用上下方向键在标签之间移动，按空格键或回车键切换选择。");
  function localizeSearch() {
    // The theme creates the shadow host before fetching the index. The
    // dialog itself may not exist yet, even when window.load has fired.
    const root = Array.from(document.body.children).find(el => el.shadowRoot)?.shadowRoot;
    if (!root) return;
    function translate() {
      for (const el of root.querySelectorAll("[aria-label], [placeholder]")) {
        for (const attr of ["aria-label", "placeholder"]) {
          const label = labels.get(el.getAttribute(attr));
          if (label) el.setAttribute(attr, label);
        }
      }
      for (const el of root.querySelectorAll('h3, h4, [role="status"], span[id$="-hint"]')) {
        if (el.closest('[role="listbox"]')) continue;
        // The search component retains its text node between queries.
        // Replacing that node would freeze the count on the first result.
        const node = el.firstChild;
        if (!node || node.nodeType !== Node.TEXT_NODE) continue;
        const text = node.data;
        const localized = labels.get(text) || text.replace(/^([0-9,]+) results?$/, japanese ? "$1 件" : "$1 条结果");
        if (localized !== text) node.data = localized;
      }
    }
    translate();
    new MutationObserver(translate).observe(root, {subtree: true, childList: true, characterData: true});
  }
  document.addEventListener("DOMContentLoaded", localizeSearch, {once: true});
}
