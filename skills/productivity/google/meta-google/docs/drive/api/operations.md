# `gws drive operations`

Google Drive API `v3` — resource `operations`. Back to [drive](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema drive.operations.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Gets the latest state of a long-running operation. |

### `get`

Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.

```bash
gws drive operations get --params '{"name": "NAME"}'
```

- HTTP: `GET operations/{name}`
- Returns: `Operation`
- Scopes: `drive`, `drive.file`, `drive.meet.readonly`, `drive.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | The name of the operation resource. |
