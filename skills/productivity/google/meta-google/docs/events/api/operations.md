# `gws events operations`

Workspace Events API `v1` — resource `operations`. Back to [events](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema events.operations.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Gets the latest state of a long-running operation. |

### `get`

Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.

```bash
gws events operations get --params '{"name": "operations/OPERATION_ID"}'
```

- Output: `{"name":"…","error":{"message":"…","code":1},"done":true}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | The name of the operation resource. |
