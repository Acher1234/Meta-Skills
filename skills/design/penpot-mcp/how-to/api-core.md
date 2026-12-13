# How to use the core Plugin API (shapes, text, layout)

Part of the Plugin API reference (index in `SKILL.md`). Silent failures: [avoid-pitfalls.md](avoid-pitfalls.md).

## 1. Always Check Connection First

```text
Call: `api-info` (or read `overview`)
```

- Succeeds → server running. Skip setup. Proceed to task.
- Fails → ask: "The Penpot direct bridge doesn't appear connected. Is `serve` running and the plugin connected? I can help troubleshoot or guide setup."
- Only walk through setup if user confirms it's not installed.

---

## 2. Core API Reference

All code runs via the `execute` command.

### Read operations

```javascript
// Page structure (current page)
penpotUtils.shapeStructure(penpot.root);
penpotUtils.findShapes((s) => s.type === "text", penpot.root); // predicate-based
penpotUtils.findShapes((s) => s.name.startsWith("icon"), penpot.root);
penpotUtils.findShapes(() => true, penpot.root); // all shapes on current page
penpotUtils.findShape((s) => s.name === "target"); // ← singular, returns first match

// Find by ID
penpotUtils.findShapeById("uuid-string");

// Library reads
penpot.library.local.components;
penpot.library.local.colors;
penpot.library.local.typographies;
penpot.library.local.tokens; // TokenCatalog
penpot.library.local.tokens.sets; // TokenSet[]
penpot.library.local.tokens.themes; // TokenTheme[]

// File context
penpot.currentPage; // Page | null
penpot.currentFile; // File | null
penpot.root; // root Shape of current page

// Interactions on a shape
const board = penpotUtils.findShape((s) => s.name === "Home");
board.interactions; // Interaction[]
```

### Create shape operations

```javascript
const board = penpot.createBoard();
const rect = penpot.createRectangle();
const text = penpot.createText("Hello"); // returns Text | null
if (!text) return { error: "createText returned null" };
const ellipse = penpot.createEllipse();

// Layout on a container
board.addFlexLayout();
board.addGridLayout();

// Z-ordering (NOT appendChild for ordering)
parent.insertChild(0, shape); // index 0 = bottom of stack
parent.appendChild(shape); // appends without z-order control
```

### Modify shape operations

```javascript
// SIZE — always resize(), never direct assignment
shape.resize(400, 300); // ✅
shape.width = 400; // ❌ READ-ONLY

// POSITION
// Top-level shapes (boards on page root): direct assignment WORKS
board.x = 100;
board.y = 200; // ✅ for root-level shapes
// Parented shapes: use utility
penpotUtils.setParentXY(shape, 100, 200); // ✅ for children

// Text grow behavior (MUST reset after every resize)
text.resize(200, 0);
text.growType = "auto-height"; // 'auto-width' | 'auto-height' | 'fixed'

// Fills (solid color)
shape.fills = [{ fillColor: "#3451B2", fillOpacity: 1 }];

// Typography on a text layer
text.fontFamily = "Inter";
text.fontSize = String(16); // always string for safety
text.fontWeight = "400"; // always string
text.lineHeight = String(1.5); // always string
text.letterSpacing = "0";

// Flex layout
const layout = board.addFlexLayout();
layout.dir = "row"; // 'row' | 'column' | 'row-reverse' | 'column-reverse'
layout.gap = 16;
layout.padding = { top: 16, right: 16, bottom: 16, left: 16 };
layout.justifyContent = "center"; // 'start' | 'center' | 'end' | 'space-between'
layout.alignItems = "center"; // 'start' | 'center' | 'end' | 'stretch'

// Visual effects
shape.opacity = 0.9;
shape.blendMode = "multiply"; // 'normal' | 'multiply' | 'screen' | 'overlay' | ...
shape.borderRadius = 20;
shape.hidden = false;
```

### Clone and remove

```javascript
const clone = shape.clone(); // clones to same parent
shape.remove(); // removes shape from current page
// ⚠️ remove() is unreliable across bridge calls (see avoid-pitfalls.md): removed shapes
// can reappear in later structural reads. Treat cleanup as best-effort and
// verify structurally in a subsequent call before relying on it.
interaction.remove(); // removes specific interaction
```

### Plugin data (persistent metadata per shape/page/library)

```javascript
// Shape-level
shape.setPluginData("my-key", "my-value");
shape.getPluginData("my-key");
shape.getPluginDataKeys();

// Library-level (file-wide metadata)
penpot.library.local.setPluginData("spec", JSON.stringify(payload));
penpot.library.local.getPluginData("spec");

// Page-level
page.setPluginData("role", "foundations");

// Shared across plugins (namespace required)
shape.setSharedPluginData("design-system", "token", "color.primary.500");
```

### Community plugin boundaries

The Penpot direct bridge runs through the Penpot Direct Bridge plugin and exposes the Penpot Plugin API. Do not assume it can list installed community plugins, install plugins, launch another plugin, or call another plugin's private UI/API. The documented plugin API supports file content, libraries, comments, user data, and plugin/shared plugin data according to the active plugin's manifest permissions; it is not a general installed-plugin automation bus.

Safe coordination pattern:

1. Use the bridge to inspect the file first.
2. If a task appears to need a community plugin, check only for file-visible evidence such as generated layers, library assets, comments, or namespaced shared plugin data.
3. If the user provides an installed-plugin inventory, treat it as user-provided context and choose a plugin only when the task clearly maps to that plugin's stated capability.
4. If the plugin must run, ask the user to confirm the exact installed plugin and whether they want it used.
5. Ask the user to run that plugin manually when it requires its own UI or permissions, then re-inspect the file with the bridge.
6. Never browse, search, or install plugins from an agent loop unless the user explicitly requested plugin discovery or installation.

---
