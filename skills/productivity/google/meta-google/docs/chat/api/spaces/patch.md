# `gws chat spaces patch`

Google Chat API `v1`. Resource index: [spaces](../spaces.md) · syntax and flags: [shared](../../../shared.md).

### `patch`  ⚠️ write

Updates a space. For an example, see Update a space. If you're updating the `displayName` field and receive the error message `ALREADY_EXISTS`, try a different display name.. An existing space within the Google Workspace organization might already use this display name. Supports the following types of authentication: - App authentication with administrator approval and one of the following author…

```bash
gws chat spaces patch --params '{"name": "spaces/SPACE_ID"}' --json '{…}'
```

- HTTP: `PATCH v1/spaces/{spacesId}`
- Body `--json`: `Space` — `externalUserAllowed`, `sessionState`, `importModeExpireTime`, `permissionSettings`, `singleUserBotDm`, `name`, `predefinedPermissionSettings`, `membershipCount`, …
- Returns: `Space`
- Scopes: `chat.admin.spaces`, `chat.app.spaces`, `chat.import`, `chat.spaces`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Identifier. Resource name of the space. Format: `spaces/{space}` Where `{space}` represents the system-assigned ID for the space. You can obtain the space ID by calling the `spaces.list()` method or from the space URL.… |
| `updateMask` | query | string |  | Required. The updated field paths, comma separated if there are multiple. You can update the following fields for a space: `space_details`: Updates the space's description and guidelines. You must pass description and g… |
| `useAdminAccess` | query | boolean |  | Optional. When `true`, the method runs using the user's Google Workspace administrator privileges. The calling user must be a Google Workspace administrator with the manage chat and spaces conversations privilege. Requi… |
