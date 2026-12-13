# How to add interactions and validate a design

Part of the Plugin API reference (index in `SKILL.md`). Silent failures: [avoid-pitfalls.md](avoid-pitfalls.md).

## 14. Interactions, Flows & Animations

### Interaction model

```typescript
interface Interaction {
  trigger: Trigger; // 'click' | 'mouse-enter' | 'mouse-leave' | 'after-delay'
  delay?: number | null; // ms; only for 'after-delay'
  action: Action;
  remove(): void;
}
type Action =
  | NavigateTo
  | OpenOverlay
  | ToggleOverlay
  | CloseOverlay
  | PreviousScreen
  | OpenUrl;
```

### Animation types

```typescript
{ type: 'dissolve', duration: 300, easing?: 'linear'|'ease'|'ease-in'|'ease-out'|'ease-in-out' }
{ type: 'slide', way: 'in'|'out', direction: 'left'|'right'|'up'|'down', duration: 300, easing?: ... }
{ type: 'push', direction: 'left'|'right'|'up'|'down', duration: 300, easing?: ... }
```

### Add interactions

```javascript
const home = penpotUtils.findShape((s) => s.name === "Home");
const detail = penpotUtils.findShape((s) => s.name === "Detail");
if (!home || !detail) return { error: "Home or Detail board not found" };

// Navigate with animation
home.addInteraction("click", {
  type: "navigate-to",
  destination: detail,
  animation: { type: "dissolve", duration: 300, easing: "ease-in-out" },
});

// After-delay (splash screen)
home.addInteraction(
  "after-delay",
  { type: "navigate-to", destination: detail },
  2000,
);

// Open overlay
const modal = penpotUtils.findShape((s) => s.name === "overlay/confirm-delete");
if (!modal) return { error: "overlay/confirm-delete board not found" };
home.addInteraction("click", {
  type: "open-overlay",
  destination: modal,
  position: "center",
  closeWhenClickOutside: true,
  addBackgroundOverlay: true,
  animation: { type: "dissolve", duration: 200 },
});
```

### Create prototype flow via API

```javascript
// Flows (prototype entry points) can be created directly via Page API
const page = penpot.currentPage;
const entryBoard = penpotUtils.findShape(
  (s) => s.name === "/flows/onboarding-start",
);
if (!entryBoard) return { error: "Entry board not found" };
page.createFlow("Onboarding", entryBoard);
// page.flows returns all Flow objects on the page
```

### Animation duration guide

| 100ms | subtle state change (toggle, checkbox) |
| 200ms | component transition (modal open) |
| 300ms | screen navigation |
| 400ms+ | deliberate (onboarding, hero) |

---

## 15. Validation Patterns

```javascript
const allBoards = penpotUtils.findShapes(
  (s) => s.type === "board",
  penpot.root,
);
const allBoardNames = new Set(allBoards.map((b) => b.name));
// The `execute` command has no documented API to enumerate OTHER pages, so this audit
// is scoped to the current page. If some interactions legitimately target
// boards on other pages (get their names from `overview`), list
// them here so they aren't flagged as broken.
const otherPageBoardNames = [];
const knownBoardNames = new Set([...allBoardNames, ...otherPageBoardNames]);

// Accessibility checks
const tinyText = penpotUtils.findShapes(
  // fontSize is null for a text run with MIXED sizes, and Number(null) is 0 —
  // guard the null explicitly so mixed-size text isn't reported as tiny.
  (s) => s.type === "text" && s.fontSize != null && Number(s.fontSize) < 12,
  penpot.root,
);
const hardCodedFills = penpotUtils.findShapes(
  (s) => s.fills?.some((f) => f.fillColor && !f.fillColorRefId),
  penpot.root,
);

// Naming checks
const autoNamed = penpotUtils.findShapes(
  (s) => /^(Rectangle|Ellipse|Text|Group|Frame|Board)\s*\d+$/.test(s.name),
  penpot.root,
);

// Prototype coverage
const unwiredBoards = allBoards
  .filter((b) => !b.interactions?.length)
  .map((b) => b.name);

// Only these action types resolve to a destination board; "close-overlay" and
// similar have none by design and must never be flagged as broken.
const DESTINATION_ACTION_TYPES = new Set([
  "navigate-to",
  "open-overlay",
  "toggle-overlay",
]);
// Interactions can be attached to any shape, not only boards (e.g. a
// "btn-back" nested inside one) — scan the whole tree so those aren't missed.
const shapesWithInteractions = penpotUtils.findShapes(
  (s) => s.interactions?.length > 0,
  penpot.root,
);
const brokenInteractions = shapesWithInteractions
  .flatMap((s) =>
    (s.interactions || []).map((i) => {
      const needsDestination = DESTINATION_ACTION_TYPES.has(i.action?.type);
      const dest = i.action?.destination;
      return {
        source: s.name,
        dest: dest?.name ?? null,
        // Broken when a destination is required but missing (points at a
        // deleted board) or names a board this scan doesn't know about —
        // NOT when destination is simply absent by design (close-overlay).
        broken: needsDestination && (!dest || !knownBoardNames.has(dest.name)),
      };
    }),
  )
  .filter((i) => i.broken);

// Token coverage
const tokenSetNames = penpot.library.local.tokens.sets.map((s) => s.name);

// Nesting depth
function getDepth(shape, d = 0) {
  if (!shape.children?.length) return d;
  return Math.max(...shape.children.map((c) => getDepth(c, d + 1)));
}

return {
  tinyTextCount: tinyText.length,
  hardCodedFillCount: hardCodedFills.length,
  autoNamedCount: autoNamed.length,
  unwiredBoardCount: unwiredBoards.length,
  unwiredBoards,
  brokenInteractions,
  tokenSetNames,
  maxNestingDepth: getDepth(penpot.root),
};
```

---
