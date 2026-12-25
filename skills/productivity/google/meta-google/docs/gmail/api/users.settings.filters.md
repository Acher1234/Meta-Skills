# `gws gmail users settings filters`

Gmail API `v1` — resource `users.settings.filters`. Back to [gmail](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema gmail.users.settings.filters.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a filter. Note: you can only create a maximum of 1,000 filters. |
| [`delete`](#delete) | ⚠️ | Immediately and permanently deletes the specified filter. |
| [`get`](#get) |  | Gets a filter. For more information, see Manage Gmail filters. |
| [`list`](#list) |  | Lists the message filters of a Gmail user. |

### `create`  ⚠️ write

Creates a filter. Note: you can only create a maximum of 1,000 filters. For more information, see Manage Gmail filters.

```bash
gws gmail users settings filters create --params '{"userId": "me"}' --json '{…}'
```

- HTTP: `POST gmail/v1/users/{userId}/settings/filters`
- Body `--json`: `Filter` — `criteria`, `action`, `id`
- Returns: `Filter`
- Scopes: `gmail.settings.basic`, `gmail.settings.filters`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |

### `delete`  ⚠️ write

Immediately and permanently deletes the specified filter. For more information, see Manage Gmail filters.

```bash
gws gmail users settings filters delete --params '{"userId": "me", "id": "FILTER_ID"}'
```

- HTTP: `DELETE gmail/v1/users/{userId}/settings/filters/{id}`
- Scopes: `gmail.settings.basic`, `gmail.settings.filters`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |
| `id` | path | string | ✓ | The ID of the filter to be deleted. |

### `get`

Gets a filter. For more information, see Manage Gmail filters.

```bash
gws gmail users settings filters get --params '{"userId": "me", "id": "FILTER_ID"}'
```

- HTTP: `GET gmail/v1/users/{userId}/settings/filters/{id}`
- Returns: `Filter`
- Scopes: `https://mail.google.com/`, `gmail.modify`, `gmail.readonly`, `gmail.settings.basic` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |
| `id` | path | string | ✓ | The ID of the filter to be fetched. |

### `list`

Lists the message filters of a Gmail user. For more information, see Manage Gmail filters.

```bash
gws gmail users settings filters list --params '{"userId": "me"}'
```

- HTTP: `GET gmail/v1/users/{userId}/settings/filters`
- Returns: `ListFiltersResponse`
- Scopes: `https://mail.google.com/`, `gmail.modify`, `gmail.readonly`, `gmail.settings.basic` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | User's email address. The special value "me" can be used to indicate the authenticated user. Default `me`. |
