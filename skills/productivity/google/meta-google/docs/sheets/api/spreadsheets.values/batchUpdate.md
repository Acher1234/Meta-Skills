# `gws sheets spreadsheets values batchUpdate`

Google Sheets API `v4`. Resource index: [spreadsheets.values](../spreadsheets.values.md) · syntax and flags: [shared](../../../shared.md).

### `batchUpdate`  ⚠️ write

Sets values in one or more ranges of a spreadsheet. The caller must specify the spreadsheet ID, a valueInputOption, and one or more ValueRanges.

```bash
gws sheets spreadsheets values batchUpdate --params '{"spreadsheetId": "SPREADSHEET_ID"}' --json '{…}'
```

- HTTP: `POST v4/spreadsheets/{spreadsheetId}/values:batchUpdate`
- Body `--json`: `BatchUpdateValuesRequest` — `valueInputOption`, `includeValuesInResponse`, `responseValueRenderOption`, `data`, `responseDateTimeRenderOption`
- Returns: `BatchUpdateValuesResponse`
- Scopes: `drive`, `drive.file`, `spreadsheets`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `spreadsheetId` | path | string | ✓ | The ID of the spreadsheet to update. |
