# `gws chat users sections`

Google Chat API `v1` — resource `users.sections`. Back to [chat](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema chat.users.sections.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a section in Google Chat. |
| [`delete`](#delete) | ⚠️ | Deletes a section of type `CUSTOM_SECTION`. |
| [`list`](#list) |  | Lists sections available to the Chat user. |
| [`patch`](#patch) | ⚠️ | Updates a section. Only sections of type `CUSTOM_SECTION` can be updated. |
| [`position`](#position) | ⚠️ | Changes the sort order of a section. |

### `create`  ⚠️ write

Creates a section in Google Chat. Sections help users group conversations and customize the list of spaces displayed in Chat navigation panel. Only sections of type `CUSTOM_SECTION` can be created. For details, see Create and organize sections in Google Chat. Requires user authentication with the authorization scope: - `https://www.googleapis.com/auth/chat.users.sections`

```bash
gws chat users sections create --params '{"parent": "users/USER_ID"}' --json '{…}'
```

- HTTP: `POST v1/users/{usersId}/sections`
- Body `--json`: `GoogleChatV1Section` — `sortOrder`, `name`, `displayName`, `type`
- Returns: `GoogleChatV1Section`
- Scopes: `chat.users.sections`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `parent` | path | string | ✓ | Required. The parent resource name where the section is created. |

### `delete`  ⚠️ write

Deletes a section of type `CUSTOM_SECTION`. If the section contains items, such as spaces, the items are moved to Google Chat's default sections and are not deleted. For details, see Create and organize sections in Google Chat. Requires user authentication with the authorization scope: - `https://www.googleapis.com/auth/chat.users.sections`

```bash
gws chat users sections delete --params '{"name": "users/USER_ID/sections/SECTION_ID"}'
```

- HTTP: `DELETE v1/users/{usersId}/sections/{sectionsId}`
- Returns: `Empty`
- Scopes: `chat.users.sections`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. The name of the section to delete. |

### `list`

Lists sections available to the Chat user. Sections help users group their conversations and customize the list of spaces displayed in Chat navigation panel. For details, see Create and organize sections in Google Chat. Requires user authentication with the authorization scope: - `https://www.googleapis.com/auth/chat.users.sections` - `https://www.googleapis.com/auth/chat.users.sections.readonly`

```bash
gws chat users sections list --params '{"parent": "users/USER_ID"}'
```

- HTTP: `GET v1/users/{usersId}/sections`
- Returns: `ListSectionsResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `chat.users.sections`, `chat.users.sections.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `parent` | path | string | ✓ | Required. The parent, which is the user resource name that owns this collection of sections. |
| `pageSize` | query | integer |  | Optional. The maximum number of sections to return. |
| `pageToken` | query | string |  | Optional. A page token, received from a previous list sections call. |

### `patch`  ⚠️ write

Updates a section. Only sections of type `CUSTOM_SECTION` can be updated. For details, see Create and organize sections in Google Chat. Requires user authentication with the authorization scope: - `https://www.googleapis.com/auth/chat.users.sections`

```bash
gws chat users sections patch --params '{"name": "users/USER_ID/sections/SECTION_ID"}' --json '{…}'
```

- HTTP: `PATCH v1/users/{usersId}/sections/{sectionsId}`
- Body `--json`: `GoogleChatV1Section` — `sortOrder`, `name`, `displayName`, `type`
- Returns: `GoogleChatV1Section`
- Scopes: `chat.users.sections`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Identifier. Resource name of the section. |
| `updateMask` | query | string |  | Required. The mask to specify which fields to update. |

### `position`  ⚠️ write

Changes the sort order of a section. For details, see Create and organize sections in Google Chat. Requires user authentication with the authorization scope: - `https://www.googleapis.com/auth/chat.users.sections`

```bash
gws chat users sections position --params '{"name": "users/USER_ID/sections/SECTION_ID"}' --json '{…}'
```

- HTTP: `POST v1/users/{usersId}/sections/{sectionsId}:position`
- Body `--json`: `PositionSectionRequest` — `relativePosition`, `sortOrder`
- Returns: `PositionSectionResponse`
- Scopes: `chat.users.sections`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. The resource name of the section to position. |
