// Design-system helpers for the Penpot Plugin API (verified on Penpot 2.19).
// Prepend to every build script, then run the result:
//   cat scripts/ds-helpers.js my-step.js > /tmp/run.js
//   python scripts/cli.py execute --file /tmp/run.js
// Every helper binds values to TOKENS (never raw hex/px) so themes and edits propagate.

const LIB = penpot.library.local;
const RADIUS = ["borderRadiusTopLeft", "borderRadiusTopRight", "borderRadiusBottomRight", "borderRadiusBottomLeft"];

// Token lookup: last active set wins (same rule Penpot uses).
function TOK(name) {
  for (const s of LIB.tokens.sets.slice().reverse()) {
    if (!s.active) continue;
    const t = s.tokens.find((t) => t.name === name);
    if (t) return t;
  }
  throw new Error("token not found: " + name);
}
const paint = (shape, token, prop = "fill") => { shape.applyToken(TOK(token), [prop]); return shape; };
function stroke(shape, token) {
  shape.strokes = [{ strokeColor: "#000000", strokeOpacity: 1, strokeStyle: "solid", strokeWidth: 1, strokeAlignment: "inner" }];
  return paint(shape, token, "strokeColor");
}

function text(content, { size = "font.size.md", weight = "400", color = "color.text.primary", parent, w } = {}) {
  const t = penpot.createText(content);
  t.fontFamily = "Work Sans"; t.fontWeight = weight;
  t.applyToken(TOK(size), ["fontSize"]);
  paint(t, color);
  t.growType = w ? "auto-height" : "auto-width";
  if (w) t.resize(w, t.height || 20);
  if (parent) parent.appendChild(t);
  return t;
}

function board(name, { w = 100, h = 100, fill = null, radius = null, parent } = {}) {
  const b = penpot.createBoard(); b.name = name; b.resize(w, h); b.fills = [];
  if (fill) paint(b, fill);
  if (radius) b.applyToken(TOK(radius), RADIUS);
  if (parent) parent.appendChild(b);
  return b;
}

// pad: token or [vertical, horizontal]; hug=true makes the board fit its content.
function flex(b, { dir = "row", gap = null, pad = null, align = "center", justify = "start", hug = true } = {}) {
  const f = b.addFlexLayout(); f.dir = dir; f.alignItems = align; f.justifyContent = justify;
  if (gap) b.applyToken(TOK(gap), ["rowGap", "columnGap"]);
  if (pad) {
    const [v, h] = Array.isArray(pad) ? pad : [pad, pad];
    b.applyToken(TOK(v), ["paddingTop", "paddingBottom"]);
    b.applyToken(TOK(h), ["paddingLeft", "paddingRight"]);
  }
  if (hug) { f.horizontalSizing = "auto"; f.verticalSizing = "auto"; }
  return f;
}
const fillW = (s) => { s.layoutChild.horizontalSizing = "fill"; return s; };
const place = (s, x, y) => { s.x = x; s.y = y; return s; }; // top-level shapes only

function svg(name, markup, parent) { const g = penpot.createShapeFromSvg(markup); g.name = name; if (parent) parent.appendChild(g); return g; }

// Icon component: 24x24 board, glyph scales with the instance, color bound to a token.
function makeIcon(name, pathD, color, x, y) {
  const b = board("Icon/" + name, { w: 24, h: 24 }); place(b, x, y);
  const g = svg("glyph", `<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24"><path d="${pathD}" fill="#000"/></svg>`, b);
  penpotUtils.setParentXY(g, 0, 0);
  penpotUtils.findShapes((s) => s.id !== b.id, b).forEach((s) => { s.constraintsHorizontal = "scale"; s.constraintsVertical = "scale"; });
  penpotUtils.findShapes((s) => s.type === "path", g).forEach((p) => paint(p, color));
  const c = LIB.createComponent([b]); c.path = "Icon"; c.name = name;
  return c;
}
// resize() does not apply constraints: resize the glyph group too.
function iconSize(instance, px) {
  instance.resize(px, px);
  const g = instance.children[0]; g.resize(px, px); penpotUtils.setParentXY(g, 0, 0);
  return instance;
}

const comp = (name) => LIB.components.find((c) => c.name === name);
// New copy of a component; iconColor re-binds the icon paths of THIS copy only (override).
function inst(name, parent, { iconColor } = {}) {
  const c = comp(name); if (!c) throw new Error("component not found: " + name);
  const i = c.instance(); if (parent) parent.appendChild(i);
  if (iconColor) penpotUtils.findShapes((s) => s.type === "path", i).forEach((p) => paint(p, iconColor));
  return i;
}
const child = (root, name) => penpotUtils.findShape((s) => s.name === name, root);
function setText(root, name, value) {
  const t = child(root, name); if (!t) throw new Error("no child " + name);
  t.characters = value; return t;
}

// Variants: build N mains side by side (distinct x), createComponent each, then
//   const vc = penpot.createVariantFromComponents(mains); vc.name = "Button";
//   setVariants(vc, ["Type", "State"], [["Primary","Default"], ["Primary","Disabled"], ...]);
// Rows are matched to mains in left-to-right order.
function setVariants(vc, props, rows) {
  const v = vc.variants;
  v.renameProperty(0, props[0]);
  for (let i = 1; i < props.length; i++) { v.addProperty(); v.renameProperty(i, props[i]); }
  const comps = v.variantComponents().map((c) => ({ c, m: c.mainInstance() }));
  comps.sort((a, b) => (a.m.x - b.m.x) || (a.m.y - b.m.y));
  comps.forEach(({ c }, i) => rows[i].forEach((val, pos) => c.setVariantProperty(pos, val)));
  return v.variantComponents().map((c) => c.name + " " + JSON.stringify(c.variantProps));
}
// Lay the variants of a container in a row and shrink the container around them.
function packVariants(vc, gap = 24, pad = 24) {
  let x = pad, h = 0;
  vc.children.slice().reverse().forEach((c) => { penpotUtils.setParentXY(c, x, pad); x += c.width + gap; h = Math.max(h, c.height); });
  vc.resize(x - gap + pad, h + 2 * pad);
}

// Gradient placeholder for images. fillOpacity is REQUIRED or the fill is silently dropped.
const grad = (a, b) => [{ fillOpacity: 1, fillColorGradient: { type: "linear", startX: 0, startY: 0, endX: 1, endY: 1, width: 1,
  stops: [{ color: a, offset: 0, opacity: 1 }, { color: b, offset: 1, opacity: 1 }] } }];

// Text sizes resolve AFTER the call returns, so flex parents keep stale positions.
// Run relayout() in a SEPARATE, later execute call once texts and overrides are set.
function relayout() {
  penpotUtils.findShapes((s) => s.type === "board" && s.flex).forEach((b) => {
    const d = b.flex.dir; b.flex.dir = d === "row" ? "column" : "row"; b.flex.dir = d;
  });
}
