# `gws classroom userProfiles guardians`

Google Classroom API `v1` — resource `userProfiles.guardians`. Back to [classroom](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema classroom.userProfiles.guardians.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`delete`](#delete) | ⚠️ | Deletes a guardian. The guardian will no longer receive guardian notifications and the guardian will no longer be acces… |
| [`get`](#get) |  | Returns a specific guardian. |
| [`list`](#list) |  | Returns a list of guardians that the requesting user is permitted to view, restricted to those that match the request. |

### `delete`  ⚠️ write

Deletes a guardian. The guardian will no longer receive guardian notifications and the guardian will no longer be accessible via the API. This method returns the following error codes: * `PERMISSION_DENIED` if no user that matches the provided `student_id` is visible to the requesting user, if the requesting user is not permitted to manage guardians for the student identified by the `student_id`,…

```bash
gws classroom userProfiles guardians delete --params '{"studentId": "STUDENT_ID", "guardianId": "GUARDIAN_ID"}'
```

- HTTP: `DELETE v1/userProfiles/{studentId}/guardians/{guardianId}`
- Returns: `Empty`
- Scopes: `classroom.guardianlinks.students`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `studentId` | path | string | ✓ | The student whose guardian is to be deleted. |
| `guardianId` | path | string | ✓ | The `id` field from a `Guardian`. |

### `get`

Returns a specific guardian.

```bash
gws classroom userProfiles guardians get --params '{"studentId": "STUDENT_ID", "guardianId": "GUARDIAN_ID"}'
```

- HTTP: `GET v1/userProfiles/{studentId}/guardians/{guardianId}`
- Returns: `Guardian`
- Scopes: `classroom.guardianlinks.me.readonly`, `classroom.guardianlinks.students`, `classroom.guardianlinks.students.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `studentId` | path | string | ✓ | The student whose guardian is being requested. |
| `guardianId` | path | string | ✓ | The `id` field from a `Guardian`. |

### `list`

Returns a list of guardians that the requesting user is permitted to view, restricted to those that match the request.

```bash
gws classroom userProfiles guardians list --params '{"studentId": "STUDENT_ID"}'
```

- HTTP: `GET v1/userProfiles/{studentId}/guardians`
- Returns: `ListGuardiansResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `classroom.guardianlinks.me.readonly`, `classroom.guardianlinks.students`, `classroom.guardianlinks.students.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `studentId` | path | string | ✓ | Filter results by the student who the guardian is linked to. |
| `invitedEmailAddress` | query | string |  | Filter results by the email address that the original invitation was sent to, resulting in this guardian link. |
| `pageSize` | query | integer |  | Maximum number of items to return. |
| `pageToken` | query | string |  | nextPageToken value returned from a previous list call, indicating that the subsequent page of results should be returned. |
