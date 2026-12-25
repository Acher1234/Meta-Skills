# `gws chat users sections`

Google Chat API `v1` — resource `users.sections`. Back to [chat](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema chat.users.sections.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a section in Google Chat. |
| [`delete`](#delete) | ⚠️ | Deletes a section of type `CUSTOM_SECTION`. |
| [`list`](#list) |  | Lists sections available to the Chat user. |
| [`patch`](#patch) | ⚠️ | Updates a section. Only sections of type `CUSTOM_SECTION` can be updated. For details, see Create and organize sections… |
| [`position`](#position) | ⚠️ | Changes the sort order of a section. |

### `create`  ⚠️ write

Creates a section in Google Chat.

```bash
gws chat users sections create --params '{"parent": "users/USER_ID"}' --json '{…}'
```

- HTTP: `POST v1/users/{usersId}/sections`
- Body `--json`: `GoogleChatV1Section` — `name`, `displayName`, `type`, `sortOrder`
- Returns: `GoogleChatV1Section`
- Scopes: `chat.users.sections`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `parent` | path | string | ✓ | Required. The parent resource name where the section is created. Format: `users/{user}` |

### `delete`  ⚠️ write

Deletes a section of type `CUSTOM_SECTION`.

```bash
gws chat users sections delete --params '{"name": "users/USER_ID/sections/SECTION_ID"}'
```

- HTTP: `DELETE v1/users/{usersId}/sections/{sectionsId}`
- Returns: `Empty`
- Scopes: `chat.users.sections`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. The name of the section to delete. Format: `users/{user}/sections/{section}` |

### `list`

Lists sections available to the Chat user.

```bash
gws chat users sections list --params '{"parent": "users/USER_ID"}'
```

- HTTP: `GET v1/users/{usersId}/sections`
- Returns: `ListSectionsResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `chat.users.sections`, `chat.users.sections.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `parent` | path | string | ✓ | Required. The parent, which is the user resource name that owns this collection of sections. Only supports listing sections for the calling user. To refer to the calling user, set one of the following: - The `me` alias.… |
| `pageSize` | query | integer |  | Optional. The maximum number of sections to return. The service may return fewer than this value. If unspecified, at most 10 sections will be returned. The maximum value is 100. If you use a value more than 100, it's au… |
| `pageToken` | query | string |  | Optional. A page token, received from a previous list sections call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided should match the call that provided the page token. Passi… |

### `patch`  ⚠️ write

Updates a section. Only sections of type `CUSTOM_SECTION` can be updated. For details, see Create and organize sections in Google Chat. Requires user authentication with the authorization scope: - `https://www.googleapis.com/auth/chat.users.sections`

```bash
gws chat users sections patch --params '{"name": "users/USER_ID/sections/SECTION_ID"}' --json '{…}'
```

- HTTP: `PATCH v1/users/{usersId}/sections/{sectionsId}`
- Body `--json`: `GoogleChatV1Section` — `name`, `displayName`, `type`, `sortOrder`
- Returns: `GoogleChatV1Section`
- Scopes: `chat.users.sections`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Identifier. Resource name of the section. For system sections, the section ID is a constant string: - DEFAULT_DIRECT_MESSAGES: `users/{user}/sections/default-direct-messages` - DEFAULT_SPACES: `users/{user}/sections/def… |
| `updateMask` | query | string |  | Required. The mask to specify which fields to update. Currently supported field paths: - `display_name` |

### `position`  ⚠️ write

Changes the sort order of a section.

```bash
gws chat users sections position --params '{"name": "users/USER_ID/sections/SECTION_ID"}' --json '{…}'
```

- HTTP: `POST v1/users/{usersId}/sections/{sectionsId}:position`
- Body `--json`: `PositionSectionRequest` — `sortOrder`, `relativePosition`
- Returns: `PositionSectionResponse`
- Scopes: `chat.users.sections`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. The resource name of the section to position. Format: `users/{user}/sections/{section}` |
