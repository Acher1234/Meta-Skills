# How to create tokens, themes and typography

Part of the Plugin API reference (index in `SKILL.md`). Silent failures: [avoid-pitfalls.md](avoid-pitfalls.md).

## 6. Token API

Full `W3C DTCG`-compatible token system accessible via `penpot.library.local.tokens`.

### TokenCatalog

```javascript
const catalog = penpot.library.local.tokens;
catalog.sets; // TokenSet[] in precedence order
catalog.themes; // TokenTheme[]
catalog.addSet({ name: "brand/base" }); // create TokenSet
catalog.addTheme({ group: "Theme", name: "Light" }); // create TokenTheme
catalog.getSetById(id); // TokenSet | undefined
catalog.getThemeById(id); // TokenTheme | undefined
```

### TokenSet

```javascript
const set = catalog.addSet({ name: "brand/base" });
set.name; // string (supports / for grouping)
set.active; // boolean
set.tokens; // Token[]
set.toggleActive(); // activate / deactivate

// Add token to set
const token = set.addToken({
  type: "color", // TokenType (see below)
  name: "color.brand.primary", // dot-path
  value: "#RRGGBB", // TokenValueString — can reference: '{color.base.500}'
});

// TokenType values:
// 'color' | 'dimension' | 'spacing' | 'typography' | 'shadow' | 'opacity'
// 'borderRadius' | 'borderWidth' | 'fontWeights' | 'fontSizes' | 'fontFamilies'
// 'letterSpacing' | 'textDecoration' | 'textCase' | 'number' | 'sizing'

set.duplicate(); // clone set
set.remove(); // delete set
```

### TokenTheme

```javascript
const theme = catalog.addTheme({ group: "Theme", name: "Dark" });
theme.group; // 'Theme'
theme.name; // 'Dark'
theme.active; // boolean
theme.activeSets; // TokenSet[]
theme.addSet(set); // add a TokenSet to this theme
theme.removeSet(set); // remove
theme.toggleActive(); // activate theme
theme.duplicate();
theme.remove();
```

### Finding and applying tokens

`penpotUtils.tokenOverview / findTokenByName / findTokensByName / getTokenSet` are NOT in
this skill's bundled plugin (only in the upstream MCP server). Use `TOK(name)` from
`scripts/ds-helpers.js` (last active set wins).

```javascript
const token = TOK("color.text.primary");

shape.applyToken(token, ["fill"]); // one shape
token.applyToShapes([a, b, c], ["fill"]); // one token, many shapes
// Application is ASYNCHRONOUS: read shape.tokens / resolved values in a LATER call.
// Removing a binding = assigning the property directly (e.g. shape.fills = [...]).
```

### Full token setup example (production pattern)

```javascript
function ensureSet(name) {
  return (
    penpot.library.local.tokens.sets.find((s) => s.name === name) ||
    penpot.library.local.tokens.addSet({ name })
  );
}
function addToken(set, type, name, value) {
  return (
    set.tokens.find((t) => t.name === name && t.type === type) ||
    set.addToken({ type, name, value: String(value) })
  );
}
function ensureTheme(group, name, sets) {
  const existing = penpot.library.local.tokens.themes.find(
    (t) => t.group === group && t.name === name,
  );
  const theme =
    existing || penpot.library.local.tokens.addTheme({ group, name });
  sets.forEach((set) => {
    if (!theme.activeSets.some((a) => a.name === set.name)) theme.addSet(set);
  });
  return theme;
}

const base = ensureSet("brand/base");
addToken(base, "color", "color.brand.primary", "#RRGGBB"); // replace with your brand color
addToken(base, "color", "color.neutral.900", "#171717"); // must exist before it's referenced below
addToken(base, "spacing", "spacing.md", "16");
addToken(base, "borderRadius", "radius.md", "8");
addToken(base, "borderRadius", "radius.lg", "16");
addToken(base, "opacity", "opacity.overlay", "0.8");

const light = ensureSet("theme/light");
addToken(light, "color", "color.bg.default", "#F5F5F5");
addToken(light, "color", "color.text.primary", "{color.neutral.900}"); // reference — resolves against base set above

const dark = ensureSet("theme/dark");
addToken(dark, "color", "color.bg.default", "#121212");

// Activate base + light by default
if (!base.active) base.toggleActive();
if (!light.active) light.toggleActive();

ensureTheme("Theme", "Light", [base, light]);
ensureTheme("Theme", "Dark", [base, dark]);
```

---

## 7. Font & Typography Constraints

### Font weight — must match installed variants

```javascript
// `penpot.library.local.typographies` lists typographies already USED in this
// file — it is not a system font list. There is no documented API to query
// installed system fonts from the `execute` command; check the Fonts picker in the UI
// for that. This only tells you what variants THIS file already relies on.
const typos = penpot.library.local.typographies;
const interWeights = typos
  .filter((t) => t.fontFamilies === "Inter 28pt") // match the real fontFamilies value below, not the bare family name
  .map((t) => t.fontWeight);
// Only use weights confirmed in interWeights array

// Library typographies use 'fontFamilies' (not 'fontFamily')
typo.fontFamilies = "Inter 28pt"; // ← fontFamilies, not fontFamily
```

### Library fontSize — must be string

```javascript
typo.fontSize = "16"; // ✅ string required for library typographies
text.fontSize = "16"; // ✅ string also safest for text layers
text.fontSize = 16; // ✅ also works on text layers but string safer
```

### fontId stale after typography update

Known API limitation: updating `fontFamily`/`fontWeight` on a library typography does not update the internal `fontId` field. Rendered text layers use correct IDs. Do not attempt to patch `fontId` manually. Workaround: delete and recreate the typography style.

---

## 17. Default Design Tokens (Fallback)

**Only when no existing design system. Always prefer discovered tokens.**

### Spacing (8px base)

| Token         | Value | Usage            |
| ------------- | ----- | ---------------- |
| `spacing-xs`  | 4px   | Tight inline     |
| `spacing-sm`  | 8px   | Related elements |
| `spacing-md`  | 16px  | Default padding  |
| `spacing-lg`  | 24px  | Section spacing  |
| `spacing-xl`  | 32px  | Major sections   |
| `spacing-2xl` | 48px  | Page-level       |

### Typography scale

| Level   | Size    | Weight |
| ------- | ------- | ------ |
| Display | 48–64px | 700    |
| H1      | 32–40px | 700    |
| H2      | 24–28px | 600    |
| H3      | 20–22px | 600    |
| Body    | 16px    | 400    |
| Small   | 14px    | 400    |
| Caption | 12px    | 400    |

### Semantic colors

| Role    | Example       |
| ------- | ------------- |
| Primary | Brand-defined |
| Success | #22C55E range |
| Warning | #F59E0B range |
| Error   | #EF4444 range |

### Border radius

| Token            | Value  | Usage                  |
| ---------------- | ------ | ---------------------- |
| `radius-sm`      | 4px    | Inputs, tags           |
| `radius-md`      | 8px    | Cards                  |
| `radius-lg`      | 16px   | Panels                 |
| `radius-full`    | 9999px | Pills, avatars         |
| `radius-overlay` | 20px   | Overlays, glass panels |

---
