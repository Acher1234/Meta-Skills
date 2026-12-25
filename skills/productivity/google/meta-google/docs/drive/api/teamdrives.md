# `gws drive teamdrives`

Google Drive API `v3` — resource `teamdrives`. Back to [drive](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema drive.teamdrives.<method>`.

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
gws drive teamdrives create --params '{"requestId": "REQUEST_ID"}' --json '{…}'
```

- HTTP: `POST teamdrives`
- Body `--json`: `TeamDrive` — `colorRgb`, `restrictions`, `backgroundImageFile`, `kind`, `backgroundImageLink`, `name`, `id`, `orgUnitId`, …
- Returns: `TeamDrive`
- Scopes: `drive`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `requestId` | query | string | ✓ | Required. An ID, such as a random UUID, which uniquely identifies this user's request for idempotent creation of a Team Drive. A repeated request by the same user and with the same request ID will avoid creating duplica… |

### `delete`  ⚠️ write

Deprecated: Use `drives.delete` instead.

```bash
gws drive teamdrives delete --params '{"teamDriveId": "TEAM_DRIVE_ID"}'
```

- HTTP: `DELETE teamdrives/{teamDriveId}`
- Scopes: `drive`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `teamDriveId` | path | string | ✓ | The ID of the Team Drive |

### `get`

Deprecated: Use `drives.get` instead.

```bash
gws drive teamdrives get --params '{"teamDriveId": "TEAM_DRIVE_ID"}'
```

- HTTP: `GET teamdrives/{teamDriveId}`
- Returns: `TeamDrive`
- Scopes: `drive`, `drive.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `teamDriveId` | path | string | ✓ | The ID of the Team Drive |
| `useDomainAdminAccess` | query | boolean |  | Issue the request as a domain administrator; if set to true, then the requester will be granted access if they are an administrator of the domain to which the Team Drive belongs. Default `false`. |

### `list`

Deprecated: Use `drives.list` instead.

```bash
gws drive teamdrives list
```

- HTTP: `GET teamdrives`
- Returns: `TeamDriveList`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `drive`, `drive.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `pageSize` | query | integer |  | Maximum number of Team Drives to return. Default `10`. |
| `pageToken` | query | string |  | Page token for Team Drives. |
| `q` | query | string |  | Query string for searching Team Drives. |
| `useDomainAdminAccess` | query | boolean |  | Issue the request as a domain administrator; if set to true, then all Team Drives of the domain in which the requester is an administrator are returned. Default `false`. |

### `update`  ⚠️ write

Deprecated: Use `drives.update` instead.

```bash
gws drive teamdrives update --params '{"teamDriveId": "TEAM_DRIVE_ID"}' --json '{…}'
```

- HTTP: `PATCH teamdrives/{teamDriveId}`
- Body `--json`: `TeamDrive` — `colorRgb`, `restrictions`, `backgroundImageFile`, `kind`, `backgroundImageLink`, `name`, `id`, `orgUnitId`, …
- Returns: `TeamDrive`
- Scopes: `drive`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `teamDriveId` | path | string | ✓ | The ID of the Team Drive |
| `useDomainAdminAccess` | query | boolean |  | Issue the request as a domain administrator; if set to true, then the requester will be granted access if they are an administrator of the domain to which the Team Drive belongs. Default `false`. |
