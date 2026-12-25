# Google Drive — `gws drive`

API `drive` `v3` · 64 methods in 14 resources · 1 helpers · Discovery revision `20261215`

Files, folders, shared drives, permissions (sharing), comments, revisions and change feeds. Folders are files with `mimeType` `application/vnd.google-apps.folder`.

Syntax, flags, auth and safety rules: [shared](../shared.md).

## Common tasks

Search files:

```bash
gws drive files list --params '{"q": "name contains '\''report'\'' and trashed = false", "pageSize": 10, "fields": "files(id,name,mimeType,webViewLink)"}'
```

File metadata:

```bash
gws drive files get --params '{"fileId": "FILE_ID", "fields": "id,name,mimeType,size,webViewLink,parents"}'
```

Upload a file:

```bash
gws drive +upload ./report.pdf --parent FOLDER_ID
```

Download a binary file:

```bash
gws drive files get --params '{"fileId": "FILE_ID", "alt": "media"}' -o ./file.pdf
```

Export a Google Doc to PDF:

```bash
gws drive files export --params '{"fileId": "FILE_ID", "mimeType": "application/pdf"}' -o ./doc.pdf
```

Create a folder:

```bash
gws drive files create --json '{"name": "Reports", "mimeType": "application/vnd.google-apps.folder", "parents": ["PARENT_ID"]}'
```

Share with someone:

```bash
gws drive permissions create --params '{"fileId": "FILE_ID"}' --json '{"type": "user", "role": "reader", "emailAddress": "alice@example.com"}'
```

Move to trash:

```bash
gws drive files update --params '{"fileId": "FILE_ID"}' --json '{"trashed": true}'
```

## Good to know

- `files list` returns trashed files too unless `q` contains `trashed = false`.
- Always pass `fields` to get more than id/name; on shared drives add `supportsAllDrives: true`.
- `files delete` is permanent — prefer `files update` with `trashed: true`.

## Helpers (`+` commands)

Hand-written shortcuts, prefixed with `+`.

| Command | Write | What it does | Doc |
|---|---|---|---|
| `gws drive +upload` | ⚠️ | Upload a file with automatic metadata. | [helpers/upload.md](helpers/upload.md) |

## API resources

Every method of the API, one file per resource (params, body, scopes, example).

| Command prefix | Methods | Doc |
|---|---|---|
| `gws drive about` | `get` | [api/about.md](api/about.md) |
| `gws drive accessproposals` | `get`, `list`, `resolve` | [api/accessproposals.md](api/accessproposals.md) |
| `gws drive approvals` | `approve`, `cancel`, `comment`, `decline`, `get`, `list`, `reassign`, `start` | [api/approvals.md](api/approvals.md) |
| `gws drive apps` | `get`, `list` | [api/apps.md](api/apps.md) |
| `gws drive changes` | `getStartPageToken`, `list`, `watch` | [api/changes.md](api/changes.md) |
| `gws drive channels` | `stop` | [api/channels.md](api/channels.md) |
| `gws drive comments` | `create`, `delete`, `get`, `list`, `update` | [api/comments.md](api/comments.md) |
| `gws drive drives` | `create`, `delete`, `get`, `hide`, `list`, `unhide`, `update` | [api/drives.md](api/drives.md) |
| `gws drive files` | `copy`, `create`, `delete`, `download`, `emptyTrash`, `export`, `generateCseToken`, `generateIds`, `get`, `list`, `listLabels`, `modifyLabels`, `update`, `watch` | [api/files.md](api/files.md) |
| `gws drive operations` | `get` | [api/operations.md](api/operations.md) |
| `gws drive permissions` | `create`, `delete`, `get`, `list`, `update` | [api/permissions.md](api/permissions.md) |
| `gws drive replies` | `create`, `delete`, `get`, `list`, `update` | [api/replies.md](api/replies.md) |
| `gws drive revisions` | `delete`, `get`, `list`, `update` | [api/revisions.md](api/revisions.md) |
| `gws drive teamdrives` | `create`, `delete`, `get`, `list`, `update` | [api/teamdrives.md](api/teamdrives.md) |

## Inspect from the CLI

```bash
gws drive --help                 # resources + helpers
gws drive <resource> --help      # methods of a resource
gws schema drive.about.get   # params + body schema of one method
```
