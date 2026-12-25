# `gws classroom invitations`

Google Classroom API `v1` — resource `invitations`. Back to [classroom](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema classroom.invitations.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`accept`](#accept) | ⚠️ | Accepts an invitation, removing it and adding the invited user to the teachers or students (as appropriate) of the… |
| [`create`](#create) | ⚠️ | Creates an invitation. Only one invitation for a user and course may exist at a time. |
| [`delete`](#delete) | ⚠️ | Deletes an invitation. |
| [`get`](#get) |  | Returns an invitation. |
| [`list`](#list) |  | Returns a list of invitations that the requesting user is permitted to view, restricted to those that match the list… |

### `accept`  ⚠️ write

Accepts an invitation, removing it and adding the invited user to the teachers or students (as appropriate) of the specified course. Only the invited user may accept an invitation. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to accept the requested invitation or for access errors.

```bash
gws classroom invitations accept --params '{"id": "INVITATION_ID"}'
```

- HTTP: `POST v1/invitations/{id}:accept`
- Returns: `Empty`
- Scopes: `classroom.rosters`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `id` | path | string | ✓ | Identifier of the invitation to accept. |

### `create`  ⚠️ write

Creates an invitation. Only one invitation for a user and course may exist at a time. Delete and re-create an invitation to make changes. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to create invitations for this course or for access errors. * `NOT_FOUND` if the course or the user does not exist.

```bash
gws classroom invitations create --json '{…}'
```

- HTTP: `POST v1/invitations`
- Body `--json`: `Invitation` — `id`, `userId`, `role`, `courseId`
- Returns: `Invitation`
- Scopes: `classroom.rosters`

### `delete`  ⚠️ write

Deletes an invitation. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to delete the requested invitation or for access errors. * `NOT_FOUND` if no invitation exists with the requested ID.

```bash
gws classroom invitations delete --params '{"id": "INVITATION_ID"}'
```

- HTTP: `DELETE v1/invitations/{id}`
- Returns: `Empty`
- Scopes: `classroom.rosters`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `id` | path | string | ✓ | Identifier of the invitation to delete. |

### `get`

Returns an invitation. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to view the requested invitation or for access errors. * `NOT_FOUND` if no invitation exists with the requested ID.

```bash
gws classroom invitations get --params '{"id": "INVITATION_ID"}'
```

- HTTP: `GET v1/invitations/{id}`
- Returns: `Invitation`
- Scopes: `classroom.rosters`, `classroom.rosters.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `id` | path | string | ✓ | Identifier of the invitation to return. |

### `list`

Returns a list of invitations that the requesting user is permitted to view, restricted to those that match the list request. *Note:* At least one of `user_id` or `course_id` must be supplied. Both fields can be supplied. This method returns the following error codes: * `PERMISSION_DENIED` for access errors.

```bash
gws classroom invitations list
```

- HTTP: `GET v1/invitations`
- Returns: `ListInvitationsResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `classroom.rosters`, `classroom.rosters.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | query | string |  | Restricts returned invitations to those for a course with the specified identifier. |
| `pageSize` | query | integer |  | Maximum number of items to return. |
| `pageToken` | query | string |  | nextPageToken value returned from a previous list call, indicating that the subsequent page of results should be returned. |
| `userId` | query | string |  | Restricts returned invitations to those for a specific user. |
