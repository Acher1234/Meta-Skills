# `gws sheets spreadsheets values update`

Google Sheets API `v4`. Resource index: [spreadsheets.values](../spreadsheets.values.md) · syntax and flags: [shared](../../../shared.md).

### `update`  ⚠️ write

Sets values in a range of a spreadsheet. The caller must specify the spreadsheet ID, range, and a valueInputOption.

```bash
gws sheets spreadsheets values update --params '{"spreadsheetId": "SPREADSHEET_ID", "range": "RANGE"}' --json '{"values":[["…"]],"range":"…","majorDimension":"ROWS"}'
```

- Output: `{"updatedRange":"…","updatedCells":1,"updatedData":{"values":[["…"]],"range":"…","majorDimension":"ROWS"},"spreadsheetId":"…","updatedRows":1}`

| Param | Type | Req | Description |
|---|---|---|---|
| `spreadsheetId` | string | ✓ | The ID of the spreadsheet to update. |
| `range` | string | ✓ | The A1 notation of the values to update. |
| `includeValuesInResponse` | boolean |  | Determines if the update response should include the values of the cells that were updated. |
| `responseDateTimeRenderOption` | string |  | Determines how dates, times, and durations in the response should be rendered. One of: `SERIAL_NUMBER`, `FORMATTED_STRING`. |
| `responseValueRenderOption` | string |  | Determines how values in the response should be rendered. One of: `FORMATTED_VALUE`, `UNFORMATTED_VALUE`, `FORMULA`. |
| `valueInputOption` | string |  | How the input data should be interpreted. One of: `INPUT_VALUE_OPTION_UNSPECIFIED`, `RAW`, `USER_ENTERED`. |
