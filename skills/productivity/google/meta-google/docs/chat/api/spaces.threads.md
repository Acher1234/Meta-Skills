# `gws chat spaces threads`

Google Chat API `v1` — resource `spaces.threads`. Back to [chat](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema chat.spaces.threads.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Gets details about a thread in a 1:1 App DM space. |
| [`list`](#list) |  | Lists threads in a 1:1 App DM space. |
| [`patch`](#patch) | ⚠️ | Updates a thread in a 1:1 App DM space. |

### `get`

Gets details about a thread in a 1:1 App DM space.

```bash
gws chat spaces threads get --params '{"name": "spaces/SPACE_ID/threads/THREAD_ID"}'
```

- HTTP: `GET v1/spaces/{spacesId}/threads/{threadsId}`
- Returns: `Thread`
- Scopes: `chat.bot`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. Resource name of the thread to retrieve. Format: `spaces/{space}/threads/{thread}` |

### `list`

Lists threads in a 1:1 App DM space.

```bash
gws chat spaces threads list --params '{"parent": "spaces/SPACE_ID"}'
```

- HTTP: `GET v1/spaces/{spacesId}/threads`
- Returns: `ListThreadsResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `chat.bot`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `parent` | path | string | ✓ | Required. The resource name of the space to list threads from. Format: `spaces/{space}` |
| `pageSize` | query | integer |  | Optional. The maximum number of threads to return. The service may return fewer than this value. If unspecified, at most 50 threads will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string |  | Optional. A page token received from a previous `ListThreads` call. Provide this to retrieve the subsequent page. |

### `patch`  ⚠️ write

Updates a thread in a 1:1 App DM space.

```bash
gws chat spaces threads patch --params '{"name": "spaces/SPACE_ID/threads/THREAD_ID"}' --json '{…}'
```

- HTTP: `PATCH v1/spaces/{spacesId}/threads/{threadsId}`
- Body `--json`: `Thread` — `threadKey`, `name`, `threadMetadata`
- Returns: `Thread`
- Scopes: `chat.bot`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Identifier. Resource name of the thread. Example: `spaces/{space}/threads/{thread}` |
| `updateMask` | query | string |  | Required. The list of fields to update. Specifying `*` or `thread_metadata` replaces all `thread_metadata` fields, so the request must include both `title` and `icon`. To update a single field, specify `thread_metadata.… |
