# `gws sheets spreadsheets values batchUpdate`

Google Sheets API `v4`. Resource index: [spreadsheets.values](../spreadsheets.values.md) · syntax and flags: [shared](../../../shared.md).

### `batchUpdate`  ⚠️ write

Sets values in one or more ranges of a spreadsheet. The caller must specify the spreadsheet ID, a valueInputOption, and one or more ValueRanges.

```bash
gws sheets spreadsheets values batchUpdate --params '{"spreadsheetId": "SPREADSHEET_ID"}' --json '{"valueInputOption":"RAW","includeValuesInResponse":true,"responseValueRenderOption":"FORMATTED_VALUE","data":[{"values":[["…"]],"range":"…","majorDimension":"ROWS"}],"responseDateTimeRenderOption":"SERIAL_NUMBER"}'
```

- Output: `{"totalUpdatedCells":1,"spreadsheetId":"…","totalUpdatedSheets":1,"totalUpdatedRows":1,"totalUpdatedColumns":1}`

| Param | Type | Req | Description |
|---|---|---|---|
| `spreadsheetId` | string | ✓ | The ID of the spreadsheet to update. |
