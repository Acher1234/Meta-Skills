# How to avoid silent Plugin API failures

Verified on Penpot 2.19. Most of these fail SILENTLY: the call succeeds, nothing changes.
Read this before writing any `execute` code. API reference: [write-plugin-code.md](write-plugin-code.md).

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
