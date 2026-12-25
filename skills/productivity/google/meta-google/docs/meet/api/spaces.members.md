# `gws meet spaces members`

Google Meet API `v2` — resource `spaces.members`. Back to [meet](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema meet.spaces.members.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`batchUpdate`](#batchupdate) | ⚠️ | Updates members of one space within a batch. |
| [`create`](#create) | ⚠️ | Creates a member. For more information, see Manage meeting space members. This API supports the `fields` parameter in S… |
| [`delete`](#delete) | ⚠️ | Deletes the member who was previously assigned roles in the space. |
| [`get`](#get) |  | Gets a member. For more information, see Manage meeting space members. This API supports the `fields` parameter in Syst… |
| [`list`](#list) |  | Lists members. For more information, see Manage meeting space members. This API supports the `fields` parameter in Syst… |
| [`patch`](#patch) | ⚠️ | Updates a member. For more information, see Manage meeting space members. |

### `batchUpdate`  ⚠️ write

Updates members of one space within a batch.

```bash
gws meet spaces members batchUpdate --params '{"parent": "spaces/SPACE_ID"}' --json '{…}'
```

- HTTP: `POST v2/spaces/{spacesId}/members:batchUpdate`
- Body `--json`: `BatchUpdateMembersRequest` — `requests`, `updateMask`
- Returns: `BatchUpdateMembersResponse`
- Scopes: `meetings.space.created`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `parent` | path | string | ✓ | Required. The parent resource shared by all Members being updated. Format: spaces/{space} |

### `create`  ⚠️ write

Creates a member. For more information, see Manage meeting space members. This API supports the `fields` parameter in SystemParameterContext. When the `fields` parameter is omitted, this API response will default to "name,email,role,user".

```bash
gws meet spaces members create --params '{"parent": "spaces/SPACE_ID"}' --json '{…}'
```

- HTTP: `POST v2/spaces/{spacesId}/members`
- Body `--json`: `Member` — `email`, `role`, `name`
- Returns: `Member`
- Scopes: `meetings.space.created`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `parent` | path | string | ✓ | Required. Format: spaces/{space} |

### `delete`  ⚠️ write

Deletes the member who was previously assigned roles in the space.

```bash
gws meet spaces members delete --params '{"name": "spaces/SPACE_ID/members/MEMBER_ID"}'
```

- HTTP: `DELETE v2/spaces/{spacesId}/members/{membersId}`
- Returns: `Empty`
- Scopes: `meetings.space.created`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. Format: “spaces/{space}/members/{member}” |

### `get`

Gets a member. For more information, see Manage meeting space members. This API supports the `fields` parameter in SystemParameterContext. When the `fields` parameter is omitted, this API response will default to "name,email,role,user".

```bash
gws meet spaces members get --params '{"name": "spaces/SPACE_ID/members/MEMBER_ID"}'
```

- HTTP: `GET v2/spaces/{spacesId}/members/{membersId}`
- Returns: `Member`
- Scopes: `meetings.space.created`, `meetings.space.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. Format: “spaces/{space}/members/{member}” |

### `list`

Lists members. For more information, see Manage meeting space members. This API supports the `fields` parameter in SystemParameterContext. When the `fields` parameter is omitted this API response will default to "name,email,role,user".

```bash
gws meet spaces members list --params '{"parent": "spaces/SPACE_ID"}'
```

- HTTP: `GET v2/spaces/{spacesId}/members`
- Returns: `ListMembersResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `meetings.space.created`, `meetings.space.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `parent` | path | string | ✓ | Required. Format: spaces/{space} |
| `pageSize` | query | integer |  | Optional. Maximum number of members to return. The service might return fewer than this value. If unspecified or set to 0, at most 250 members are returned. The maximum value is 500; values above 500 are coerced to 500.… |
| `pageToken` | query | string |  | Optional. Page token returned from previous List Call. |

### `patch`  ⚠️ write

Updates a member. For more information, see Manage meeting space members.

```bash
gws meet spaces members patch --params '{"name": "spaces/SPACE_ID/members/MEMBER_ID"}' --json '{…}'
```

- HTTP: `PATCH v2/spaces/{spacesId}/members/{membersId}`
- Body `--json`: `Member` — `email`, `role`, `name`
- Returns: `Member`
- Scopes: `meetings.space.created`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Identifier. Resource name of the member. Format: `spaces/{space}/members/{member}` |
| `updateMask` | query | string |  | Optional. Field mask used to specify the fields to be updated in the member. If update_mask isn't provided(not set, set with empty paths, or only has "" as paths), it defaults to update all fields provided with values i… |
