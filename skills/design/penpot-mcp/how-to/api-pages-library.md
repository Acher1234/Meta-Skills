# How to manage pages and create library assets

Part of the Plugin API reference (index in `SKILL.md`). Silent failures: [avoid-pitfalls.md](avoid-pitfalls.md).

## 4. Page Management API

### Read pages

```javascript
// List all pages (returns {id, name}[] — lightweight)
const pages = penpotUtils.getPages(); // [{id, name}]

// Get Page object by name/id (full Page API)
const pageByName = penpotUtils.getPageByName("Mobile"); // Page | null
const pageById = penpotUtils.getPageById("uuid"); // Page | null

// Current page
const currentPage = penpot.currentPage; // Page | null
```

### Page-scoped shape search (preferred over root search)

```javascript
// Criteria-based search on a specific page — cleaner than predicate on root
const page = penpotUtils.getPageByName("Mobile");
if (!page) return { error: "Page not found", pageName: "Mobile" };

const boards = page.findShapes({ type: "board" });
const named = page.findShapes({ name: "Header" });
const like = page.findShapes({ nameLike: "btn-" });
// Type options: 'board'|'rectangle'|'ellipse'|'text'|'group'|'path'|'image'|'boolean'|'svg-raw'
```

### Create and navigate pages

```javascript
// Create a new page
const newPage = penpot.createPage();
newPage.name = "Foundations";

// Navigate to a page — SEPARATE CALL from writes that follow
penpot.openPage(page); // pass Page object
penpot.openPage(page.id); // or page id string
// After openPage, penpot.root reflects the new page. penpot.currentPage ALSO
// updates immediately on Penpot ≥ 2.17.0, but stays stale until the NEXT call
// on Penpot ≤ 2.16.x (plugin-bridge bug, fixed upstream in 2.17.0 — #10078).
// Prefer using the page handle directly instead of re-reading currentPage in
// the same call. See avoid-pitfalls.md "Page switching" for the full guidance.
```

### Move shapes between pages

```javascript
// Access root of any page and append to it
const targetPage = penpotUtils.getPageByName("Mobile");
targetPage.root.appendChild(board); // moves board to that page's root
// ⚠️ On Penpot ≤ 2.16.x, cross-page appendChild silently no-ops (same bug as
// #10078, fixed in 2.17.0). On those versions, navigate with openPage() first
// (separate call) and append on the then-current page root instead.
```

### idempotent ensurePage helper

```javascript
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
```

### Page flows (prototype entry points) — via API

```javascript
// Flows CAN be created via API (Page.createFlow)
const page = penpot.currentPage;
const entryBoard = penpotUtils.findShape(
  (s) => s.name === "/flows/onboarding-start",
);
if (!entryBoard) return { error: "Entry board not found" };
const flow = page.createFlow("Onboarding", entryBoard);

// Remove a flow
page.removeFlow(flow);

// List existing flows
page.flows; // Flow[]
```

### Ruler guides

```javascript
page.addRulerGuide("vertical", 320); // 'horizontal' | 'vertical'
page.addRulerGuide("horizontal", 64, board); // optional: board-scoped guide
page.removeRulerGuide(guide);
page.rulerGuides; // RulerGuide[]
```

---

## 5. Library Creation API

### Create library color

```javascript
function ensureColor(name, hex) {
  const existing = penpot.library.local.colors.find((c) => c.name === name);
  if (existing) return existing;
  const color = penpot.library.local.createColor();
  color.name = name; // supports path: 'Brand/Primary'
  color.color = hex; // ← .color not .fillColor
  return color;
}

// Access
color.name; // 'Brand/Primary'
color.color; // '#RRGGBB' — the hex value passed in
color.path; // path segment (before last '/')
```

### Create library typography

```javascript
function ensureTypography(
  name,
  fontFamilies,
  fontWeight,
  fontSize,
  lineHeight,
  letterSpacing,
  textTransform,
) {
  const existing = penpot.library.local.typographies.find(
    (t) => t.name === name,
  );
  if (existing) return existing;
  const typo = penpot.library.local.createTypography();
  typo.name = name;
  typo.fontFamilies = fontFamilies; // ← 'fontFamilies' not 'fontFamily'
  typo.fontWeight = fontWeight; // string: '700'
  typo.fontSize = fontSize; // string: '16' (MUST be string)
  typo.lineHeight = lineHeight; // string: '1.5'
  typo.letterSpacing = letterSpacing; // string: '0.02'
  typo.fontStyle = "normal"; // 'normal' | 'italic' | null
  if (textTransform) typo.textTransform = textTransform; // 'uppercase' | 'capitalize' | 'lowercase'
  return typo;
}

// Apply to a text shape
typo.applyToText(textShape); // apply typography style to whole text
typo.applyToTextRange(range); // apply to a text range
typo.setFont(font, variant); // set font + variant from Fonts API
```

### Create library component

```javascript
function ensureComponent(name, shapes) {
  const existing = penpot.library.local.components.find((c) => c.name === name);
  if (existing) return existing; // idempotent retry: return the found component, not null
  const component = penpot.library.local.createComponent(shapes); // shapes: Shape[]
  component.name = name; // supports path: 'category/component/variant'
  return component;
}

// Typical pattern: clone shape, position it off-canvas, then create component
const clone = sourceShape.clone(); // clones into the SAME parent as sourceShape
// clone.x/.y is READ-ONLY when the clone is parented (see gotcha table above) —
// direct assignment silently no-ops there, so always go through setParentXY.
penpotUtils.setParentXY(clone, 3400, 0);
const component = penpot.library.local.createComponent([clone]);
component.name = "category/component/variant";
```

### Variants and component overrides (Penpot 2.16–2.18)

Source: plugin types at tag `2.18.0` (`plugins/libs/plugin-types/index.d.ts`) and the server's
`overview` text. Availability depends on the server version: check with `typeof` before relying on a method.

```javascript
// NOTE: penpotUtils.createVariantContainer is NOT in this skill's bundled plugin.
// Verified path on 2.19: setVariants() in scripts/ds-helpers.js (wraps the steps below).

// Low-level path, strict order (2.17.0 fixed the undocumented multi-step workflow, #10149):
// 1) penpot.createVariantFromComponents(mainInstances: Board[]) -> VariantContainer ("Property 1")
// 2) container.variants.renameProperty(0, "Size"); addProperty(); renameProperty(pos, name)
// 3) for every component x property: comp.setVariantProperty(pos, value)
// Unverified third-party report (penpot-ai-kit, 2.16.0-RC10): mutating an existing variant
// component this way corrupted the file. Duplicate the file first when using the low-level path.

libraryComponent.isVariant(); // type guard -> LibraryVariantComponent (2.16.0, #9302)
instance.switchVariant(pos, value); // swap an instance to the nearest variant with that value
instance.resetOverrides(); // reset a copy's overrides to the main (2.17.0, #10561)
```

---
