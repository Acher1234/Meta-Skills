# `gws classroom courses studentGroups studentGroupMembers`

Google Classroom API `v1` — resource `courses.studentGroups.studentGroupMembers`. Back to [classroom](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema classroom.courses.studentGroups.studentGroupMembers.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a student group member for a student group. |
| [`delete`](#delete) | ⚠️ | Deletes a student group member. |
| [`list`](#list) |  | Returns a list of students in a group. |

### `create`  ⚠️ write

Creates a student group member for a student group.

```bash
gws classroom courses studentGroups studentGroupMembers create --params '{"courseId": "COURSE_ID", "studentGroupId": "STUDENT_GROUP_ID"}' --json '{…}'
```

- HTTP: `POST v1/courses/{courseId}/studentGroups/{studentGroupId}/studentGroupMembers`
- Body `--json`: `StudentGroupMember` — `studentGroupId`, `userId`, `courseId`
- Returns: `StudentGroupMember`
- Scopes: `classroom.rosters`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Required. The identifier of the course. |
| `studentGroupId` | path | string | ✓ | Required. The identifier of the student group. |

### `delete`  ⚠️ write

Deletes a student group member.

```bash
gws classroom courses studentGroups studentGroupMembers delete --params '{"courseId": "COURSE_ID", "studentGroupId": "STUDENT_GROUP_ID", "userId": "USER_ID"}'
```

- HTTP: `DELETE v1/courses/{courseId}/studentGroups/{studentGroupId}/studentGroupMembers/{userId}`
- Returns: `Empty`
- Scopes: `classroom.rosters`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Required. The identifier of the course containing the relevant student group. |
| `studentGroupId` | path | string | ✓ | Required. The identifier of the student group containing the student group member to delete. |
| `userId` | path | string | ✓ | Required. The identifier of the student group member to delete. |

### `list`

Returns a list of students in a group.

```bash
gws classroom courses studentGroups studentGroupMembers list --params '{"courseId": "COURSE_ID", "studentGroupId": "STUDENT_GROUP_ID"}'
```

- HTTP: `GET v1/courses/{courseId}/studentGroups/{studentGroupId}/studentGroupMembers`
- Returns: `ListStudentGroupMembersResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `classroom.rosters`, `classroom.rosters.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Required. The identifier of the course. |
| `studentGroupId` | path | string | ✓ | Required. The identifier of the student group. |
| `pageSize` | query | integer |  | Maximum number of items to return. |
| `pageToken` | query | string |  | nextPageToken value returned from a previous list call, indicating that the subsequent page of results should be returned. |
