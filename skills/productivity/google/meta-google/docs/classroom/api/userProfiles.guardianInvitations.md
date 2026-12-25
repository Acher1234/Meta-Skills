# `gws classroom userProfiles guardianInvitations`

Google Classroom API `v1` — resource `userProfiles.guardianInvitations`. Back to [classroom](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema classroom.userProfiles.guardianInvitations.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a guardian invitation, and sends an email to the guardian asking them to confirm that they are the student's… |
| [`get`](#get) |  | Returns a specific guardian invitation. |
| [`list`](#list) |  | Returns a list of guardian invitations that the requesting user is permitted to view, filtered by the parameters… |
| [`patch`](#patch) | ⚠️ | Modifies a guardian invitation. |

### `create`  ⚠️ write

Creates a guardian invitation, and sends an email to the guardian asking them to confirm that they are the student's guardian. Once the guardian accepts the invitation, their `state` will change to `COMPLETED` and they will start receiving guardian notifications. A `Guardian` resource will also be created to represent the active guardian.

```bash
gws classroom userProfiles guardianInvitations create --params '{"studentId": "STUDENT_ID"}' --json '{"invitedEmailAddress":"…","state":"PENDING"}'
```

- Output: `{"studentId":"…","creationTime":"2026-01-01T09:00:00Z","invitedEmailAddress":"…","invitationId":"…","state":"PENDING"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `studentId` | string | ✓ | ID of the student (in standard format) |

### `get`

Returns a specific guardian invitation. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to view guardian invitations for the student identified by the `student_id`, if guardians are not enabled for the domain in question, or for other access errors.

```bash
gws classroom userProfiles guardianInvitations get --params '{"studentId": "STUDENT_ID", "invitationId": "INVITATION_ID"}'
```

- Output: `{"studentId":"…","creationTime":"2026-01-01T09:00:00Z","invitedEmailAddress":"…","invitationId":"…","state":"PENDING"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `studentId` | string | ✓ | The ID of the student whose guardian invitation is being requested. |
| `invitationId` | string | ✓ | The `id` field of the `GuardianInvitation` being requested. |

### `list`

Returns a list of guardian invitations that the requesting user is permitted to view, filtered by the parameters provided.

```bash
gws classroom userProfiles guardianInvitations list --params '{"studentId": "STUDENT_ID"}'
```

- Output: `{"guardianInvitations":[{"studentId":"…","creationTime":"2026-01-01T09:00:00Z","invitedEmailAddress":"…"}],"nextPageToken":"…"}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `studentId` | string | ✓ | The ID of the student whose guardian invitations are to be returned. |
| `invitedEmailAddress` | string |  | If specified, only results with the specified `invited_email_address` are returned. |
| `pageSize` | integer |  | Maximum number of items to return. |
| `pageToken` | string |  | nextPageToken value returned from a previous list call, indicating that the subsequent page of results should be returned. |
| `states` | string[] |  | If specified, only results with the specified `state` values are returned. One of: `GUARDIAN_INVITATION_STATE_UNSPECIFIED`, `PENDING`, `COMPLETE`. |

### `patch`  ⚠️ write

Modifies a guardian invitation. Currently, the only valid modification is to change the `state` from `PENDING` to `COMPLETE`. This has the effect of withdrawing the invitation. This method returns the following error codes: * `PERMISSION_DENIED` if the current user does not have permission to manage guardians, if guardians are not enabled for the domain in question or for other access errors.

```bash
gws classroom userProfiles guardianInvitations patch --params '{"studentId": "STUDENT_ID", "invitationId": "INVITATION_ID"}' --json '{"invitedEmailAddress":"…","state":"PENDING"}'
```

- Output: `{"studentId":"…","creationTime":"2026-01-01T09:00:00Z","invitedEmailAddress":"…","invitationId":"…","state":"PENDING"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `studentId` | string | ✓ | The ID of the student whose guardian invitation is to be modified. |
| `invitationId` | string | ✓ | The `id` field of the `GuardianInvitation` to be modified. |
| `updateMask` | string |  | Mask that identifies which fields on the course to update. |
