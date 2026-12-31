# `gws sheets spreadsheets values batchUpdateByDataFilter`

Google Sheets API `v4`. Resource index: [spreadsheets.values](../spreadsheets.values.md) · syntax and flags: [shared](../../../shared.md).

### `batchUpdateByDataFilter`  ⚠️ write

Sets values in one or more ranges of a spreadsheet. For more information, see Read, write, and search metadata. The caller must specify the spreadsheet ID, a valueInputOption, and one or more DataFilterValueRanges.

```bash
gws sheets spreadsheets values batchUpdateByDataFilter --params '{"spreadsheetId": "SPREADSHEET_ID"}' --json '{"data":[{"values":[["…"]],"majorDimension":"ROWS"}],"responseValueRenderOption":"FORMATTED_VALUE","includeValuesInResponse":true,"valueInputOption":"RAW","responseDateTimeRenderOption":"SERIAL_NUMBER"}'
```

- Output: `{"totalUpdatedSheets":1,"totalUpdatedRows":1,"spreadsheetId":"…","totalUpdatedCells":1,"responses":[{"updatedRange":"…","updatedCells":1,"updatedColumns":1}]}`

| Param | Type | Req | Description |
|---|---|---|---|
| `spreadsheetId` | string | ✓ | The ID of the spreadsheet to update. |
