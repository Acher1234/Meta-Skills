# `gws gmail users drafts`

Gmail API `v1` — resource `users.drafts`. Back to [gmail](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema gmail.users.drafts.<method>`.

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
gws gmail users drafts create --params '{"userId": "me"}' --json '{"message":{"raw":"…","labelIds":["…"],"snippet":"…"}}' [--upload FILE]
```

- Output: `{"id":"…","message":{"id":"…","raw":"…","sizeEstimate":1}}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |

### `delete`  ⚠️ write

Immediately and permanently deletes the specified draft. Does not simply trash it. For more information, see Create and send draft emails.

```bash
gws gmail users drafts delete --params '{"userId": "me", "id": "DRAFT_ID"}'
```


| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `id` | string | ✓ | The ID of the draft to delete. |

### `get`

Gets the specified draft. For more information, see Create and send draft emails.

```bash
gws gmail users drafts get --params '{"userId": "me", "id": "DRAFT_ID"}'
```

- Output: `{"id":"…","message":{"id":"…","raw":"…","sizeEstimate":1}}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `id` | string | ✓ | The ID of the draft to retrieve. |
| `format` | string |  | The format to return the draft in. One of: `minimal`, `full`, `raw`, `metadata`. Default `full`. |

### `list`

Lists the drafts in the user's mailbox. For more information, see Create and send draft emails.

```bash
gws gmail users drafts list --params '{"userId": "me"}'
```

- Output: `{"drafts":[{"id":"…"}],"nextPageToken":"…","resultSizeEstimate":1}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `includeSpamTrash` | boolean |  | Include drafts from `SPAM` and `TRASH` in the results. Default `false`. |
| `maxResults` | integer |  | Maximum number of drafts to return. Default `100`. |
| `pageToken` | string |  | Page token to retrieve a specific page of results in the list. |
| `q` | string |  | Only return draft messages matching the specified query. |

### `send`  ⚠️ write

Sends the specified, existing draft to the recipients in the `To`, `Cc`, and `Bcc` headers. For more information, see Create and send draft emails.

```bash
gws gmail users drafts send --params '{"userId": "me"}' --json '{"message":{"raw":"…","labelIds":["…"],"snippet":"…"}}' [--upload FILE]
```

- Output: `{"id":"…","raw":"…","sizeEstimate":1,"labelIds":["…"],"historyId":"1"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |

### `update`  ⚠️ write

Replaces a draft's content. For more information, see Create and send draft emails.

```bash
gws gmail users drafts update --params '{"userId": "me", "id": "DRAFT_ID"}' --json '{"message":{"raw":"…","labelIds":["…"],"snippet":"…"}}' [--upload FILE]
```

- Output: `{"id":"…","message":{"id":"…","raw":"…","sizeEstimate":1}}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `id` | string | ✓ | The ID of the draft to update. |
