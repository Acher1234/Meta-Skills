# Google Forms — `gws forms`

API `forms` `v1` · 10 methods in 3 resources · 0 helpers · Discovery revision `20261206`

Create forms, edit questions (via `forms batchUpdate`) and read responses.

Syntax, flags, auth and safety rules: [shared](../shared.md).

## Common tasks

Create a form:

```bash
gws forms forms create --json '{"info": {"title": "Feedback"}}'
```

Read a form:

```bash
gws forms forms get --params '{"formId": "FORM_ID"}'
```

Add a question:

```bash
gws forms forms batchUpdate --params '{"formId": "FORM_ID"}' --json '{"requests": [{"createItem": {"item": {"title": "Rating", "questionItem": {"question": {"scaleQuestion": {"low": 1, "high": 5}}}}, "location": {"index": 0}}}]}'
```

List responses:

```bash
gws forms forms responses list --params '{"formId": "FORM_ID"}'
```

## Good to know

- `forms create` only accepts `info.title`; add questions afterwards with `batchUpdate`.

## API resources

Every method of the API, one file per resource (params, body, scopes, example).

| Command prefix | Methods | Doc |
|---|---|---|
| `gws forms forms` | `batchUpdate`, `create`, `get`, `setPublishSettings` | [api/forms.md](api/forms.md) |
| `gws forms forms responses` | `get`, `list` | [api/forms.responses.md](api/forms.responses.md) |
| `gws forms forms watches` | `create`, `delete`, `list`, `renew` | [api/forms.watches.md](api/forms.watches.md) |

## Inspect from the CLI

```bash
gws forms --help                 # resources + helpers
gws forms <resource> --help      # methods of a resource
gws schema forms.forms.batchUpdate   # params + body schema of one method
```
