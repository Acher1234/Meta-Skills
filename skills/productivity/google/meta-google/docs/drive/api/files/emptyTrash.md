# `gws drive files emptyTrash`

Google Drive API `v3`. Resource index: [files](../files.md) · syntax and flags: [shared](../../../shared.md).

### `emptyTrash`  ⚠️ write

Permanently deletes all of the user's trashed files. For more information, see Trash or delete files and folders.

```bash
gws drive files emptyTrash
```

- HTTP: `DELETE files/trash`
- Scopes: `drive`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `driveId` | query | string |  | If set, empties the trash of the provided shared drive. |
| `enforceSingleParent` | query | boolean |  | Deprecated: If an item isn't in a shared drive and its last parent is deleted but the item itself isn't, the item will be placed under its owner's root. Default `false`. |
