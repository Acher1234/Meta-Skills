# `gws script scripts`

Apps Script API `v1` — resource `scripts`. Back to [script](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema script.scripts.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`run`](#run) | ⚠️ | … |

### `run`  ⚠️ write

…

```bash
gws script scripts run --params '{"scriptId": "SCRIPT_ID"}' --json '{"parameters":["…"],"devMode":true,"function":"…","sessionState":"…"}'
```

- Output: `{"done":true,"error":{"code":1,"message":"…"}}`

| Param | Type | Req | Description |
|---|---|---|---|
| `scriptId` | string | ✓ | The script ID of the script to be executed. |
