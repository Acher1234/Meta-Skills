# How to map components, extract layout and assets, and keep design and code in sync

Generating code first: [design-to-code.md](design-to-code.md).

## 4. Component-to-Code Mapping

Use when: creating a living mapping document between design components and code implementation.

### Generate mapping table

```text
"List all components in this file and generate a component mapping document.

For each component output:
{
  penpotName: "button/primary/default",
  codeComponent: "Button",
  codeFile: "src/components/Button/Button.tsx",
  penpotVariants: ["default", "hover", "active", "disabled"],
  codeProps: { variant: "primary|secondary", state: "default|disabled|loading" },
  tokenMapping: { background: "--color-button-primary-bg", ... },
  notes: "..."
}

Output as JSON array. No prose."
```

### Sync documentation prompt

```text
"For the [FrameName] screen, generate a handoff specification.

SECTIONS:
1. LAYOUT — grid columns, breakpoints, spacing units
2. COMPONENTS USED — list with Penpot path + code component name
3. TOKENS — all token references on this page (property → token path → value)
4. ASSETS — list of images/icons with suggested file names
5. OPEN QUESTIONS — anything ambiguous or missing in the design

FORMAT: Markdown. Max 200 lines total."
```

---

## 5. Layout Extraction

Use when: implementing responsive layout from a Penpot design.

### Extract layout structure

```text
"Analyze the layout of [FrameName].

For each container, describe:
- Element: [layer path]
- Layout type: flex | grid | none
- Direction: row | column
- Gap: [value → token]
- Padding: [top right bottom left → tokens]
- Alignment: justify-content, align-items
- Sizing: fixed | fill | hug

Output as a nested JSON structure mirroring the layer hierarchy.
Max depth: 4 levels."
```

### Responsive behavior extraction

```text
"This file has [N] breakpoints. For the [ComponentName] component:

1. List the breakpoint frames (names and widths)
2. For each breakpoint, describe what changes:
   - Layout direction changes
   - Column count changes
   - Hidden elements
   - Size changes
3. Output as a breakpoint map:

{
  mobile: { width: 375, changes: [...] },
  tablet: { width: 768, changes: [...] },
  desktop: { width: 1440, changes: [...] }
}"
```

---

## 6. Asset Export Pipeline

Use when: extracting icons, images, and other assets from a Penpot design.

### Icon audit and export

```text
"Find all icon shapes on this page (typically: small SVG shapes, <32px, in an 'icons' group).

For each icon:
- Layer name → proposed file name (kebab-case)
- Dimensions
- Color (token or hard-coded hex)
- Used in: [list components that reference this icon]

Output as JSON. Do not export yet — list first."
```

### Export command

```text
"Export the following icons as SVG using `export`:
[list from audit]

Naming convention: [kebab-case layer name].svg
Target: If the bridge runs locally, export to [path]; otherwise describe each SVG structure."
```

### Image asset inventory

```text
"List all raster images on this page.
For each: layer name, dimensions, placeholder vs real asset, suggested file name.
Flag any images that appear duplicated (same visual but different layers)."
```

---

## 7. Design-Code Sync Check

Use when: verifying that implemented code matches the current design.

### Design → Code drift check

```text
"I will paste the current CSS for [ComponentName].
Check it against the Penpot design.

CSS TO CHECK:
[paste CSS]

For each discrepancy, output:
{
  property: "background-color",
  designValue: "token: color.button.primary.bg → #3451B2",
  codeValue: "#2940A0",
  severity: "high | medium | low",
  fix: "update --color-button-primary-bg to #3451B2"
}

Do not suggest code fixes for intentional overrides — only flag unintentional drift."
```

### Token usage audit

```text
"Check whether the code is using the correct CSS variable names.
Token map (design → CSS variable):
  color.text.primary → --color-text-primary
  spacing.md → --spacing-md
  [... paste full map]

Analyze the pasted CSS and flag any:
- Raw hex values that should be a CSS variable
- Hardcoded spacing values
- Incorrect variable names (typos or old names)"
```
