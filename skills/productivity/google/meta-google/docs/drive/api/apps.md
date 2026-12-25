# `gws drive apps`

Google Drive API `v3` — resource `apps`. Back to [drive](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema drive.apps.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Gets a specific app. For more information, see Return user info. |
| [`list`](#list) |  | Lists a user's installed apps. |

### `get`

Gets a specific app. For more information, see Return user info.

```bash
gws drive apps get --params '{"appId": "APP_ID"}'
```

- HTTP: `GET apps/{appId}`
- Returns: `App`
- Scopes: `drive`, `drive.appdata`, `drive.apps.readonly`, `drive.file` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `appId` | path | string | ✓ | The ID of the app. |

### `list`

Lists a user's installed apps. For more information, see Return user info.

```bash
gws drive apps list
```

- HTTP: `GET apps`
- Returns: `AppList`
- Scopes: `drive.apps.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `appFilterExtensions` | query | string |  | A comma-separated list of file extensions to limit returned results. Default ``. |
| `appFilterMimeTypes` | query | string |  | A comma-separated list of file extensions to limit returned results. Default ``. |
| `languageCode` | query | string |  | A language or locale code, as defined by BCP 47, with some extensions from Unicode's LDML format (http://www.unicode.org/reports/tr35/). |
