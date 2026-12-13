# How to avoid silent Plugin API failures

Verified on Penpot 2.19. Most of these fail SILENTLY: the call succeeds, nothing changes.
Read this before writing any `execute` code. API reference: the `api-*.md` files (index in `SKILL.md`).

## API surface

- `data/api_types.yml` and npm `@penpot/plugin-types` latest ≠ the server: check with `typeof`.
- `penpotUtils.tokenOverview / findTokenByName / createVariantContainer` do not exist in the
  bundled plugin: use `TOK` and `setVariants` from `scripts/ds-helpers.js`.

## Shapes and layout

- Z-order is inverted: `children[0]` / `insertChild(0)` = FRONT. Text appended last can hide
  behind a card: insert text at 0, cards at `children.length`.
- Children of a board use absolute coordinates: `penpotUtils.setParentXY`.
- `fontSize` is a string (`"34"`); `createText()` starts at 1×1.
- Token application and text measuring are async: read sizes / `shape.tokens` in a LATER call.
- Flex parents keep stale positions after async text sizing (cut text, overlaps):
  `relayout()` in a later call.
- `/` in a layer name is a path (`tab / active`): avoid it in child names.

## Tokens

- `addSet()` creates an INACTIVE set unless `{active: true}` or added to a theme.
- `color.brand` + `color.brand.pressed` collide: the second is dropped. Use `color.brandPressed`.
- `applyToken(t, ["borderRadius"])` is ignored: apply the 4 `borderRadius*` corner props.
- A gradient fill without `fillOpacity: 1` is dropped.

## Components

- `instance.resize()` ignores constraints: resize the glyph group too (`iconSize`).
- `switchVariant()` REPLACES the copy: re-find it in a later call before overriding.

## Export

- A variant container export loses its text; a group export gives `http error`: export boards.
- Wait ~5 s after `openPage` or a theme switch before exporting.
- `export` writes to an absolute path and never overwrites without `--force`.

## More API gotchas (upstream reference)

| Property / Behaviour                        | Status                    | Correct Approach                                   |
| ------------------------------------------- | ------------------------- | -------------------------------------------------- |
| `shape.width` / `shape.height`              | ❌ READ-ONLY              | `shape.resize(w, h)`                               |
| `shape.parentX` / `shape.parentY`           | ❌ READ-ONLY              | `penpotUtils.setParentXY(shape, x, y)`             |
| `shape.x` / `shape.y` for parented shapes   | ❌ READ-ONLY              | `penpotUtils.setParentXY(shape, x, y)`             |
| `shape.x` / `shape.y` for root-level shapes | ✅ Works                  | Direct assignment OK for top-level boards          |
| Z-ordering via `appendChild`                | ❌ Ignores order          | `insertChild(index, shape)`                        |
| `penpot.createText(...)`                    | ⚠️ Nullable               | Check result before resize/style calls             |
| Text clips after `resize()`                 | ⚠️ Reset required         | Set `growType` after every `text.resize()`         |
| Flex children order                         | ⚠️ Reversed               | For column: last inserted = visually top           |
| Page switch + write in same call        | ❌ Writes to wrong page (≤ 2.16.x only) | Two calls: switch page, then write — fixed in Penpot 2.17.0 ([#10078](https://github.com/penpot/penpot/issues/10078)); two-call pattern still a safe defensive habit |
| Large batch writes                          | ⚠️ Silent timeout/partial | Max ~10 ops per call; verify after                 |
| `export` HTTP error                   | ⚠️ Unreliable             | Verify structurally; don't rely on export          |
| Library `fontSize`                          | ⚠️ Must be string         | `"16"` not `16` for library typographies           |
| Shadow `color` field                        | ⚠️ Color object           | `{ color: '#hex', opacity: 0.15 }` not `{r,g,b,a}` |
| `LibraryColor.color`                        | ⚠️ Different from fill    | `color.color = '#hex'` not `color.fillColor`       |
| `applyToken(t, ["borderRadius"])`          | ❌ Silently ignored        | 4 corners: `borderRadiusTopLeft` … `BottomLeft`    |
| Gradient fill without `fillOpacity`         | ❌ Silently dropped        | Always set `fillOpacity: 1` on the fill object     |
| Token `a.b` + token `a.b.c` in one set      | ❌ Second one dropped      | A name cannot also be a group: `a.bStrong`         |
| `switchVariant()` on a copy                 | ⚠️ Copy is replaced       | Re-find it in a later call before overriding text  |
| `resize()` on an icon instance              | ⚠️ Children not scaled    | Also `resize()` the glyph group (`iconSize`)       |

### Flex children reversal

```javascript
// Column: LAST inserted = visually TOP
container.insertChild(0, footer); // bottom
container.insertChild(1, content); // middle
container.insertChild(2, header); // top ← counter-intuitive
```

### Waiting for layout instead of sleeping (Penpot ≥ 2.17)

The `execute` command supports top-level `await`. After flex/grid or component changes, prefer
`await board.waitForLayoutUpdate()` over a fixed `setTimeout` sleep before reading geometry.
It exists since 2.17.0 (#10136); since 2.18.0 it also waits for component sync (#10927).
`Stroke.strokeImage` (image strokes) exists since 2.18.0.

### Text resize + growType (always pair)

```javascript
const label = penpot.createText("Button Label");
if (!label) return { error: "Text creation failed" };

label.resize(120, 0);
label.growType = "auto-height"; // MUST follow every resize
label.fontSize = "14"; // string
label.fontWeight = "500"; // string
```

### Batch size discipline

```javascript
for (let i = 0; i < shapes.length; i += 5) {
  const batch = shapes.slice(i, i + 5);
  // process batch
  // return partial results so caller can verify before continuing
}
```

---
