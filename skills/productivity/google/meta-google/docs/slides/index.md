# Google Slides — `gws slides`

API `slides` `v1` · 5 methods in 2 resources · 0 helpers · Discovery revision `20261217`

Presentations, pages (slides) and their elements. Like Docs, every edit is a `presentations batchUpdate` request.

Syntax, flags, auth and safety rules: [shared](../shared.md).

## Common tasks

Read a presentation:

```bash
gws slides presentations get --params '{"presentationId": "PRES_ID"}'
```

Create a presentation:

```bash
gws slides presentations create --json '{"title": "Quarterly review"}'
```

Add a slide:

```bash
gws slides presentations batchUpdate --params '{"presentationId": "PRES_ID"}' --json '{"requests": [{"createSlide": {"slideLayoutReference": {"predefinedLayout": "TITLE_AND_BODY"}}}]}'
```

Slide thumbnail:

```bash
gws slides presentations pages getThumbnail --params '{"presentationId": "PRES_ID", "pageObjectId": "PAGE_ID"}'
```

## API resources

Every method of the API, one file per resource (params, body, scopes, example).

| Command prefix | Methods | Doc |
|---|---|---|
| `gws slides presentations` | `batchUpdate`, `create`, `get` | [api/presentations.md](api/presentations.md) |
| `gws slides presentations pages` | `get`, `getThumbnail` | [api/presentations.pages.md](api/presentations.pages.md) |

## Inspect from the CLI

```bash
gws slides --help                 # resources + helpers
gws slides <resource> --help      # methods of a resource
gws schema slides.presentations.batchUpdate   # params + body schema of one method
```
