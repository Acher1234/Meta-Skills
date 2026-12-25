# `gws sheets spreadsheets values append`

Google Sheets API `v4`. Resource index: [spreadsheets.values](../spreadsheets.values.md) · syntax and flags: [shared](../../../shared.md).

### `append`  ⚠️ write

Appends values to a spreadsheet. The input range is used to search for existing data and find a "table" within that range. Values will be appended to the next row of the table, starting with the first column of the table. See the guide and sample code for specific details of how tables are detected and data is appended. The caller must specify the spreadsheet ID, range, and a valueInputOption.

```bash
gws sheets spreadsheets values append --params '{"spreadsheetId": "SPREADSHEET_ID", "range": "RANGE"}' --json '{"values":[["…"]],"range":"…","majorDimension":"ROWS"}'
```

- Output: `{"updates":{"updatedRange":"…","updatedCells":1,"spreadsheetId":"…"},"tableRange":"…","spreadsheetId":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `spreadsheetId` | string | ✓ | The ID of the spreadsheet to update. |
| `range` | string | ✓ | The A1 notation of a range to search for a logical table of data. |
| `includeValuesInResponse` | boolean |  | Determines if the update response should include the values of the cells that were appended. |
| `insertDataOption` | string |  | How the input data should be inserted. One of: `OVERWRITE`, `INSERT_ROWS`. |
| `responseDateTimeRenderOption` | string |  | Determines how dates, times, and durations in the response should be rendered. One of: `SERIAL_NUMBER`, `FORMATTED_STRING`. |
| `responseValueRenderOption` | string |  | Determines how values in the response should be rendered. One of: `FORMATTED_VALUE`, `UNFORMATTED_VALUE`, `FORMULA`. |
| `valueInputOption` | string |  | How the input data should be interpreted. One of: `INPUT_VALUE_OPTION_UNSPECIFIED`, `RAW`, `USER_ENTERED`. |
