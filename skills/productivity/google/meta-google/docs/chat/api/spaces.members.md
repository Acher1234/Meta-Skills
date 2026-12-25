# `gws chat spaces members`

Google Chat API `v1` — resource `spaces.members`. Back to [chat](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema chat.spaces.members.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a membership for the calling Chat app, a user, or a Google Group. |
| [`delete`](#delete) | ⚠️ | Deletes a membership. For an example, see Remove a user or a Google Chat app from a space. |
| [`get`](#get) |  | Returns details about a membership. |
| [`list`](#list) |  | Lists memberships in a space. |
| [`patch`](#patch) | ⚠️ | Updates a membership. For an example, see Update a user's membership in a space. |

### `create`  ⚠️ write

Creates a membership for the calling Chat app, a user, or a Google Group. Creating memberships for other Chat apps isn't supported. When creating a membership, if the specified member has their auto-accept policy turned off, then they're invited, and must accept the space invitation before joining. Otherwise, creating a membership adds the member directly to the specified space.

```bash
gws chat spaces members create --params '{"parent": "spaces/SPACE_ID"}' --json '{"name":"…","role":"ROLE_MEMBER","deleteTime":"2026-01-01T09:00:00Z","groupMember":{"name":"…"},"member":{"name":"…","type":"HUMAN"}}'
```

- Output: `{"name":"…","role":"ROLE_MEMBER","deleteTime":"2026-01-01T09:00:00Z","affiliation":"INTERNAL","state":"JOINED"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `parent` | string | ✓ | Required. The resource name of the space for which to create the membership. |
| `useAdminAccess` | boolean |  | Optional. When `true`, the method runs using the user's Google Workspace administrator privileges. |

### `delete`  ⚠️ write

Deletes a membership. For an example, see Remove a user or a Google Chat app from a space.

```bash
gws chat spaces members delete --params '{"name": "spaces/SPACE_ID/members/MEMBER_ID"}'
```

- Output: `{"name":"…","role":"ROLE_MEMBER","deleteTime":"2026-01-01T09:00:00Z","affiliation":"INTERNAL","state":"JOINED"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Required. Resource name of the membership to delete. |
| `useAdminAccess` | boolean |  | Optional. When `true`, the method runs using the user's Google Workspace administrator privileges. |

### `get`

Returns details about a membership. For an example, see Get details about a user's or Google Chat app's membership.

```bash
gws chat spaces members get --params '{"name": "spaces/SPACE_ID/members/MEMBER_ID"}'
```

- Output: `{"name":"…","role":"ROLE_MEMBER","deleteTime":"2026-01-01T09:00:00Z","affiliation":"INTERNAL","state":"JOINED"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Required. Resource name of the membership to retrieve. |
| `useAdminAccess` | boolean |  | Optional. When `true`, the method runs using the user's Google Workspace administrator privileges. |

### `list`

Lists memberships in a space. For an example, see List users and Google Chat apps in a space. Listing memberships with app authentication lists memberships in spaces that the Chat app has access to, but excludes Chat app memberships, including its own. Listing memberships with User authentication lists memberships in spaces that the authenticated user has access to.

```bash
gws chat spaces members list --params '{"parent": "spaces/SPACE_ID"}'
```

- Output: `{"nextPageToken":"…","memberships":[{"name":"…","role":"ROLE_MEMBER","deleteTime":"2026-01-01T09:00:00Z"}]}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `parent` | string | ✓ | Required. The resource name of the space for which to fetch a membership list. |
| `filter` | string |  | Optional. A query filter. You can filter memberships by a member's role (`role`) and type (`member.type`). |
| `pageSize` | integer |  | Optional. The maximum number of memberships to return. |
| `pageToken` | string |  | Optional. A page token, received from a previous call to list memberships. |
| `showGroups` | boolean |  | Optional. When `true`, also returns memberships associated with a Google Group, in addition to other types of memberships. |
| `showInvited` | boolean |  | Optional. When `true`, also returns memberships associated with invited members, in addition to other types of memberships. |
| `useAdminAccess` | boolean |  | Optional. When `true`, the method runs using the user's Google Workspace administrator privileges. |

### `patch`  ⚠️ write

Updates a membership. For an example, see Update a user's membership in a space.

```bash
gws chat spaces members patch --params '{"name": "spaces/SPACE_ID/members/MEMBER_ID"}' --json '{"name":"…","role":"ROLE_MEMBER","deleteTime":"2026-01-01T09:00:00Z","groupMember":{"name":"…"},"member":{"name":"…","type":"HUMAN"}}'
```

- Output: `{"name":"…","role":"ROLE_MEMBER","deleteTime":"2026-01-01T09:00:00Z","affiliation":"INTERNAL","state":"JOINED"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Identifier. Resource name of the membership, assigned by the server. |
| `updateMask` | string |  | Required. The field paths to update. |
| `useAdminAccess` | boolean |  | Optional. When `true`, the method runs using the user's Google Workspace administrator privileges. |
