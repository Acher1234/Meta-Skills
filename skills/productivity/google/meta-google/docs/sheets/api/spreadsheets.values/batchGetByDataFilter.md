# `gws sheets spreadsheets values batchGetByDataFilter`

Google Sheets API `v4`. Resource index: [spreadsheets.values](../spreadsheets.values.md) · syntax and flags: [shared](../../../shared.md).

### `batchGetByDataFilter`

Returns one or more ranges of values that match the specified data filters. For more information, see Read, write, and search metadata. The caller must specify the spreadsheet ID and one or more DataFilters. Ranges that match any of the data filters in the request will be returned.

```bash
gws sheets spreadsheets values batchGetByDataFilter --params '{"spreadsheetId": "SPREADSHEET_ID"}' --json '{"majorDimension":"ROWS","dataFilters":[{"a1Range":"…"}],"dateTimeRenderOption":"SERIAL_NUMBER","valueRenderOption":"FORMATTED_VALUE"}'
```

- Output: `{"spreadsheetId":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `spreadsheetId` | string | ✓ | The ID of the spreadsheet to retrieve data from. |
