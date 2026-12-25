# `gws sheets spreadsheets values get`

Google Sheets API `v4`. Resource index: [spreadsheets.values](../spreadsheets.values.md) · syntax and flags: [shared](../../../shared.md).

### `get`

Returns a range of values from a spreadsheet. The caller must specify the spreadsheet ID and a range.

```bash
gws sheets spreadsheets values get --params '{"spreadsheetId": "SPREADSHEET_ID", "range": "RANGE"}'
```

- Output: `{"values":[["…"]],"range":"…","majorDimension":"ROWS"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `spreadsheetId` | string | ✓ | The ID of the spreadsheet to retrieve data from. |
| `range` | string | ✓ | The A1 notation or R1C1 notation of the range to retrieve values from. |
| `dateTimeRenderOption` | string |  | How dates, times, and durations should be represented in the output. One of: `SERIAL_NUMBER`, `FORMATTED_STRING`. |
| `majorDimension` | string |  | The major dimension that results should use. One of: `DIMENSION_UNSPECIFIED`, `ROWS`, `COLUMNS`. |
| `valueRenderOption` | string |  | How values should be represented in the output. One of: `FORMATTED_VALUE`, `UNFORMATTED_VALUE`, `FORMULA`. |
