# How to set up a prototype and wire flows and overlays

Next: [prototype-audit.md](prototype-audit.md). API calls: [api-interactions-validation.md](api-interactions-validation.md).

## 1. File Setup for Prototyping

Before wiring interactions, ensure boards are named and positioned correctly.

### Board naming convention

```text
/flows/[journey]-start    ← flow entry points
/screens/[screen-name]    ← intermediate screens
/screens/[screen-name]-empty  ← empty state variant
/screens/[screen-name]-error  ← error state variant
overlay/[overlay-name]    ← overlay/modal boards
```

### Discovery prompt

```text
"List all boards on this page. For each board output:
{ name, x, y, width, height, interactionCount }
Flag any boards not following the /flows/ or /screens/ or overlay/ naming convention.
Propose renames. Do not apply until approved."
```

### Positioning check prompt

```text
"Check board layout on this page. Are boards in a left-to-right logical flow order?
Group boards by user journey and identify gaps or orphaned boards.
Describe the proposed layout. Do not move anything yet."
```

---

## 2. Wiring a Linear Flow

Use when: connecting a series of screens in sequence.

### Step 1: Map the flow

```text
"List all boards named /screens/* on this page in left-to-right order.
Output: [ { name, x, interactionCount } ]
I will confirm the intended navigation sequence before wiring."
```

### Step 2: Wire one connection at a time

```javascript
// Example: wire Home → Login with slide animation
const boards = penpotUtils.findShapes((s) => s.type === "board", penpot.root);
const home = boards.find((b) => b.name === "/flows/onboarding-start");
const login = boards.find((b) => b.name === "/screens/login");

if (!home || !login)
  return { error: "Board not found", boards: boards.map((b) => b.name) };

home.addInteraction("click", {
  type: "navigate-to",
  destination: login,
  animation: {
    type: "slide",
    way: "in",
    direction: "left",
    duration: 300,
    easing: "ease-in-out",
  },
});

return { wired: `${home.name} → ${login.name}`, status: "ok" };
```

### Step 3: Wire back navigation

```javascript
// Runs in its own `execute` call — re-resolve the boards from Step 2,
// don't rely on variables from a previous call's scope.
const boards = penpotUtils.findShapes((s) => s.type === "board", penpot.root);
const home = boards.find((b) => b.name === "/flows/onboarding-start");
const login = boards.find((b) => b.name === "/screens/login");
if (!home || !login)
  return { error: "Board not found", boards: boards.map((b) => b.name) };

const back = penpotUtils.findShapes((s) => s.name === "btn-back", login)[0];
if (!back) return "btn-back not found on login board";

back.addInteraction("click", {
  type: "navigate-to",
  destination: home,
  animation: {
    type: "slide",
    way: "out",
    direction: "left",
    duration: 300,
    easing: "ease-in-out",
  },
});
```

### Step 4: Wire entire sequence programmatically

```javascript
// Wire a sequence: boards must be in order
const sequence = [
  "/screens/screen-1",
  "/screens/screen-2",
  "/screens/screen-3",
  "/screens/screen-4",
];
const boards = penpotUtils.findShapes((s) => s.type === "board", penpot.root);
const ordered = sequence.map((name) => boards.find((b) => b.name === name));

const missing = sequence.filter((_, i) => !ordered[i]);
if (missing.length > 0) return { error: "Missing boards", missing };

const results = [];
// Wire forward only — 5 connections max per call
for (let i = 0; i < Math.min(ordered.length - 1, 5); i++) {
  ordered[i].addInteraction("click", {
    type: "navigate-to",
    destination: ordered[i + 1],
    animation: { type: "dissolve", duration: 250 },
  });
  results.push(`${ordered[i].name} → ${ordered[i + 1].name}`);
}
return { wired: results };
```

---

## 3. Overlay & Modal Patterns

Use when: adding modals, tooltips, drawers, or confirmation dialogs.

### Overlay board setup

```javascript
// Overlay boards should be sized to match their content, not the full screen
// Position doesn't matter on canvas — Penpot positions them relative to trigger at runtime

const sourceBoard = penpotUtils.findShape((s) => s.name === "/screens/settings");
const boards = penpotUtils.findShapes((s) => s.type === "board", penpot.root);
const modal = boards.find((b) => b.name === "overlay/confirm-delete");
const trigger = sourceBoard
  ? penpotUtils.findShapes((s) => s.name === "btn-delete", sourceBoard)[0]
  : null;

if (!modal || !trigger) {
  return {
    skipped: true,
    reason: "Missing overlay board or trigger",
    modal: Boolean(modal),
    trigger: Boolean(trigger),
  };
}

trigger.addInteraction("click", {
  type: "open-overlay",
  destination: modal,
  position: "center", // 'center'|'manual'|'top-left'|'bottom-right'|...
  closeWhenClickOutside: true,
  addBackgroundOverlay: true, // dim background
  animation: { type: "dissolve", duration: 200, easing: "ease-out" },
});
```

### Close button wiring (inside overlay board)

```javascript
// Runs in its own `execute` call — re-resolve the overlay board, don't
// rely on `modal` from a previous call's scope.
const modal = penpotUtils
  .findShapes((s) => s.type === "board", penpot.root)
  .find((b) => b.name === "overlay/confirm-delete");
if (!modal) return { error: "overlay/confirm-delete board not found" };

const closeBtn = penpotUtils.findShapes(
  (s) => s.name === "btn-close",
  modal,
)[0];
if (!closeBtn) return { error: "btn-close not found on overlay board" };
closeBtn.addInteraction("click", { type: "close-overlay" });
```

### Toggle overlay (e.g. tooltip, dropdown)

```javascript
triggerShape.addInteraction("click", {
  type: "toggle-overlay",
  destination: tooltipBoard,
  position: "bottom-left",
  closeWhenClickOutside: true,
  animation: { type: "dissolve", duration: 150 },
});
```

### Drawer (slide-in overlay)

```javascript
triggerShape.addInteraction("click", {
  type: "open-overlay",
  destination: drawerBoard,
  position: "manual",
  manualPositionLocation: { x: 0, y: 0 }, // left edge
  closeWhenClickOutside: true,
  animation: {
    type: "slide",
    way: "in",
    direction: "left",
    duration: 300,
    easing: "ease-out",
  },
});
```

---
