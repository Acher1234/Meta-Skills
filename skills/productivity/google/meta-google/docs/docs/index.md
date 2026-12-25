# Google Docs — `gws docs`

API `docs` `v1` · 3 methods in 1 resources · 1 helpers · Discovery revision `20261207`

Read a document's structure and edit it. All edits (insert text, styles, tables, images) go through `documents batchUpdate`; `+write` covers plain append.

Syntax, flags, auth and safety rules: [shared](../shared.md).

## Common tasks

Read a document:

```bash
gws docs documents get --params '{"documentId": "DOC_ID"}'
```

Create a document:

```bash
gws docs documents create --json '{"title": "Meeting notes"}'
```

Append text:

```bash
gws docs +write --document DOC_ID --text 'New paragraph'
```

Insert text at a position:

```bash
gws docs documents batchUpdate --params '{"documentId": "DOC_ID"}' --json '{"requests": [{"insertText": {"location": {"index": 1}, "text": "Title\n"}}]}'
```

## Good to know

- Plain-text export of a Doc: `gws drive files export` with `mimeType` `text/plain`.

## Helpers (`+` commands)

Hand-written shortcuts, prefixed with `+`.

| Command | Write | What it does | Doc |
|---|---|---|---|
| `gws docs +write` | ⚠️ | Append text to a document. | [helpers/write.md](helpers/write.md) |

## API resources

Every method of the API, one file per resource (params, body, scopes, example).

| Command prefix | Methods | Doc |
|---|---|---|
| `gws docs documents` | `batchUpdate`, `create`, `get` | [api/documents.md](api/documents.md) |

## Inspect from the CLI

```bash
gws docs --help                 # resources + helpers
gws docs <resource> --help      # methods of a resource
gws schema docs.documents.batchUpdate   # params + body schema of one method
```
