# `gws sheets spreadsheets developerMetadata`

Google Sheets API `v4` — resource `spreadsheets.developerMetadata`. Back to [sheets](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema sheets.spreadsheets.developerMetadata.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Returns the developer metadata with the specified ID. |
| [`search`](#search) |  | Returns all developer metadata matching the specified DataFilter. |

### `get`

Returns the developer metadata with the specified ID. The caller must specify the spreadsheet ID and the developer metadata's unique metadataId. For more information, see Read, write, and search metadata.

```bash
gws sheets spreadsheets developerMetadata get --params '{"spreadsheetId": "SPREADSHEET_ID", "metadataId": 10}'
```

- HTTP: `GET v4/spreadsheets/{spreadsheetId}/developerMetadata/{metadataId}`
- Returns: `DeveloperMetadata`
- Scopes: `drive`, `drive.file`, `spreadsheets`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `spreadsheetId` | path | string | ✓ | The ID of the spreadsheet to retrieve metadata from. |
| `metadataId` | path | integer | ✓ | The ID of the developer metadata to retrieve. |

### `search`

Returns all developer metadata matching the specified DataFilter. For more information, see Read, write, and search metadata. If the provided DataFilter represents a DeveloperMetadataLookup object, this will return all DeveloperMetadata entries selected by it.

```bash
gws sheets spreadsheets developerMetadata search --params '{"spreadsheetId": "SPREADSHEET_ID"}' --json '{…}'
```

- HTTP: `POST v4/spreadsheets/{spreadsheetId}/developerMetadata:search`
- Body `--json`: `SearchDeveloperMetadataRequest` — `dataFilters`
- Returns: `SearchDeveloperMetadataResponse`
- Scopes: `drive`, `drive.file`, `spreadsheets`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `spreadsheetId` | path | string | ✓ | The ID of the spreadsheet to retrieve metadata from. |
