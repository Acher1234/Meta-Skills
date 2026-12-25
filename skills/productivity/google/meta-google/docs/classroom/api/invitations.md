# `gws classroom invitations`

Google Classroom API `v1` — resource `invitations`. Back to [classroom](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema classroom.invitations.<method>`.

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

- Output: `{}`

| Param | Type | Req | Description |
|---|---|---|---|
| `id` | string | ✓ | Identifier of the invitation to accept. |

### `create`  ⚠️ write

Creates an invitation. Only one invitation for a user and course may exist at a time. Delete and re-create an invitation to make changes. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to create invitations for this course or for access errors. * `NOT_FOUND` if the course or the user does not exist.

```bash
gws classroom invitations create --json '{"role":"STUDENT"}'
```

- Output: `{"id":"…","role":"STUDENT","userId":"…","courseId":"…"}`

### `delete`  ⚠️ write

Deletes an invitation. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to delete the requested invitation or for access errors. * `NOT_FOUND` if no invitation exists with the requested ID.

```bash
gws classroom invitations delete --params '{"id": "INVITATION_ID"}'
```

- Output: `{}`

| Param | Type | Req | Description |
|---|---|---|---|
| `id` | string | ✓ | Identifier of the invitation to delete. |

### `get`

Returns an invitation. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to view the requested invitation or for access errors. * `NOT_FOUND` if no invitation exists with the requested ID.

```bash
gws classroom invitations get --params '{"id": "INVITATION_ID"}'
```

- Output: `{"id":"…","role":"STUDENT","userId":"…","courseId":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `id` | string | ✓ | Identifier of the invitation to return. |

### `list`

Returns a list of invitations that the requesting user is permitted to view, restricted to those that match the list request. *Note:* At least one of `user_id` or `course_id` must be supplied. Both fields can be supplied. This method returns the following error codes: * `PERMISSION_DENIED` for access errors.

```bash
gws classroom invitations list
```

- Output: `{"nextPageToken":"…","invitations":[{"id":"…","role":"STUDENT","userId":"…"}]}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string |  | Restricts returned invitations to those for a course with the specified identifier. |
| `pageSize` | integer |  | Maximum number of items to return. |
| `pageToken` | string |  | nextPageToken value returned from a previous list call, indicating that the subsequent page of results should be returned. |
| `userId` | string |  | Restricts returned invitations to those for a specific user. |
