# `gws classroom userProfiles guardians`

Google Classroom API `v1` — resource `userProfiles.guardians`. Back to [classroom](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema classroom.userProfiles.guardians.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`delete`](#delete) | ⚠️ | Deletes a guardian. |
| [`get`](#get) |  | Returns a specific guardian. |
| [`list`](#list) |  | Returns a list of guardians that the requesting user is permitted to view, restricted to those that match the request. |

### `delete`  ⚠️ write

Deletes a guardian. The guardian will no longer receive guardian notifications and the guardian will no longer be accessible via the API.

```bash
gws classroom userProfiles guardians delete --params '{"studentId": "STUDENT_ID", "guardianId": "GUARDIAN_ID"}'
```

- Output: `{}`

| Param | Type | Req | Description |
|---|---|---|---|
| `studentId` | string | ✓ | The student whose guardian is to be deleted. |
| `guardianId` | string | ✓ | The `id` field from a `Guardian`. |

### `get`

Returns a specific guardian. This method returns the following error codes: * `PERMISSION_DENIED` if no user that matches the provided `student_id` is visible to the requesting user, if the requesting user is not permitted to view guardian information for the student identified by the `student_id`, if guardians are not enabled for the domain in question, or for other access errors.

```bash
gws classroom userProfiles guardians get --params '{"studentId": "STUDENT_ID", "guardianId": "GUARDIAN_ID"}'
```

- Output: `{"guardianId":"…","invitedEmailAddress":"…","guardianProfile":{"id":"…","emailAddress":"…","verifiedTeacher":true},"studentId":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `studentId` | string | ✓ | The student whose guardian is being requested. |
| `guardianId` | string | ✓ | The `id` field from a `Guardian`. |

### `list`

Returns a list of guardians that the requesting user is permitted to view, restricted to those that match the request. To list guardians for any student that the requesting user may view guardians for, use the literal character `-` for the student ID.

```bash
gws classroom userProfiles guardians list --params '{"studentId": "STUDENT_ID"}'
```

- Output: `{"guardians":[{"guardianId":"…","invitedEmailAddress":"…","studentId":"…"}],"nextPageToken":"…"}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `studentId` | string | ✓ | Filter results by the student who the guardian is linked to. |
| `invitedEmailAddress` | string |  | Filter results by the email address that the original invitation was sent to, resulting in this guardian link. |
| `pageSize` | integer |  | Maximum number of items to return. |
| `pageToken` | string |  | nextPageToken value returned from a previous list call, indicating that the subsequent page of results should be returned. |
