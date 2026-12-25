# Google Keep — `gws keep`

API `keep` `v1` · 7 methods in 3 resources · 0 helpers · Discovery revision `20261216`

Notes (text or checklist), attachments and note sharing. Workspace (business) accounts only.

Syntax, flags, auth and safety rules: [shared](../shared.md).

## Common tasks

List notes:

```bash
gws keep notes list
```

Create a note:

```bash
gws keep notes create --json '{"title": "Ideas", "body": {"text": {"text": "First idea"}}}'
```

Read a note:

```bash
gws keep notes get --params '{"name": "notes/NOTE_ID"}'
```

## API resources

Every method of the API, one file per resource (params, body, scopes, example).

| Command prefix | Methods | Doc |
|---|---|---|
| `gws keep media` | `download` | [api/media.md](api/media.md) |
| `gws keep notes` | `create`, `delete`, `get`, `list` | [api/notes.md](api/notes.md) |
| `gws keep notes permissions` | `batchCreate`, `batchDelete` | [api/notes.permissions.md](api/notes.permissions.md) |

## Inspect from the CLI

```bash
gws keep --help                 # resources + helpers
gws keep <resource> --help      # methods of a resource
gws schema keep.media.download   # params + body schema of one method
```
