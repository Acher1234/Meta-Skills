# `gws chat spaces patch`

Google Chat API `v1`. Resource index: [spaces](../spaces.md) · syntax and flags: [shared](../../../shared.md).

### `patch`  ⚠️ write

Updates a space. For an example, see Update a space. If you're updating the `displayName` field and receive the error message `ALREADY_EXISTS`, try a different display name.. An existing space within the Google Workspace organization might already use this display name.

```bash
gws chat spaces patch --params '{"name": "spaces/SPACE_ID"}' --json '{…}'
```

- HTTP: `PATCH v1/spaces/{spacesId}`
- Body `--json`: `Space` — `name`, `importModeExpireTime`, `predefinedPermissionSettings`, `spaceDetails`, `importMode`, `type`, `externalUserAllowed`, `spaceUri`, …
- Returns: `Space`
- Scopes: `chat.admin.spaces`, `chat.app.spaces`, `chat.import`, `chat.spaces`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Identifier. Resource name of the space. |
| `updateMask` | query | string |  | Required. The updated field paths, comma separated if there are multiple. |
| `useAdminAccess` | query | boolean |  | Optional. When `true`, the method runs using the user's Google Workspace administrator privileges. |
