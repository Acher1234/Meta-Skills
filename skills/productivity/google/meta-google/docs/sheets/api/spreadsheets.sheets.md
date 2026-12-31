# `gws sheets spreadsheets sheets`

Google Sheets API `v4` — resource `spreadsheets.sheets`. Back to [sheets](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema sheets.spreadsheets.sheets.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`copyTo`](#copyto) | ⚠️ | Copies a single sheet from a spreadsheet to another spreadsheet. |

### `copyTo`  ⚠️ write

Copies a single sheet from a spreadsheet to another spreadsheet. Returns the properties of the newly created sheet.

```bash
gws sheets spreadsheets sheets copyTo --params '{"spreadsheetId": "SPREADSHEET_ID", "sheetId": 10}' --json '{}'
```

- Output: `{"title":"…","rightToLeft":true,"hidden":true,"gridProperties":{"columnGroupControlAfter":true,"rowGroupControlAfter":true,"rowCount":1},"tabColor":{"blue":1,"red":1,"green":1}}`

| Param | Type | Req | Description |
|---|---|---|---|
| `spreadsheetId` | string | ✓ | The ID of the spreadsheet containing the sheet to copy. |
| `sheetId` | integer | ✓ | The ID of the sheet to copy. |
