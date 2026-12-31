# `gws chat users sections`

Google Chat API `v1` — resource `users.sections`. Back to [chat](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema chat.users.sections.<method>`.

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
gws chat users sections create --params '{"parent": "users/USER_ID"}' --json '{"name":"…","displayName":"…","type":"CUSTOM_SECTION"}'
```

- Output: `{"name":"…","displayName":"…","type":"CUSTOM_SECTION","sortOrder":1}`

| Param | Type | Req | Description |
|---|---|---|---|
| `parent` | string | ✓ | Required. The parent resource name where the section is created. |

### `delete`  ⚠️ write

Deletes a section of type `CUSTOM_SECTION`. If the section contains items, such as spaces, the items are moved to Google Chat's default sections and are not deleted. For details, see Create and organize sections in Google Chat. Requires user authentication with the authorization scope: - `https://www.googleapis.com/auth/chat.users.sections`

```bash
gws chat users sections delete --params '{"name": "users/USER_ID/sections/SECTION_ID"}'
```

- Output: `{}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Required. The name of the section to delete. |

### `list`

Lists sections available to the Chat user. Sections help users group their conversations and customize the list of spaces displayed in Chat navigation panel. For details, see Create and organize sections in Google Chat. Requires user authentication with the authorization scope: - `https://www.googleapis.com/auth/chat.users.sections` - `https://www.googleapis.com/auth/chat.users.sections.readonly`

```bash
gws chat users sections list --params '{"parent": "users/USER_ID"}'
```

- Output: `{"sections":[{"name":"…","displayName":"…","type":"CUSTOM_SECTION"}],"nextPageToken":"…"}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `parent` | string | ✓ | Required. The parent, which is the user resource name that owns this collection of sections. |
| `pageSize` | integer |  | Optional. The maximum number of sections to return. |
| `pageToken` | string |  | Optional. A page token, received from a previous list sections call. |

### `patch`  ⚠️ write

Updates a section. Only sections of type `CUSTOM_SECTION` can be updated. For details, see Create and organize sections in Google Chat. Requires user authentication with the authorization scope: - `https://www.googleapis.com/auth/chat.users.sections`

```bash
gws chat users sections patch --params '{"name": "users/USER_ID/sections/SECTION_ID"}' --json '{"name":"…","displayName":"…","type":"CUSTOM_SECTION"}'
```

- Output: `{"name":"…","displayName":"…","type":"CUSTOM_SECTION","sortOrder":1}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Identifier. Resource name of the section. |
| `updateMask` | string |  | Required. The mask to specify which fields to update. |

### `position`  ⚠️ write

Changes the sort order of a section. For details, see Create and organize sections in Google Chat. Requires user authentication with the authorization scope: - `https://www.googleapis.com/auth/chat.users.sections`

```bash
gws chat users sections position --params '{"name": "users/USER_ID/sections/SECTION_ID"}' --json '{"relativePosition":"START","sortOrder":1}'
```

- Output: `{"section":{"name":"…","displayName":"…","type":"CUSTOM_SECTION"}}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Required. The resource name of the section to position. |
