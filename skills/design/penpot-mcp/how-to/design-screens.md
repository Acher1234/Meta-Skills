# How to design screens with a design system

Verified on Penpot 2.19 by rebuilding two well-known product patterns (a marketplace website and
a messenger mobile app) with the code in [`scripts/ds-helpers.js`](../scripts/ds-helpers.js). Copy the **patterns**
(layout, component anatomy), never a brand's logo, name, photos or exact assets.

## The rule: define once, reuse everywhere

| Never | Always |
|---|---|
| Raw hex on a shape (`fills = [{fillColor:"#F43F5E"}]`) | `shape.applyToken(TOK("color.brand"), ["fill"])` |
| Raw px for gaps / paddings / radius | `space.*`, `radius.*` tokens |
| Redraw a logo, icon, button, card per screen | `comp("Logo").instance()` and override only what differs |
| A second "Button dark" component | A **variant** (`Type`, `State`, `Direction`…) or a **theme** |
| Change 40 cards one by one | Edit the main component once; every copy follows |

A screen is **only instances** + layout boards. If a screen needs something new, make it a
component first, then use it.

## Run the helpers

Prepend the helpers to each step script, run one step per `execute`:

```bash
cat scripts/ds-helpers.js step.js > /tmp/run.js
python scripts/cli.py execute --file /tmp/run.js
```

Helpers: `TOK`, `text`, `board`, `flex`, `inst`, `child`, `setText`, `makeIcon`, `iconSize`,
`setVariants`, `packVariants`, `grad`, `relayout`.

## Build order (each step in its own `execute` call or two)

1. **Tokens** — 3 tiers (code: `scripts/ds-helpers.js` + the token example in
   [api-tokens-typography.md](api-tokens-typography.md)):
   - `core` set: palette (`palette.rose.500`), scales (`space.xs…2xl`, `radius.sm…pill`,
     `font.size.xs…xl`, `font.family.base`).
   - `mode/light` + `mode/dark` sets: **same semantic names**, different references
     (`color.bg.page = {palette.gray.0}` / `{palette.gray.950}`).
   - Themes `Mode/Light` = core + light, `Mode/Dark` = core + dark. Only one theme of a group is active.
2. **Library colors + typographies** mirroring the semantic tokens (so they show in Assets).
3. **Logo** — one component (mark + wordmark), painted with `color.brand`.
4. **Icons** — `makeIcon(name, pathD, "color.icon", x, y)`: 24×24, glyph scales, color is a token.
5. **Atoms** with variants: Button (`Type × State`), Chip (`State`), Avatar (`Size`), Badge.
6. **Molecules** built from atom instances: SearchBar, ListingCard, ChatListItem, MessageBubble,
   Navbar/AppBar, ChatHeader, Composer, TabItem/TabBar.
7. **Screens** on a separate `Screens` page: flex boards + instances + overrides.
8. `relayout()` in a separate call, then screenshot/export and check light **and** dark.

Put components on a `Components` page, one row per level, variant containers packed with
`packVariants(vc)`. Name with paths: `Icon/Heart`, `Button`, `Avatar`.

## Component catalog by product type

| Product | Must-have components (variants) |
|---|---|
| Any | Logo, Icon/* set, Button (Type: Primary/Secondary/Ghost × State: Default/Disabled), Badge, Avatar (Size), Divider |
| Website / marketplace | Navbar, SearchBar (segments + round CTA), Chip/Filter (Default/Selected), Card (media + title row + rating + meta + price), Footer, Modal |
| Mobile app | AppBar, SearchField, FilterChip, ListItem (Unread/Read), Bubble (In/Out), Header (back + avatar + actions), Composer, TabItem (Active On/Off) + TabBar |
| Dashboard / SaaS | Sidebar item (Active), Stat tile, Table row, Input (Default/Focus/Error), Toast |

## Reuse patterns (verified code)

```javascript
// Copy + text overrides (children are found by layer name: name them when building)
const c = inst("ListingCard", grid);
setText(c, "title", "Kyoto, Japan"); setText(c, "price", "€145 night");
child(c, "media").fills = grad("#FCA5A5", "#C4B5FD");      // per-copy image placeholder

// Variant switch: the copy is REPLACED, so do overrides in a LATER call (re-find by name/order)
item.switchVariant(0, "Read");

// Instance swap: same TabItem, different icon
child(tab, "indicator").children[0].swapComponent(comp("Status"));

// Nested component in a component: the Navbar contains a Logo instance, the Card a Heart
// instance; editing the Logo main updates every Navbar on every screen.

// Theme switch = dark mode for the whole file, zero screen edits
LIB.tokens.themes.find((t) => t.name === "Dark").active = true;
```

Overrides that are **not** tokens (per-person avatar color, photo gradient) are fine: they are
content, not style. Anything that is style must stay a token.

## Pitfalls

Read [avoid-pitfalls.md](avoid-pitfalls.md) before writing code.

## Checklist before calling a design done

- [ ] No raw hex / px on screens (inspect `shape.tokens` on a few layers).
- [ ] Every repeated element is an instance of one main component.
- [ ] Variants instead of duplicated components; instance swap for icons.
- [ ] Logo is one component used everywhere.
- [ ] Light and Dark themes both exported and visually checked.
