# `gws script scripts`

Apps Script API `v1` — resource `scripts`. Back to [script](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema script.scripts.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`run`](#run) | ⚠️ | … |

### `run`  ⚠️ write

…

```bash
gws script scripts run --params '{"scriptId": "SCRIPT_ID"}' --json '{…}'
```

- HTTP: `POST v1/scripts/{scriptId}:run`
- Body `--json`: `ExecutionRequest` — `parameters`, `devMode`, `function`, `sessionState`
- Returns: `Operation`
- Scopes: `https://mail.google.com/`, `https://www.google.com/calendar/feeds`, `https://www.google.com/m8/feeds`, `admin.directory.group` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `scriptId` | path | string | ✓ | The script ID of the script to be executed. |
