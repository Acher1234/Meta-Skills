# `gws classroom courses courseWork studentSubmissions list`

Google Classroom API `v1`. Resource index: [courses.courseWork.studentSubmissions](../courses.courseWork.studentSubmissions.md) · syntax and flags: [shared](../../../shared.md).

### `list`

Returns a list of student submissions that the requester is permitted to view, factoring in the OAuth scopes of the request. A hyphen (`-`) may be specified as the `course_work_id` to include student submissions for multiple course work items. Course students may only view their own work. Course teachers and domain administrators may view all student submissions.

```bash
gws classroom courses courseWork studentSubmissions list --params '{"courseId": "COURSE_ID", "courseWorkId": "COURSE_WORK_ID"}'
```

- HTTP: `GET v1/courses/{courseId}/courseWork/{courseWorkId}/studentSubmissions`
- Returns: `ListStudentSubmissionsResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `classroom.coursework.me`, `classroom.coursework.me.readonly`, `classroom.coursework.students`, `classroom.coursework.students.readonly` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `courseWorkId` | path | string | ✓ | Identifier of the student work to request. |
| `late` | query | string |  | Requested lateness value. If specified, returned student submissions are restricted by the requested value. One of: `LATE_VALUES_UNSPECIFIED`, `LATE_ONLY`, `NOT_LATE_ONLY`. |
| `pageSize` | query | integer |  | Maximum number of items to return. |
| `pageToken` | query | string |  | nextPageToken value returned from a previous list call, indicating that the subsequent page of results should be returned. |
| `states` | query | string[] |  | Requested submission states. One of: `SUBMISSION_STATE_UNSPECIFIED`, `NEW`, `CREATED`, `TURNED_IN`, `RETURNED`, `RECLAIMED_BY_STUDENT`. |
| `userId` | query | string |  | Optional argument to restrict returned student work to those owned by the student with the specified identifier. |
