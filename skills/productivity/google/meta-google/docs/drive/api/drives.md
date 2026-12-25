# `gws drive drives`

Google Drive API `v3` — resource `drives`. Back to [drive](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema drive.drives.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a shared drive. For more information, see Manage shared drives. |
| [`delete`](#delete) | ⚠️ | Permanently deletes a shared drive for which the user is an `organizer`. |
| [`get`](#get) |  | Gets a shared drive's metadata by ID. |
| [`hide`](#hide) | ⚠️ | Hides a shared drive from the default view. |
| [`list`](#list) |  | Lists the user's shared drives. |
| [`unhide`](#unhide) | ⚠️ | Restores a shared drive to the default view. |
| [`update`](#update) | ⚠️ | Updates the metadata for a shared drive. |

### `create`  ⚠️ write

Creates a shared drive. For more information, see Manage shared drives.

```bash
gws drive drives create --params '{"requestId": "REQUEST_ID"}' --json '{…}'
```

- HTTP: `POST drives`
- Body `--json`: `Drive` — `colorRgb`, `backgroundImageFile`, `orgUnitId`, `themeId`, `kind`, `capabilities`, `hidden`, `backgroundImageLink`, …
- Returns: `Drive`
- Scopes: `drive`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `requestId` | query | string | ✓ | Required. An ID, such as a random UUID, which uniquely identifies this user's request for idempotent creation of a shared drive. |

### `delete`  ⚠️ write

Permanently deletes a shared drive for which the user is an `organizer`. The shared drive cannot contain any untrashed items. For more information, see Manage shared drives.

```bash
gws drive drives delete --params '{"driveId": "DRIVE_ID"}'
```

- HTTP: `DELETE drives/{driveId}`
- Scopes: `drive`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `driveId` | path | string | ✓ | The ID of the shared drive. |
| `allowItemDeletion` | query | boolean |  | Whether any items inside the shared drive should also be deleted. Default `false`. |
| `useDomainAdminAccess` | query | boolean |  | Issue the request as a domain administrator; if set to true, then the requester will be granted access if they are an administrator of the domain to which the shared drive belongs. Default `false`. |

### `get`

Gets a shared drive's metadata by ID. For more information, see Manage shared drives.

```bash
gws drive drives get --params '{"driveId": "DRIVE_ID"}'
```

- HTTP: `GET drives/{driveId}`
- Returns: `Drive`
- Scopes: `drive`, `drive.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `driveId` | path | string | ✓ | The ID of the shared drive. |
| `useDomainAdminAccess` | query | boolean |  | Issue the request as a domain administrator; if set to true, then the requester will be granted access if they are an administrator of the domain to which the shared drive belongs. Default `false`. |

### `hide`  ⚠️ write

Hides a shared drive from the default view. For more information, see Manage shared drives.

```bash
gws drive drives hide --params '{"driveId": "DRIVE_ID"}'
```

- HTTP: `POST drives/{driveId}/hide`
- Returns: `Drive`
- Scopes: `drive`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `driveId` | path | string | ✓ | The ID of the shared drive. |

### `list`

Lists the user's shared drives. This method accepts the `q` parameter, which is a search query combining one or more search terms. For more information, see the Search for shared drives guide.

```bash
gws drive drives list
```

- HTTP: `GET drives`
- Returns: `DriveList`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `drive`, `drive.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `pageSize` | query | integer |  | The maximum number of shared drives to return. Default `10`. |
| `pageToken` | query | string |  | Page token for shared drives. |
| `q` | query | string |  | Query string for searching shared drives. |
| `useDomainAdminAccess` | query | boolean |  | Issue the request as a domain administrator; if set to true, then all shared drives of the domain in which the requester is an administrator are returned. Default `false`. |

### `unhide`  ⚠️ write

Restores a shared drive to the default view. For more information, see Manage shared drives.

```bash
gws drive drives unhide --params '{"driveId": "DRIVE_ID"}'
```

- HTTP: `POST drives/{driveId}/unhide`
- Returns: `Drive`
- Scopes: `drive`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `driveId` | path | string | ✓ | The ID of the shared drive. |

### `update`  ⚠️ write

Updates the metadata for a shared drive. For more information, see Manage shared drives.

```bash
gws drive drives update --params '{"driveId": "DRIVE_ID"}' --json '{…}'
```

- HTTP: `PATCH drives/{driveId}`
- Body `--json`: `Drive` — `colorRgb`, `backgroundImageFile`, `orgUnitId`, `themeId`, `kind`, `capabilities`, `hidden`, `backgroundImageLink`, …
- Returns: `Drive`
- Scopes: `drive`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `driveId` | path | string | ✓ | The ID of the shared drive. |
| `useDomainAdminAccess` | query | boolean |  | Issue the request as a domain administrator; if set to true, then the requester will be granted access if they are an administrator of the domain to which the shared drive belongs. Default `false`. |
