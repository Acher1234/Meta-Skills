# `gws chat spaces members`

Google Chat API `v1` — resource `spaces.members`. Back to [chat](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema chat.spaces.members.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a membership for the calling Chat app, a user, or a Google Group. |
| [`delete`](#delete) | ⚠️ | Deletes a membership. For an example, see Remove a user or a Google Chat app from a space. Supports the following types… |
| [`get`](#get) |  | Returns details about a membership. |
| [`list`](#list) |  | Lists memberships in a space. |
| [`patch`](#patch) | ⚠️ | Updates a membership. For an example, see Update a user's membership in a space. Supports the following types of authen… |

### `create`  ⚠️ write

Creates a membership for the calling Chat app, a user, or a Google Group.

```bash
gws chat spaces members create --params '{"parent": "spaces/SPACE_ID"}' --json '{…}'
```

- HTTP: `POST v1/spaces/{spacesId}/members`
- Body `--json`: `Membership` — `name`, `createTime`, `affiliation`, `state`, `role`, `member`, `deleteTime`, `groupMember`
- Returns: `Membership`
- Scopes: `chat.admin.memberships`, `chat.app.memberships`, `chat.import`, `chat.memberships` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `parent` | path | string | ✓ | Required. The resource name of the space for which to create the membership. Format: spaces/{space} |
| `useAdminAccess` | query | boolean |  | Optional. When `true`, the method runs using the user's Google Workspace administrator privileges. The calling user must be a Google Workspace administrator with the manage chat and spaces conversations privilege. Requi… |

### `delete`  ⚠️ write

Deletes a membership. For an example, see Remove a user or a Google Chat app from a space. Supports the following types of authentication: - App authentication with administrator approval and the authorization scope: - `https://www.googleapis.com/auth/chat.app.memberships` - User authentication with one of the following authorization scopes: - `https://www.googleapis.com/auth/chat.memberships` -…

```bash
gws chat spaces members delete --params '{"name": "spaces/SPACE_ID/members/MEMBER_ID"}'
```

- HTTP: `DELETE v1/spaces/{spacesId}/members/{membersId}`
- Returns: `Membership`
- Scopes: `chat.admin.memberships`, `chat.app.memberships`, `chat.import`, `chat.memberships` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. Resource name of the membership to delete. Chat apps can delete human users' or their own memberships. Chat apps can't delete other apps' memberships. When deleting a human membership, requires the `chat.membe… |
| `useAdminAccess` | query | boolean |  | Optional. When `true`, the method runs using the user's Google Workspace administrator privileges. The calling user must be a Google Workspace administrator with the manage chat and spaces conversations privilege. Requi… |

### `get`

Returns details about a membership.

```bash
gws chat spaces members get --params '{"name": "spaces/SPACE_ID/members/MEMBER_ID"}'
```

- HTTP: `GET v1/spaces/{spacesId}/members/{membersId}`
- Returns: `Membership`
- Scopes: `chat.admin.memberships`, `chat.admin.memberships.readonly`, `chat.app.memberships`, `chat.bot` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. Resource name of the membership to retrieve. To get the app's own membership by using user authentication, you can optionally use `spaces/{space}/members/app`. Format: `spaces/{space}/members/{member}` or `spa… |
| `useAdminAccess` | query | boolean |  | Optional. When `true`, the method runs using the user's Google Workspace administrator privileges. The calling user must be a Google Workspace administrator with the manage chat and spaces conversations privilege. Requi… |

### `list`

Lists memberships in a space.

```bash
gws chat spaces members list --params '{"parent": "spaces/SPACE_ID"}'
```

- HTTP: `GET v1/spaces/{spacesId}/members`
- Returns: `ListMembershipsResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `chat.admin.memberships`, `chat.admin.memberships.readonly`, `chat.app.memberships`, `chat.bot` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `parent` | path | string | ✓ | Required. The resource name of the space for which to fetch a membership list. Format: spaces/{space} |
| `filter` | query | string |  | Optional. A query filter. You can filter memberships by a member's role (`role`) and type (`member.type`). To filter by role, set `role` to `ROLE_MEMBER` or `ROLE_MANAGER`. To filter by type, set `member.type` to `HUMAN… |
| `pageSize` | query | integer |  | Optional. The maximum number of memberships to return. The service might return fewer than this value. If unspecified, at most 100 memberships are returned. The maximum value is 1000. If you use a value more than 1000,… |
| `pageToken` | query | string |  | Optional. A page token, received from a previous call to list memberships. Provide this parameter to retrieve the subsequent page. When paginating, all other parameters provided should match the call that provided the p… |
| `showGroups` | query | boolean |  | Optional. When `true`, also returns memberships associated with a Google Group, in addition to other types of memberships. If a filter is set, Google Group memberships that don't match the filter criteria aren't returne… |
| `showInvited` | query | boolean |  | Optional. When `true`, also returns memberships associated with invited members, in addition to other types of memberships. If a filter is set, invited memberships that don't match the filter criteria aren't returned. C… |
| `useAdminAccess` | query | boolean |  | Optional. When `true`, the method runs using the user's Google Workspace administrator privileges. The calling user must be a Google Workspace administrator with the manage chat and spaces conversations privilege. Requi… |

### `patch`  ⚠️ write

Updates a membership. For an example, see Update a user's membership in a space. Supports the following types of authentication: - App authentication with administrator approval and the authorization scope: - `https://www.googleapis.com/auth/chat.app.memberships` (only in spaces the app created) - User authentication with one of the following authorization scopes: - `https://www.googleapis.com/au…

```bash
gws chat spaces members patch --params '{"name": "spaces/SPACE_ID/members/MEMBER_ID"}' --json '{…}'
```

- HTTP: `PATCH v1/spaces/{spacesId}/members/{membersId}`
- Body `--json`: `Membership` — `name`, `createTime`, `affiliation`, `state`, `role`, `member`, `deleteTime`, `groupMember`
- Returns: `Membership`
- Scopes: `chat.admin.memberships`, `chat.app.memberships`, `chat.import`, `chat.memberships`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Identifier. Resource name of the membership, assigned by the server. Format: `spaces/{space}/members/{member}` |
| `updateMask` | query | string |  | Required. The field paths to update. Separate multiple values with commas or use `*` to update all field paths. Currently supported field paths: - `role` |
| `useAdminAccess` | query | boolean |  | Optional. When `true`, the method runs using the user's Google Workspace administrator privileges. The calling user must be a Google Workspace administrator with the manage chat and spaces conversations privilege. Requi… |
