# `gws sheets spreadsheets values batchUpdateByDataFilter`

Google Sheets API `v4`. Resource index: [spreadsheets.values](../spreadsheets.values.md) · syntax and flags: [shared](../../../shared.md).

### `batchUpdateByDataFilter`  ⚠️ write

Sets values in one or more ranges of a spreadsheet. For more information, see Read, write, and search metadata. The caller must specify the spreadsheet ID, a valueInputOption, and one or more DataFilterValueRanges.

```bash
gws sheets spreadsheets values batchUpdateByDataFilter --params '{"spreadsheetId": "SPREADSHEET_ID"}' --json '{…}'
```

- HTTP: `POST v4/spreadsheets/{spreadsheetId}/values:batchUpdateByDataFilter`
- Body `--json`: `BatchUpdateValuesByDataFilterRequest` — `data`, `responseValueRenderOption`, `includeValuesInResponse`, `valueInputOption`, `responseDateTimeRenderOption`
- Returns: `BatchUpdateValuesByDataFilterResponse`
- Scopes: `drive`, `drive.file`, `spreadsheets`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `spreadsheetId` | path | string | ✓ | The ID of the spreadsheet to update. |
