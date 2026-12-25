# Google Sheets — `gws sheets`

API `sheets` `v4` · 17 methods in 4 resources · 2 helpers · Discovery revision `20261207`

Spreadsheets, cell values and formatting. Ranges use A1 notation (`Sheet1!A1:C10`) — always single-quote JSON in bash because `!` triggers history expansion.

Syntax, flags, auth and safety rules: [shared](../shared.md).

## Common tasks

Read a range:

```bash
gws sheets +read --spreadsheet SHEET_ID --range 'Sheet1!A1:D10'
```

Append rows:

```bash
gws sheets +append --spreadsheet SHEET_ID --json-values '[["Alice", 95], ["Bob", 80]]'
```

Overwrite a range:

```bash
gws sheets spreadsheets values update --params '{"spreadsheetId": "SHEET_ID", "range": "Sheet1!A1", "valueInputOption": "USER_ENTERED"}' --json '{"values": [["Name", "Score"]]}'
```

Create a spreadsheet:

```bash
gws sheets spreadsheets create --json '{"properties": {"title": "Q1 Budget"}}'
```

List tabs:

```bash
gws sheets spreadsheets get --params '{"spreadsheetId": "SHEET_ID", "fields": "sheets.properties"}'
```

## Good to know

- Structure / formatting changes (add tab, colors, merge…) go through `spreadsheets batchUpdate`.

## Helpers (`+` commands)

Hand-written shortcuts, prefixed with `+`.

| Command | Write | What it does | Doc |
|---|---|---|---|
| `gws sheets +append` | ⚠️ | Append a row to a spreadsheet. | [helpers/append.md](helpers/append.md) |
| `gws sheets +read` |  | Read values from a spreadsheet. | [helpers/read.md](helpers/read.md) |

## API resources

Every method of the API, one file per resource (params, body, scopes, example).

| Command prefix | Methods | Doc |
|---|---|---|
| `gws sheets spreadsheets` | `batchUpdate`, `create`, `get`, `getByDataFilter` | [api/spreadsheets.md](api/spreadsheets.md) |
| `gws sheets spreadsheets developerMetadata` | `get`, `search` | [api/spreadsheets.developerMetadata.md](api/spreadsheets.developerMetadata.md) |
| `gws sheets spreadsheets sheets` | `copyTo` | [api/spreadsheets.sheets.md](api/spreadsheets.sheets.md) |
| `gws sheets spreadsheets values` | `append`, `batchClear`, `batchClearByDataFilter`, `batchGet`, `batchGetByDataFilter`, `batchUpdate`, `batchUpdateByDataFilter`, `clear`, `get`, `update` | [api/spreadsheets.values.md](api/spreadsheets.values.md) |

## Inspect from the CLI

```bash
gws sheets --help                 # resources + helpers
gws sheets <resource> --help      # methods of a resource
gws schema sheets.spreadsheets.batchUpdate   # params + body schema of one method
```
