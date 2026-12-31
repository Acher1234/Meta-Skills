# `gws drive teamdrives`

Google Drive API `v3` — resource `teamdrives`. Back to [drive](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema drive.teamdrives.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Deprecated: Use `drives.create` instead. |
| [`delete`](#delete) | ⚠️ | Deprecated: Use `drives.delete` instead. |
| [`get`](#get) |  | Deprecated: Use `drives.get` instead. |
| [`list`](#list) |  | Deprecated: Use `drives.list` instead. |
| [`update`](#update) | ⚠️ | Deprecated: Use `drives.update` instead. |

### `create`  ⚠️ write

Deprecated: Use `drives.create` instead.

```bash
gws drive teamdrives create --params '{"requestId": "REQUEST_ID"}' --json '{"name":"…","capabilities":{"canChangeDomainUsersOnlyRestriction":true,"canTrashChildren":true,"canResetTeamDriveRestrictions":true},"backgroundImageLink":"…","restrictions":{"teamMembersOnly":true,"sharingFoldersRequiresOrganizerPermission":true,"adminManagedRestrictions":true},"colorRgb":"…"}'
```

- Output: `{"id":"…","name":"…","themeId":"…","capabilities":{"canChangeDomainUsersOnlyRestriction":true,"canTrashChildren":true,"canResetTeamDriveRestrictions":true},"backgroundImageLink":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `requestId` | string | ✓ | Required. An ID, such as a random UUID, which uniquely identifies this user's request for idempotent creation of a Team Drive. |

### `delete`  ⚠️ write

Deprecated: Use `drives.delete` instead.

```bash
gws drive teamdrives delete --params '{"teamDriveId": "TEAM_DRIVE_ID"}'
```


| Param | Type | Req | Description |
|---|---|---|---|
| `teamDriveId` | string | ✓ | The ID of the Team Drive |

### `get`

Deprecated: Use `drives.get` instead.

```bash
gws drive teamdrives get --params '{"teamDriveId": "TEAM_DRIVE_ID"}'
```

- Output: `{"id":"…","name":"…","themeId":"…","capabilities":{"canChangeDomainUsersOnlyRestriction":true,"canTrashChildren":true,"canResetTeamDriveRestrictions":true},"backgroundImageLink":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `teamDriveId` | string | ✓ | The ID of the Team Drive |
| `useDomainAdminAccess` | boolean |  | Issue the request as a domain administrator; if set to true, then the requester will be granted access if they are an administrator of the domain to which the Team Drive belongs. Default `false`. |

### `list`

Deprecated: Use `drives.list` instead.

```bash
gws drive teamdrives list
```

- Output: `{"nextPageToken":"…","teamDrives":[{"id":"…","name":"…","themeId":"…"}]}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `pageSize` | integer |  | Maximum number of Team Drives to return. Default `10`. |
| `pageToken` | string |  | Page token for Team Drives. |
| `q` | string |  | Query string for searching Team Drives. |
| `useDomainAdminAccess` | boolean |  | Issue the request as a domain administrator; if set to true, then all Team Drives of the domain in which the requester is an administrator are returned. Default `false`. |

### `update`  ⚠️ write

Deprecated: Use `drives.update` instead.

```bash
gws drive teamdrives update --params '{"teamDriveId": "TEAM_DRIVE_ID"}' --json '{"name":"…","capabilities":{"canChangeDomainUsersOnlyRestriction":true,"canTrashChildren":true,"canResetTeamDriveRestrictions":true},"backgroundImageLink":"…","restrictions":{"teamMembersOnly":true,"sharingFoldersRequiresOrganizerPermission":true,"adminManagedRestrictions":true},"colorRgb":"…"}'
```

- Output: `{"id":"…","name":"…","themeId":"…","capabilities":{"canChangeDomainUsersOnlyRestriction":true,"canTrashChildren":true,"canResetTeamDriveRestrictions":true},"backgroundImageLink":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `teamDriveId` | string | ✓ | The ID of the Team Drive |
| `useDomainAdminAccess` | boolean |  | Issue the request as a domain administrator; if set to true, then the requester will be granted access if they are an administrator of the domain to which the Team Drive belongs. Default `false`. |
