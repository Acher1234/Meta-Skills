# `gws sheets spreadsheets`

Google Sheets API `v4` — resource `spreadsheets`. Back to [sheets](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema sheets.spreadsheets.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`batchUpdate`](#batchupdate) | ⚠️ | Applies one or more updates to the spreadsheet. |
| [`create`](#create) | ⚠️ | Creates a spreadsheet, returning the newly created spreadsheet. |
| [`get`](#get) |  | Returns the spreadsheet at the given ID. |
| [`getByDataFilter`](#getbydatafilter) | ⚠️ | Returns the spreadsheet at the given ID. |

### `batchUpdate`  ⚠️ write

Applies one or more updates to the spreadsheet.

```bash
gws sheets spreadsheets batchUpdate --params '{"spreadsheetId": "SPREADSHEET_ID"}' --json '{…}'
```

- HTTP: `POST v4/spreadsheets/{spreadsheetId}:batchUpdate`
- Body `--json`: `BatchUpdateSpreadsheetRequest` — `commentsViewMode`, `responseRanges`, `responseIncludeGridData`, `includeSpreadsheetInResponse`, `requests`
- Returns: `BatchUpdateSpreadsheetResponse`
- Scopes: `drive`, `drive.file`, `spreadsheets`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `spreadsheetId` | path | string | ✓ | The spreadsheet to apply the updates to. |

### `create`  ⚠️ write

Creates a spreadsheet, returning the newly created spreadsheet.

```bash
gws sheets spreadsheets create --json '{…}'
```

- HTTP: `POST v4/spreadsheets`
- Body `--json`: `Spreadsheet` — `commentsViewMode`, `developerMetadata`, `dataSourceSchedules`, `spreadsheetUrl`, `comments`, `namedRanges`, `sheets`, `dataSources`, …
- Returns: `Spreadsheet`
- Scopes: `drive`, `drive.file`, `spreadsheets`

### `get`

Returns the spreadsheet at the given ID.

```bash
gws sheets spreadsheets get --params '{"spreadsheetId": "SPREADSHEET_ID"}'
```

- HTTP: `GET v4/spreadsheets/{spreadsheetId}`
- Returns: `Spreadsheet`
- Scopes: `drive`, `drive.file`, `drive.readonly`, `spreadsheets` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `spreadsheetId` | path | string | ✓ | The spreadsheet to request. |
| `commentsViewMode` | query | string |  | The comments view mode to apply to the spreadsheet. One of: `COMMENTS_VIEW_MODE_UNSPECIFIED`, `COMMENTS_VIEW_MODE_DEFAULT_FOR_CURRENT_ACCESS`, `COMMENTS_VIEW_MODE_OMITTED`, `COMMENTS_VIEW_MODE_INCLUDED`. |
| `excludeTablesInBandedRanges` | query | boolean |  | True if tables should be excluded in the banded ranges. |
| `includeGridData` | query | boolean |  | True if grid data should be returned. |
| `ranges` | query | string[] |  | The ranges to retrieve from the spreadsheet. |

### `getByDataFilter`  ⚠️ write

Returns the spreadsheet at the given ID.

```bash
gws sheets spreadsheets getByDataFilter --params '{"spreadsheetId": "SPREADSHEET_ID"}' --json '{…}'
```

- HTTP: `POST v4/spreadsheets/{spreadsheetId}:getByDataFilter`
- Body `--json`: `GetSpreadsheetByDataFilterRequest` — `commentsViewMode`, `includeGridData`, `dataFilters`, `excludeTablesInBandedRanges`
- Returns: `Spreadsheet`
- Scopes: `drive`, `drive.file`, `spreadsheets`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `spreadsheetId` | path | string | ✓ | The spreadsheet to request. |
