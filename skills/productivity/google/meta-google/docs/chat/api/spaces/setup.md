# `gws chat spaces setup`

Google Chat API `v1`. Resource index: [spaces](../spaces.md) · syntax and flags: [shared](../../../shared.md).

### `setup`  ⚠️ write

Creates a space and adds specified users to it. The calling user is automatically added to the space, and shouldn't be specified as a membership in the request. For an example, see Set up a space with initial members. To specify the human members to add, add memberships with the appropriate `membership.member.name`.

```bash
gws chat spaces setup --json '{…}'
```

- HTTP: `POST v1/spaces:setup`
- Body `--json`: `SetUpSpaceRequest` — `memberships`, `space`, `requestId`
- Returns: `Space`
- Scopes: `chat.spaces`, `chat.spaces.create`
