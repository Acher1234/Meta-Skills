# `gws chat spaces delete`

Google Chat API `v1`. Resource index: [spaces](../spaces.md) · syntax and flags: [shared](../../../shared.md).

### `delete`  ⚠️ write

Deletes a named space. Always performs a cascading delete, which means that the space's child resources—like messages posted in the space and memberships in the space—are also deleted. For an example, see Delete a space. Supports the following types of authentication: - App authentication with administrator approval and the authorization scope: - `https://www.googleapis.com/auth/chat.app.delete`…

```bash
gws chat spaces delete --params '{"name": "spaces/SPACE_ID"}'
```

- HTTP: `DELETE v1/spaces/{spacesId}`
- Returns: `Empty`
- Scopes: `chat.admin.delete`, `chat.app.delete`, `chat.delete`, `chat.import`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. Resource name of the space to delete. Format: `spaces/{space}` |
| `useAdminAccess` | query | boolean |  | Optional. When `true`, the method runs using the user's Google Workspace administrator privileges. The calling user must be a Google Workspace administrator with the manage chat and spaces conversations privilege. Requi… |
