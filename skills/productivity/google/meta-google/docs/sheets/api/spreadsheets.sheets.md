# `gws sheets spreadsheets sheets`

Google Sheets API `v4` — resource `spreadsheets.sheets`. Back to [sheets](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema sheets.spreadsheets.sheets.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`copyTo`](#copyto) | ⚠️ | Copies a single sheet from a spreadsheet to another spreadsheet. |

### `copyTo`  ⚠️ write

Copies a single sheet from a spreadsheet to another spreadsheet. Returns the properties of the newly created sheet.

```bash
gws sheets spreadsheets sheets copyTo --params '{"spreadsheetId": "SPREADSHEET_ID", "sheetId": 10}' --json '{…}'
```

- HTTP: `POST v4/spreadsheets/{spreadsheetId}/sheets/{sheetId}:copyTo`
- Body `--json`: `CopySheetToAnotherSpreadsheetRequest` — `destinationSpreadsheetId`
- Returns: `SheetProperties`
- Scopes: `drive`, `drive.file`, `spreadsheets`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `spreadsheetId` | path | string | ✓ | The ID of the spreadsheet containing the sheet to copy. |
| `sheetId` | path | integer | ✓ | The ID of the sheet to copy. |
