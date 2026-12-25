# `gws sheets spreadsheets values update`

Google Sheets API `v4`. Resource index: [spreadsheets.values](../spreadsheets.values.md) · syntax and flags: [shared](../../../shared.md).

### `update`  ⚠️ write

Sets values in a range of a spreadsheet. The caller must specify the spreadsheet ID, range, and a valueInputOption.

```bash
gws sheets spreadsheets values update --params '{"spreadsheetId": "SPREADSHEET_ID", "range": "RANGE"}' --json '{…}'
```

- HTTP: `PUT v4/spreadsheets/{spreadsheetId}/values/{range}`
- Body `--json`: `ValueRange` — `range`, `majorDimension`, `values`
- Returns: `UpdateValuesResponse`
- Scopes: `drive`, `drive.file`, `spreadsheets`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `spreadsheetId` | path | string | ✓ | The ID of the spreadsheet to update. |
| `range` | path | string | ✓ | The A1 notation of the values to update. |
| `includeValuesInResponse` | query | boolean |  | Determines if the update response should include the values of the cells that were updated. |
| `responseDateTimeRenderOption` | query | string |  | Determines how dates, times, and durations in the response should be rendered. One of: `SERIAL_NUMBER`, `FORMATTED_STRING`. |
| `responseValueRenderOption` | query | string |  | Determines how values in the response should be rendered. One of: `FORMATTED_VALUE`, `UNFORMATTED_VALUE`, `FORMULA`. |
| `valueInputOption` | query | string |  | How the input data should be interpreted. One of: `INPUT_VALUE_OPTION_UNSPECIFIED`, `RAW`, `USER_ENTERED`. |
