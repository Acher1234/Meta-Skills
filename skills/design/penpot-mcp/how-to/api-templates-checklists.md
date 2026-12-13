# How to use platform layout templates and component checklists

Part of the Plugin API reference (index in `SKILL.md`). Silent failures: [avoid-pitfalls.md](avoid-pitfalls.md).

## 16. Platform Layout Templates

### Mobile (375×812)

```text
┌─────────────────────────────┐
│ Status Bar          (44px)  │
├─────────────────────────────┤
│ Header / Nav        (56px)  │
├─────────────────────────────┤
│ Content (scrollable) 16px H │
├─────────────────────────────┤
│ Bottom Nav / CTA    (84px)  │
└─────────────────────────────┘
```

### Tablet (768×1024)

- Content max-width: 680px centered; side margins: 44px
- Common layout: 2-column grid or navigation rail + content
- Overlay max-width: ~50% of screen

### Desktop Dashboard (1440×900)

```text
┌──────┬──────────────────────────────────┐
│Sidebar│ Header                  (64px)  │
│ 240px ├──────────────────────────────────┤
│       │ Content Grid (4-col, gap 24px)   │
└──────┴──────────────────────────────────┘
```

### Create platform boards

```javascript
const platforms = [
  { name: "Mobile", w: 375, h: 812 },
  { name: "Tablet", w: 768, h: 1024 },
  { name: "Desktop", w: 1440, h: 900 },
];
let x = 0;
platforms.forEach(({ name, w, h }) => {
  const b = penpot.createBoard();
  b.name = name;
  b.resize(w, h);
  b.x = x;
  b.y = 0;
  x += w + 100;
});
```

---

## 18. Component Checklists

### Buttons

- [ ] Min touch target 44×44px (iOS) / 48×48dp (Android)
- [ ] States: default, hover, active, disabled, loading
- [ ] WCAG AA contrast (3:1 large, 4.5:1 small text)
- [ ] Consistent border-radius

### Form inputs

- [ ] Label above input (never placeholder-only)
- [ ] States: default, focus, error, disabled
- [ ] Error adjacent to field; min height 44px

### Navigation

- [ ] Active state indicated; max 7±2 items
- [ ] Touch targets 48px minimum on mobile

### Cards

- [ ] Clear hierarchy; hover/focus if interactive; empty state defined

### Prototype checklist

- [ ] Flow entry boards named `/flows/*` and defined (API or Prototype panel)
- [ ] All click targets have interactions
- [ ] No broken interaction destinations
- [ ] Overlay boards prefixed `overlay/`
- [ ] Animation durations match content weight (100/200/300ms)

### Pre-handoff review

- [ ] Visual hierarchy unambiguous
- [ ] All spacing from token scale
- [ ] Body text ≥16px; all text WCAG AA contrast
- [ ] Loading / empty / error states designed
- [ ] All layers semantically named
- [ ] No hard-coded colors or spacing
- [ ] Interactions wired and verified
