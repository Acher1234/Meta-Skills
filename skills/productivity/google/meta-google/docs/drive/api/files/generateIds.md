# `gws drive files generateIds`

Google Drive API `v3`. Resource index: [files](../files.md) · syntax and flags: [shared](../../../shared.md).

### `generateIds`

Generates a set of file IDs which can be provided in create or copy requests. For more information, see Create and manage files.

```bash
gws drive files generateIds
```

- HTTP: `GET files/generateIds`
- Returns: `GeneratedIds`
- Scopes: `drive`, `drive.appdata`, `drive.file`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `count` | query | integer |  | The number of IDs to return. Default `10`. |
| `space` | query | string |  | The space in which the IDs can be used to create files. Default `drive`. |
| `type` | query | string |  | The type of items which the IDs can be used for. Default `files`. |
