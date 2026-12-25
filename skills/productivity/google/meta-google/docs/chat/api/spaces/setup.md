# `gws chat spaces setup`

Google Chat API `v1`. Resource index: [spaces](../spaces.md) · syntax and flags: [shared](../../../shared.md).

### `setup`  ⚠️ write

Creates a space and adds specified users to it.

```bash
gws chat spaces setup --json '{…}'
```

- HTTP: `POST v1/spaces:setup`
- Body `--json`: `SetUpSpaceRequest` — `memberships`, `space`, `requestId`
- Returns: `Space`
- Scopes: `chat.spaces`, `chat.spaces.create`
