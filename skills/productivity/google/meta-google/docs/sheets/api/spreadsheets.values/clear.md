# `gws sheets spreadsheets values clear`

Google Sheets API `v4`. Resource index: [spreadsheets.values](../spreadsheets.values.md) · syntax and flags: [shared](../../../shared.md).

### `clear`  ⚠️ write

Clears values from a spreadsheet. The caller must specify the spreadsheet ID and range. Only values are cleared -- all other properties of the cell (such as formatting, data validation, etc..) are kept.

```bash
gws sheets spreadsheets values clear --params '{"spreadsheetId": "SPREADSHEET_ID", "range": "RANGE"}' --json '{…}'
```

- HTTP: `POST v4/spreadsheets/{spreadsheetId}/values/{range}:clear`
- Body `--json`: `ClearValuesRequest` — 
- Returns: `ClearValuesResponse`
- Scopes: `drive`, `drive.file`, `spreadsheets`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `spreadsheetId` | path | string | ✓ | The ID of the spreadsheet to update. |
| `range` | path | string | ✓ | The A1 notation or R1C1 notation of the values to clear. |
