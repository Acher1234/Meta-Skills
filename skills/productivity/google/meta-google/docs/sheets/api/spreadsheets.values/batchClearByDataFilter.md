# `gws sheets spreadsheets values batchClearByDataFilter`

Google Sheets API `v4`. Resource index: [spreadsheets.values](../spreadsheets.values.md) · syntax and flags: [shared](../../../shared.md).

### `batchClearByDataFilter`  ⚠️ write

Clears one or more ranges of values from a spreadsheet.

```bash
gws sheets spreadsheets values batchClearByDataFilter --params '{"spreadsheetId": "SPREADSHEET_ID"}' --json '{…}'
```

- HTTP: `POST v4/spreadsheets/{spreadsheetId}/values:batchClearByDataFilter`
- Body `--json`: `BatchClearValuesByDataFilterRequest` — `dataFilters`
- Returns: `BatchClearValuesByDataFilterResponse`
- Scopes: `drive`, `drive.file`, `spreadsheets`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `spreadsheetId` | path | string | ✓ | The ID of the spreadsheet to update. |
