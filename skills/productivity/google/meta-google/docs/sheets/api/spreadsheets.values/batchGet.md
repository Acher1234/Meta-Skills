# `gws sheets spreadsheets values batchGet`

Google Sheets API `v4`. Resource index: [spreadsheets.values](../spreadsheets.values.md) · syntax and flags: [shared](../../../shared.md).

### `batchGet`

Returns one or more ranges of values from a spreadsheet. The caller must specify the spreadsheet ID and one or more ranges.

```bash
gws sheets spreadsheets values batchGet --params '{"spreadsheetId": "SPREADSHEET_ID"}'
```

- HTTP: `GET v4/spreadsheets/{spreadsheetId}/values:batchGet`
- Returns: `BatchGetValuesResponse`
- Scopes: `drive`, `drive.file`, `drive.readonly`, `spreadsheets` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `spreadsheetId` | path | string | ✓ | The ID of the spreadsheet to retrieve data from. |
| `dateTimeRenderOption` | query | string |  | How dates, times, and durations should be represented in the output. One of: `SERIAL_NUMBER`, `FORMATTED_STRING`. |
| `majorDimension` | query | string |  | The major dimension that results should use. One of: `DIMENSION_UNSPECIFIED`, `ROWS`, `COLUMNS`. |
| `ranges` | query | string[] |  | The A1 notation or R1C1 notation of the range to retrieve values from. |
| `valueRenderOption` | query | string |  | How values should be represented in the output. One of: `FORMATTED_VALUE`, `UNFORMATTED_VALUE`, `FORMULA`. |
