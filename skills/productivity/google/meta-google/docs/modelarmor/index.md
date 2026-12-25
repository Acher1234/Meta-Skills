# Model Armor — `gws modelarmor`

Google Cloud Model Armor: screen prompts and model responses (prompt injection, PII, harmful content) through a template. Also usable on any gws call with `--sanitize TEMPLATE`.

Syntax, flags, auth and safety rules: [shared](../shared.md).

## Common tasks

Create a template:

```bash
gws modelarmor +create-template --project PROJECT_ID --location us-central1 --template-id my-tmpl --preset jailbreak
```

Sanitize a prompt:

```bash
gws modelarmor +sanitize-prompt --template projects/PROJECT_ID/locations/us-central1/templates/my-tmpl --text 'user input'
```

Sanitize a response:

```bash
gws modelarmor +sanitize-response --template projects/PROJECT_ID/locations/us-central1/templates/my-tmpl --text 'model output'
```

## Good to know

- Needs the `cloud-platform` scope and a Cloud project with the Model Armor API enabled.
- gws exposes only the helpers for this service (no raw `projects locations templates …` methods).

## Helpers (`+` commands)

Hand-written shortcuts, prefixed with `+`.

| Command | Write | What it does | Doc |
|---|---|---|---|
| `gws modelarmor +create-template` | ⚠️ | Create a new Model Armor template. | [helpers/create-template.md](helpers/create-template.md) |
| `gws modelarmor +sanitize-prompt` |  | Sanitize a user prompt through a Model Armor template. | [helpers/sanitize-prompt.md](helpers/sanitize-prompt.md) |
| `gws modelarmor +sanitize-response` |  | Sanitize a model response through a Model Armor template. | [helpers/sanitize-response.md](helpers/sanitize-response.md) |

## Inspect from the CLI

```bash
gws modelarmor --help                 # resources + helpers
gws modelarmor <resource> --help      # methods of a resource
```
