# `gws events operations`

Workspace Events API `v1` — resource `operations`. Back to [events](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema events.operations.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Gets the latest state of a long-running operation. |

### `get`

Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.

```bash
gws events operations get --params '{"name": "operations/OPERATION_ID"}'
```

- HTTP: `GET v1/operations/{operationsId}`
- Returns: `Operation`
- Scopes: `chat.bot`, `chat.memberships`, `chat.memberships.readonly`, `chat.messages` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | The name of the operation resource. |
