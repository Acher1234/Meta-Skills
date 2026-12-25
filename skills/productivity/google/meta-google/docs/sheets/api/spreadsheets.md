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

Applies one or more updates to the spreadsheet. Each request is validated before being applied. If any request is not valid then the entire request will fail and nothing will be applied. Some requests have replies to give you some information about how they are applied. The replies will mirror the requests.

```bash
gws sheets spreadsheets batchUpdate --params '{"spreadsheetId": "SPREADSHEET_ID"}' --json '{…}'
```

- HTTP: `POST v4/spreadsheets/{spreadsheetId}:batchUpdate`
- Body `--json`: `BatchUpdateSpreadsheetRequest` — `commentsViewMode`, `responseRanges`, `requests`, `includeSpreadsheetInResponse`, `responseIncludeGridData`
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
- Body `--json`: `Spreadsheet` — `properties`, `dataSources`, `sheets`, `comments`, `namedRanges`, `developerMetadata`, `spreadsheetId`, `commentsViewMode`, …
- Returns: `Spreadsheet`
- Scopes: `drive`, `drive.file`, `spreadsheets`

### `get`

Returns the spreadsheet at the given ID. The caller must specify the spreadsheet ID. By default, data within grids is not returned. You can include grid data in one of 2 ways: * Specify a field mask listing your desired fields using the `fields` URL parameter in HTTP * Set the includeGridData URL parameter to true.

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

Returns the spreadsheet at the given ID. The caller must specify the spreadsheet ID. For more information, see Read, write, and search metadata. This method differs from GetSpreadsheet in that it allows selecting which subsets of spreadsheet data to return by specifying a dataFilters parameter. Multiple DataFilters can be specified.

```bash
gws sheets spreadsheets getByDataFilter --params '{"spreadsheetId": "SPREADSHEET_ID"}' --json '{…}'
```

- HTTP: `POST v4/spreadsheets/{spreadsheetId}:getByDataFilter`
- Body `--json`: `GetSpreadsheetByDataFilterRequest` — `includeGridData`, `commentsViewMode`, `excludeTablesInBandedRanges`, `dataFilters`
- Returns: `Spreadsheet`
- Scopes: `drive`, `drive.file`, `spreadsheets`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `spreadsheetId` | path | string | ✓ | The spreadsheet to request. |
