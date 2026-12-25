# `gws sheets spreadsheets values batchGetByDataFilter`

Google Sheets API `v4`. Resource index: [spreadsheets.values](../spreadsheets.values.md) · syntax and flags: [shared](../../../shared.md).

### `batchGetByDataFilter`

Returns one or more ranges of values that match the specified data filters.

```bash
gws sheets spreadsheets values batchGetByDataFilter --params '{"spreadsheetId": "SPREADSHEET_ID"}' --json '{…}'
```

- HTTP: `POST v4/spreadsheets/{spreadsheetId}/values:batchGetByDataFilter`
- Body `--json`: `BatchGetValuesByDataFilterRequest` — `majorDimension`, `dataFilters`, `valueRenderOption`, `dateTimeRenderOption`
- Returns: `BatchGetValuesByDataFilterResponse`
- Scopes: `drive`, `drive.file`, `spreadsheets`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `spreadsheetId` | path | string | ✓ | The ID of the spreadsheet to retrieve data from. |
