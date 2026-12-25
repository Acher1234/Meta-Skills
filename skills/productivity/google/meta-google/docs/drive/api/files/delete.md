# `gws drive files delete`

Google Drive API `v3`. Resource index: [files](../files.md) · syntax and flags: [shared](../../../shared.md).

### `delete`  ⚠️ write

Permanently deletes a file owned by the user without moving it to the trash. For more information, see Trash or delete files and folders. If the file belongs to a shared drive, the user must be an `organizer` on the parent folder. If the target is a folder, all descendants owned by the user are also deleted.

```bash
gws drive files delete --params '{"fileId": "FILE_ID"}'
```


| Param | Type | Req | Description |
|---|---|---|---|
| `fileId` | string | ✓ | The ID of the file. |
| `enforceSingleParent` | boolean |  | Deprecated: If an item isn't in a shared drive and its last parent is deleted but the item itself isn't, the item will be placed under its owner's root. Default `false`. |
| `supportsAllDrives` | boolean |  | Whether the requesting application supports both My Drives and shared drives. Default `false`. |
| `supportsTeamDrives` | boolean |  | Deprecated: Use `supportsAllDrives` instead. Default `false`. |
