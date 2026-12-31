# `gws sheets spreadsheets values batchGet`

Google Sheets API `v4`. Resource index: [spreadsheets.values](../spreadsheets.values.md) · syntax and flags: [shared](../../../shared.md).

### `batchGet`

Returns one or more ranges of values from a spreadsheet. The caller must specify the spreadsheet ID and one or more ranges.

```bash
gws sheets spreadsheets values batchGet --params '{"spreadsheetId": "SPREADSHEET_ID"}'
```

- Output: `{"valueRanges":[{"values":[["…"]],"range":"…","majorDimension":"ROWS"}],"spreadsheetId":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `spreadsheetId` | string | ✓ | The ID of the spreadsheet to retrieve data from. |
| `dateTimeRenderOption` | string |  | How dates, times, and durations should be represented in the output. One of: `SERIAL_NUMBER`, `FORMATTED_STRING`. |
| `majorDimension` | string |  | The major dimension that results should use. One of: `DIMENSION_UNSPECIFIED`, `ROWS`, `COLUMNS`. |
| `ranges` | string[] |  | The A1 notation or R1C1 notation of the range to retrieve values from. |
| `valueRenderOption` | string |  | How values should be represented in the output. One of: `FORMATTED_VALUE`, `UNFORMATTED_VALUE`, `FORMULA`. |
