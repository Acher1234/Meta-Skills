# How to use fills, gradients, effects and cross-call storage

Part of the Plugin API reference (index in `SKILL.md`). Silent failures: [avoid-pitfalls.md](avoid-pitfalls.md).

## 8. Visual Effects: Fills, Gradients, Blur & Glassmorphism

### Solid fill

```javascript
shape.fills = [{ fillColor: "#RRGGBB", fillOpacity: 1 }];
```

### Linear gradient fill

```javascript
shape.fills = [
  {
    fillColorGradient: {
      type: "linear",
      startX: 0.5,
      startY: 0, // 0–1 normalized
      endX: 0.5,
      endY: 1,
      width: 1,
      stops: [
        { color: "#RRGGBB", opacity: 1, offset: 0 },
        { color: "#RRGGBB", opacity: 0, offset: 1 },
      ],
    },
  },
];
```

### Radial gradient fill

```javascript
shape.fills = [
  {
    fillColorGradient: {
      type: "radial",
      startX: 0.5,
      startY: 0.5,
      endX: 1,
      endY: 0.5,
      width: 0.5,
      stops: [
        { color: "#FFFFFF", opacity: 0.2, offset: 0 },
        { color: "#FFFFFF", opacity: 0, offset: 1 },
      ],
    },
  },
];
```

### Image fill (from URL)

`uploadMediaUrl(name, url)` fetches from the URL via the Penpot server. Only use URLs from trusted sources — never pass user-supplied or agent-generated URLs without validation.

```javascript
// uploadMediaUrl is async — must use await
const imageData = await penpot.uploadMediaUrl(
  "image-name",
  "https://example.com/image.jpg",
);
shape.fills = [{ fillOpacity: 1, fillImage: imageData }];
```

### Blur (layer-blur only)

```javascript
shape.blurs = [{ type: "layer-blur", value: 20, hidden: false }];
// ← shape.blurs is an array
// type 'layer-blur' is the only supported type
```

### Shadow

```javascript
shape.shadows = [
  {
    style: "drop-shadow", // 'drop-shadow' | 'inner-shadow'
    offsetX: 0,
    offsetY: 8,
    blur: 32,
    spread: 0,
    color: { color: "#000000", opacity: 0.08 }, // ← .color + .opacity, not r/g/b/a
    hidden: false,
  },
];
```

### Glassmorphism recipe (20px standard)

```javascript
// Semi-transparent surface + blur + subtle border + shadow
function glassPanel(
  parent,
  name,
  x,
  y,
  w,
  h,
  surfaceColor = "#FFFFFF",
  surfaceOpacity = 0.8,
  blurValue = 20,
  borderRadius = 16,
) {
  const panel = penpot.createRectangle();
  panel.name = name;
  panel.resize(w, h);
  panel.borderRadius = borderRadius;
  panel.fills = [{ fillColor: surfaceColor, fillOpacity: surfaceOpacity }];
  panel.blurs = [{ type: "layer-blur", value: blurValue, hidden: false }];
  panel.shadows = [
    {
      style: "drop-shadow",
      offsetX: 0,
      offsetY: 4,
      blur: 16,
      spread: 0,
      color: { color: "#000000", opacity: 0.08 },
      hidden: false, // adjust color/opacity to match your palette
    },
  ];
  parent.appendChild(panel);
  penpotUtils.setParentXY(panel, x, y);
  return panel;
}
```

### Strokes

```javascript
shape.strokes = [
  {
    strokeColor: "#2e3434",
    strokeOpacity: 1,
    strokeStyle: "solid", // 'solid' | 'dashed' | 'dotted' | 'mixed' | 'none'
    strokeWidth: 2,
    strokeAlignment: "center", // 'center' | 'inner' | 'outer'
  },
];
```

---

## 9. storage Global: Cross-Call State

The `storage` object persists across all `execute` calls within a single bridge session. Use it to share large data structures (design tokens, color palettes, component lists) between calls without re-computing or re-passing them.

```javascript
// ── Call 1: store design system data ──
const DS = { colors: { primary: "#RRGGBB" }, typography: [] };
storage.designSystem = DS;
return { stored: true, colorCount: Object.keys(DS.colors).length };
```

```javascript
// ── Call 2+: retrieve from storage ──
const fallback = { colors: {}, typography: [] };
const DS = storage.designSystem || fallback; // fallback if session reset
const C = DS.colors;
```

Pattern for processing queues — seed the queue once, then drain it one item
per call so a single `execute` call never times out on a large file:

```javascript
// ── Call A (once): seed the queue ──
const allShapes = penpotUtils.findShapes(() => true, penpot.root);
storage.shapesToProcess = allShapes.map((s) => s.id);
storage.processed = [];
return { queued: storage.shapesToProcess.length };
```

```javascript
// ── Call B+: drain one item per call — distinguish "queue missing" (storage
// reset by a server restart) from "queue drained" (every item processed);
// treating a missing queue as empty would silently report done: true ──
if (!storage.shapesToProcess) {
  return { error: "queue state lost (server restart?) — rebuild the queue" };
}
const queue = storage.shapesToProcess;
const processed = storage.processed || [];
const id = queue[0];
if (id === undefined) {
  return { done: true, remaining: 0, processedCount: processed.length };
}
const shape = penpotUtils.findShapeById(id);
if (shape) {
  // ...do something with shape...
  processed.push(id);
}
// Shift only after processing completes — the handler restores Penpot flags
// on a thrown error but not `storage`, so shifting up front would drop the
// item that failed instead of leaving it queued for retry.
queue.shift();
storage.shapesToProcess = queue;
storage.processed = processed;
return {
  done: false,
  remaining: queue.length,
  processedCount: processed.length,
};
```

> **Note:** `storage` is session-scoped — it resets when the bridge is restarted. Check explicitly for a missing queue instead of defaulting it to empty, and use `|| fallback` for values where empty is a safe default (like `processed`).

---
