# How to write idempotent scripts and discover a design system

Part of the Plugin API reference (index in `SKILL.md`). Silent failures: [avoid-pitfalls.md](avoid-pitfalls.md).

## 10. Idempotency Helpers

Always use idempotent helpers for design system construction — calls will often be retried after partial failures.

```javascript
// Idempotent set creation
function ensureSet(name) {
  return (
    penpot.library.local.tokens.sets.find((s) => s.name === name) ||
    penpot.library.local.tokens.addSet({ name })
  );
}

// Idempotent token addition
function addToken(set, type, name, value) {
  return (
    set.tokens.find((t) => t.name === name && t.type === type) ||
    set.addToken({ type, name, value: String(value) })
  );
}

// Idempotent color creation
function ensureColor(name, hex) {
  return (
    penpot.library.local.colors.find((c) => c.name === name) ||
    (() => {
      const c = penpot.library.local.createColor();
      c.name = name;
      c.color = hex;
      return c;
    })()
  );
}

// Idempotent typography creation
function ensureTypography(
  name,
  fontFamilies,
  weight,
  size,
  lineHeight,
  letterSpacing,
) {
  return (
    penpot.library.local.typographies.find((t) => t.name === name) ||
    (() => {
      const t = penpot.library.local.createTypography();
      t.name = name;
      t.fontFamilies = fontFamilies;
      t.fontWeight = weight;
      t.fontSize = size;
      t.lineHeight = lineHeight;
      t.letterSpacing = letterSpacing;
      return t;
    })()
  );
}

// Idempotent page creation + navigation
function ensurePage(name) {
  const existing = penpotUtils.getPageByName(name);
  if (existing) {
    penpot.openPage(existing);
    // Return the handle we already hold — re-reading penpot.currentPage in the
    // same call returns the PREVIOUS page on Penpot ≤ 2.16.x (fixed in 2.17.0,
    // #10078). Navigation and writes still belong in separate calls.
    return existing;
  }
  const page = penpot.createPage();
  page.name = name;
  penpot.openPage(page);
  return page;
}

// Idempotent board creation
function ensureBoard(name, x, y, w, h, fill = "#F5F5F5") {
  const existing = penpotUtils.findShape(
    (s) => s.type === "board" && s.name === name,
  );
  if (existing) return existing;
  const board = penpot.createBoard();
  board.name = name;
  board.resize(w, h);
  board.x = x;
  board.y = y;
  board.fills = [{ fillColor: fill, fillOpacity: 1 }];
  return board;
}

// Clear boards by name prefix (useful for re-runs)
// ⚠️ Best-effort only: remove() is unreliable across bridge calls (see avoid-pitfalls.md).
// Deleted boards can reappear in later structural reads, so always re-read the
// structure in a SEPARATE call and confirm the remaining count before proceeding.
function clearBoards(prefix) {
  const matches = penpotUtils.findShapes(
    (s) => s.type === "board" && s.name.startsWith(prefix),
    penpot.root,
  );
  matches.forEach((s) => s.remove());
  return matches.length; // removed in THIS call only — verify in a later call
}
```

---

## 11. Design System Discovery

Run this before any design work:

```javascript
const allShapes = penpotUtils.findShapes(() => true, penpot.root);

// Colors in use on current page
const colors = new Set();
allShapes.forEach((s) => {
  if (s.fills)
    s.fills.forEach((f) => {
      if (f.fillColor) colors.add(f.fillColor);
    });
  if (s.strokes)
    s.strokes.forEach((st) => {
      if (st.strokeColor) colors.add(st.strokeColor);
    });
});

// Library assets
const components = penpot.library.local.components;
const colorStyles = penpot.library.local.colors;
const typographies = penpot.library.local.typographies;
const catalog = penpot.library.local.tokens;

// Prototype coverage
const boardsWithInteractions = allShapes
  .filter((s) => s.type === "board" && s.interactions?.length > 0)
  .map((s) => ({ name: s.name, count: s.interactions.length }));

// All pages
const pages = penpotUtils.getPages().map((p) => {
  const page = penpotUtils.getPageByName(p.name);
  return {
    name: p.name,
    boardCount: page ? page.findShapes({ type: "board" }).length : 0,
  };
});

return {
  pages,
  uniqueColorCount: colors.size,
  colorStyleCount: colorStyles.length,
  componentCount: components.length,
  typographyCount: typographies.length,
  tokenSetCount: catalog.sets.length,
  tokenThemeCount: catalog.themes.length,
  boardsWithInteractions,
  textStyleSample: [
    ...new Set(
      allShapes
        .filter((s) => s.type === "text")
        .map((s) => `${s.fontFamily} ${s.fontSize}/${s.fontWeight}`),
    ),
  ].slice(0, 10),
};
```

---

## 12. Board Positioning

### On current page

```javascript
// Find rightmost edge for next board
const boards = penpotUtils.findShapes((s) => s.type === "board", penpot.root);
let nextX = 0;
const GAP = 100;
boards.forEach((b) => {
  const edge = b.x + b.width;
  if (edge + GAP > nextX) nextX = edge + GAP;
});

const newBoard = penpot.createBoard();
newBoard.resize(375, 812);
newBoard.x = nextX; // ← direct assignment OK for root-level boards
newBoard.y = 0;
return { placedAt: { x: nextX, y: 0 } };
```

### Across multiple pages

```javascript
// Example — replace page names and canvas sizes to match your project
const pageDefs = [
  { name: "Foundations", w: 1600, h: 900 },
  { name: "Mobile", w: 1440, h: 900 },
  { name: "Desktop", w: 1600, h: 900 },
];
// NOTE: create all pages first, then write boards in separate calls per page
```

**Conventions:**

- 100px gap → related screens (same flow)
- 200px+ gap → separate flows or sections
- Wireframes left → final design right

---

## 13. CSS Export

```javascript
const selection = penpot.selection;
if (!selection || selection.length === 0) return "No shape selected";
const css = penpot.generateStyle(selection[0], {
  type: "css",
  includeChildren: true,
});
return css;
```

> `export` (raster/SVG file) may fail with HTTP errors over a remote connection. Always verify structurally via API. Export is best-effort.

---
