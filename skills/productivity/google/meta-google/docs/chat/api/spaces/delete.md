# `gws chat spaces delete`

Google Chat API `v1`. Resource index: [spaces](../spaces.md) · syntax and flags: [shared](../../../shared.md).

### `delete`  ⚠️ write

Deletes a named space. Always performs a cascading delete, which means that the space's child resources—like messages posted in the space and memberships in the space—are also deleted. For an example, see Delete a space.

```bash
gws chat spaces delete --params '{"name": "spaces/SPACE_ID"}'
```

- Output: `{}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Required. Resource name of the space to delete. |
| `useAdminAccess` | boolean |  | Optional. When `true`, the method runs using the user's Google Workspace administrator privileges. |
