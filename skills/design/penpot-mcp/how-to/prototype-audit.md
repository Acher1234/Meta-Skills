# How to build multi-flow prototypes, audit interactions and pick animations

Basics first: [prototype-flows.md](prototype-flows.md).

## 4. Multi-Flow Prototype

Use when: designing a prototype with multiple independent user journeys.

### Flow entry board naming

```text
/flows/guest-checkout-start
/flows/member-login-start
/flows/onboarding-start
/flows/error-recovery-start
```

### Audit prompt

```text
"List all boards prefixed /flows/ on this page.
For each flow entry, trace the complete connected graph of interactions.
Output: { flowName, steps: [{board, trigger, action, destination}], deadEnds: [] }
Flag any dead ends (boards reachable in the flow with no onward interaction)."
```

### Wire branching flows

```javascript
// Conditional path: login success → dashboard, login fail → error screen
const boards = penpotUtils.findShapes((s) => s.type === "board", penpot.root);
const loginBoard = boards.find((b) => b.name === "/screens/login");
if (!loginBoard) return { error: "Board not found", boards: boards.map((b) => b.name) };

const loginBtn = penpotUtils.findShapes(
  (s) => s.name === "btn-login",
  loginBoard,
)[0];
const dashboard = boards.find((b) => b.name === "/screens/dashboard");
if (!loginBtn || !dashboard)
  return { error: "btn-login or dashboard board not found" };
// Note: Penpot cannot add conditional logic through the bridge — wire the happy path first
// Add error state as a separate screen accessible from a secondary trigger

loginBtn.addInteraction("click", {
  type: "navigate-to",
  destination: dashboard,
  animation: { type: "dissolve", duration: 300 },
});

// Wire error state from separate "Show error" trigger
const showErrorBtn = penpotUtils.findShapes(
  (s) => s.name === "btn-show-error",
  loginBoard,
)[0];
const errorScreen = boards.find((b) => b.name === "/screens/login-error");
if (showErrorBtn && errorScreen) {
  showErrorBtn.addInteraction("click", {
    type: "navigate-to",
    destination: errorScreen,
    animation: { type: "dissolve", duration: 200 },
  });
}
```

---

## 5. Interaction Audit

Use when: checking prototype completeness before a user testing session or handoff.

### Full audit

```text
"Run a full interaction audit on this page:
1. List all boards and their interaction count
2. List all boards with 0 interactions (potential dead ends)
3. List all broken interactions (destination board doesn't exist)
4. List all flow entry points (/flows/* boards)
5. Calculate prototype coverage: (boards with interactions / total boards) × 100

Output as JSON with a 'prototypeCoverage' percentage and a 'readyForTesting' boolean
(true if coverage ≥ 80% and 0 broken interactions)."
```

### Remove all interactions (reset)

```javascript
// Use carefully — no undo via the bridge
const allBoards = penpotUtils.findShapes(
  (s) => s.type === "board",
  penpot.root,
);
// Track progress with a cursor in `storage`, scoped to the current page —
// without the page check, switching pages between calls applies the wrong
// page's cursor to the new board list and can skip every board there.
if (storage.resetInteractionsPageId !== penpot.currentPage.id) {
  storage.resetInteractionsCursor = 0;
  storage.resetInteractionsPageId = penpot.currentPage.id;
}
const cursor = storage.resetInteractionsCursor || 0;
const batch = allBoards.slice(cursor, cursor + 5);
let removed = 0;
batch.forEach((board) => {
  // Iterate a COPY — `.remove()` mutates `board.interactions` in place, so
  // iterating the live array directly skips every second entry.
  [...(board.interactions || [])].forEach((i) => {
    i.remove();
    removed++;
  });
});
storage.resetInteractionsCursor = cursor + batch.length;
const remaining = allBoards.length - storage.resetInteractionsCursor;
if (remaining <= 0) {
  // done — reset for next run
  delete storage.resetInteractionsCursor;
  delete storage.resetInteractionsPageId;
}
return { removedCount: removed, remaining: Math.max(remaining, 0) };
```

---

## 6. Low-Fidelity to High-Fidelity Progression

### Lo-fi board creation

```javascript
// Greyscale wireframe boards — no components, just structure
const screens = ["Home", "Search", "Detail", "Cart", "Checkout"];
let x = 0;
screens.forEach((name) => {
  const board = penpot.createBoard();
  board.name = `/wireframes/${name}`;
  board.resize(375, 812);
  board.fills = [{ fillColor: "#F5F5F5", fillOpacity: 1 }];
  // `board` here is root-level (just created, not appended into anything) —
  // direct assignment works; setParentXY is only for parented shapes (see
  // avoid-pitfalls.md).
  board.x = x;
  board.y = 0;

  // Add placeholder header bar
  const header = penpot.createRectangle();
  header.name = "header-bar";
  header.resize(375, 56);
  header.fills = [{ fillColor: "#E0E0E0", fillOpacity: 1 }];
  board.appendChild(header);
  penpotUtils.setParentXY(header, 0, 44); // below status bar

  x += 375 + 100;
});
return { created: screens.length };
```

### Hi-fi upgrade prompt

```text
"For each wireframe board on this page:
1. Identify the equivalent hi-fi screen in the design system (match by function, not name)
2. List components from the design system library that should replace each wireframe element
3. Do not make any changes — produce a mapping table:
   { wireframeBoard, hiFiEquivalent, componentsToUse: [], tokensToApply: [] }"
```

---

## 7. Animation Selection Guide

| Transition type                | Recommended animation | Duration | Notes              |
| ------------------------------ | --------------------- | -------- | ------------------ |
| Screen → screen (forward)      | Slide in-left         | 300ms    | Standard nav       |
| Screen → screen (back)         | Slide out-left        | 300ms    | Matches forward    |
| Screen → screen (up hierarchy) | Dissolve              | 250ms    | Dashboard → detail |
| Modal open                     | Dissolve              | 200ms    | Fast, minimal      |
| Drawer open                    | Slide in-left/right   | 300ms    | Match drawer side  |
| Tooltip / popover              | Dissolve              | 150ms    | Very fast          |
| Splash → main                  | Dissolve              | 400ms    | Deliberate         |
| Onboarding step                | Push                  | 300ms    | Conveys sequence   |
| Error / success state          | Dissolve              | 200ms    | No slide needed    |

**Easing guide:**

- `ease-in-out` → smooth, polished; best for screen transitions
- `ease-out` → overlay appears quickly, feels responsive
- `ease-in` → element leaves quickly; use for exit animations
- `linear` → only for loading bars or mechanical animations
