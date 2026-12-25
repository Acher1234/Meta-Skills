# `gws gmail users drafts`

Gmail API `v1` — resource `users.drafts`. Back to [gmail](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema gmail.users.drafts.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a draft with the `DRAFT` label. |
| [`delete`](#delete) | ⚠️ | Immediately and permanently deletes the specified draft. |
| [`get`](#get) |  | Gets the specified draft. For more information, see Create and send draft emails. |
| [`list`](#list) |  | Lists the drafts in the user's mailbox. |
| [`send`](#send) | ⚠️ | Sends the specified, existing draft to the recipients in the `To`, `Cc`, and `Bcc` headers. |
| [`update`](#update) | ⚠️ | Replaces a draft's content. |

### `create`  ⚠️ write

Creates a draft with the `DRAFT` label. For more information, see Create and send draft emails.

```bash
gws gmail users drafts create --params '{"userId": "me"}' --json '{…}' [--upload FILE]
```

- HTTP: `POST gmail/v1/users/{userId}/drafts`
- Body `--json`: `Draft` — `id`, `message`
- Returns: `Draft`
- Scopes: `https://mail.google.com/`, `gmail.addons.current.action.compose`, `gmail.compose`, `gmail.drafts` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |

### `delete`  ⚠️ write

Immediately and permanently deletes the specified draft. Does not simply trash it. For more information, see Create and send draft emails.

```bash
gws gmail users drafts delete --params '{"userId": "me", "id": "DRAFT_ID"}'
```

- HTTP: `DELETE gmail/v1/users/{userId}/drafts/{id}`
- Scopes: `https://mail.google.com/`, `gmail.compose`, `gmail.drafts`, `gmail.modify`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `id` | path | string | ✓ | The ID of the draft to delete. |

### `get`

Gets the specified draft. For more information, see Create and send draft emails.

```bash
gws gmail users drafts get --params '{"userId": "me", "id": "DRAFT_ID"}'
```

- HTTP: `GET gmail/v1/users/{userId}/drafts/{id}`
- Returns: `Draft`
- Scopes: `https://mail.google.com/`, `gmail.compose`, `gmail.drafts`, `gmail.drafts.readonly` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `id` | path | string | ✓ | The ID of the draft to retrieve. |
| `format` | query | string |  | The format to return the draft in. One of: `minimal`, `full`, `raw`, `metadata`. Default `full`. |

### `list`

Lists the drafts in the user's mailbox. For more information, see Create and send draft emails.

```bash
gws gmail users drafts list --params '{"userId": "me"}'
```

- HTTP: `GET gmail/v1/users/{userId}/drafts`
- Returns: `ListDraftsResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `https://mail.google.com/`, `gmail.compose`, `gmail.drafts`, `gmail.drafts.readonly` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `includeSpamTrash` | query | boolean |  | Include drafts from `SPAM` and `TRASH` in the results. Default `false`. |
| `maxResults` | query | integer |  | Maximum number of drafts to return. Default `100`. |
| `pageToken` | query | string |  | Page token to retrieve a specific page of results in the list. |
| `q` | query | string |  | Only return draft messages matching the specified query. |

### `send`  ⚠️ write

Sends the specified, existing draft to the recipients in the `To`, `Cc`, and `Bcc` headers. For more information, see Create and send draft emails.

```bash
gws gmail users drafts send --params '{"userId": "me"}' --json '{…}' [--upload FILE]
```

- HTTP: `POST gmail/v1/users/{userId}/drafts/send`
- Body `--json`: `Draft` — `id`, `message`
- Returns: `Message`
- Scopes: `https://mail.google.com/`, `gmail.compose`, `gmail.modify`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |

### `update`  ⚠️ write

Replaces a draft's content. For more information, see Create and send draft emails.

```bash
gws gmail users drafts update --params '{"userId": "me", "id": "DRAFT_ID"}' --json '{…}' [--upload FILE]
```

- HTTP: `PUT gmail/v1/users/{userId}/drafts/{id}`
- Body `--json`: `Draft` — `id`, `message`
- Returns: `Draft`
- Scopes: `https://mail.google.com/`, `gmail.compose`, `gmail.drafts`, `gmail.modify`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `id` | path | string | ✓ | The ID of the draft to update. |
