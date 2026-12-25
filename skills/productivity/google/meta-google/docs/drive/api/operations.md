# `gws drive operations`

Google Drive API `v3` — resource `operations`. Back to [drive](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema drive.operations.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Gets the latest state of a long-running operation. |

### `get`

Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.

```bash
gws drive operations get --params '{"name": "NAME"}'
```

- Output: `{"name":"…","done":true,"error":{"code":1,"message":"…"}}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | The name of the operation resource. |
