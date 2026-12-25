# `gws drive files generateIds`

Google Drive API `v3`. Resource index: [files](../files.md) · syntax and flags: [shared](../../../shared.md).

### `generateIds`

Generates a set of file IDs which can be provided in create or copy requests. For more information, see Create and manage files.

```bash
gws drive files generateIds
```

- Output: `{"space":"…","ids":["…"]}`

| Param | Type | Req | Description |
|---|---|---|---|
| `count` | integer |  | The number of IDs to return. Default `10`. |
| `space` | string |  | The space in which the IDs can be used to create files. Default `drive`. |
| `type` | string |  | The type of items which the IDs can be used for. Default `files`. |
