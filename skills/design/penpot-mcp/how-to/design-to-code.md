# How to turn a Penpot design into code

Mapping, layout, assets and sync: [design-to-code-sync.md](design-to-code-sync.md).

## 1. Page/Screen to HTML+CSS

Use when: generating a semantic, implementation-ready HTML/CSS output from a Penpot frame.

### Full-page extraction prompt

```text
ROLE: Senior Frontend Engineer. Expert in semantic HTML5 and CSS custom properties.
You do not invent values not present in the Penpot file.

TASK: Generate production-ready HTML + CSS for the frame named [FrameName].

RULES:
- HTML: semantic elements only (section, nav, header, main, article, button, input, label...)
- CSS: custom properties only — map Penpot tokens to CSS variables
  Format: --color-text-primary: [penpot token value]
- NO magic numbers — every value must trace to a token
- NO invented breakpoints — only use breakpoints visible in the design
- Spacing: derive from 8px grid, use CSS gap/padding (no margin hacks)
- Icons: placeholder SVGs with aria-label
- Accessibility: ARIA roles, alt text, focus states

OUTPUT STRUCTURE:
1. HTML (index.html) — semantic, minimal, no inline styles
2. CSS (styles.css) — variables block at top, then component styles
3. Notes — what's missing, what needs real assets, open questions
```

### Prompt for a specific component

```text
"Export the [ComponentName] component to React.

Framework: React (functional component with hooks)
Styling: [Tailwind CSS | CSS Modules | styled-components] — specify which

Rules:
- Props interface from layer structure (variant names → prop types)
- Token → CSS variable mapping in comments
- No hardcoded colors/sizes/spacing
- WCAG AA compliant
- Storybook-ready: export default story at bottom

Do not invent interactive behavior not shown in the design."
```

---

## 2. Design to React Component

### Discovery first

```text
"Inspect the [ComponentName] component on this page.
List:
1. All visual states (variants)
2. Content areas (text, images, icons)
3. Interactive zones (buttons, links, inputs)
4. Token values used for each property
5. Layout type (flex direction, gap, padding)

I will use this to write the component spec."
```

### Component generation

```text
COMPONENT SPEC:
Name: [ComponentName]
States: [list from discovery]
Props: [derived from states and content areas]
Tokens: [paste token list from discovery]

TASK: Generate a TypeScript React functional component.

interface [ComponentName]Props {
  // derive from states and content areas
}

Rules:
- CSS custom properties for all design tokens (no Tailwind magic strings)
- Prop names match design layer names (camelCase)
- No useEffect unless interaction requires it
- Accessible: keyboard nav, focus ring, aria attributes
- No external dependencies beyond React
```

### Generating a full component library

```text
"List all components on this page in a dependency-ordered list
(primitives first, composites last).

For each component output:
{
  name: string,
  variants: string[],
  dependencies: string[],   // other components it uses
  tokens: { property: tokenPath }[],
  estimatedComplexity: 'simple' | 'medium' | 'complex'
}

I will use this to plan the implementation order."
```

---

## 3. Token Extraction for Code

Use when: setting up a design token pipeline (Style Dictionary, Theo, vanilla CSS variables).

### Extract full token set

```text
GLOBAL RULESET - SOURCE: Penpot direct bridge - NO_GUESSING - OUTPUT: JSON only, no prose

TASK: Extract all design tokens from this file.

OUTPUT FORMAT (JSON, no comments):
{
  "color": {
    "base": { "neutral": { "100": "#hex", "200": "#hex" } },
    "semantic": { "bg": { "default": "{color.base.neutral.100}" } },
    "component": { "button": { "primary": { "bg": "{color.semantic.bg.brand}" } } }
  },
  "spacing": { "xs": 4, "sm": 8, "md": 16, "lg": 24, "xl": 32 },
  "typography": {
    "scale": {
      "xs": { "size": 12, "lineHeight": 1.5, "weight": 400 },
      "sm": { "size": 14, "lineHeight": 1.5, "weight": 400 }
    }
  },
  "radius": { "sm": 4, "md": 8, "lg": 16, "full": 9999 },
  "shadow": { "sm": "0 1px 2px ...", "md": "..." }
}

SIZE CONSTRAINT: JSON only, concise, no explanations
```

### CSS custom properties output

```text
"Convert the extracted tokens to CSS custom properties.

FORMAT:
:root {
  /* Color - Base */
  --color-base-neutral-100: #hex;

  /* Color - Semantic */
  --color-bg-default: var(--color-base-neutral-100);

  /* Spacing */
  --spacing-xs: 4px;
  --spacing-sm: 8px;

  /* Typography */
  --type-scale-sm-size: 14px;
  --type-scale-sm-line-height: 1.5;
}

Rules:
- Kebab-case, mirroring token path hierarchy
- Semantic tokens reference base tokens via var()
- Group with CSS comments
- No hardcoded values in semantic tier"
```

### Style Dictionary config generation

```text
"Generate a Style Dictionary configuration for this token set.

Output:
1. tokens.json — raw token values (Tier 1 and Tier 2)
2. config.json — Style Dictionary config with:
   - CSS custom properties platform
   - SCSS variables platform
   - JSON flat platform
3. README.md — brief setup instructions (max 20 lines)"
```

---
