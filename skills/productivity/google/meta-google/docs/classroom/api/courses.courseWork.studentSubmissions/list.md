# `gws classroom courses courseWork studentSubmissions list`

Google Classroom API `v1`. Resource index: [courses.courseWork.studentSubmissions](../courses.courseWork.studentSubmissions.md) · syntax and flags: [shared](../../../shared.md).

### `list`

Returns a list of student submissions that the requester is permitted to view, factoring in the OAuth scopes of the request. A hyphen (`-`) may be specified as the `course_work_id` to include student submissions for multiple course work items. Course students may only view their own work. Course teachers and domain administrators may view all student submissions.

```bash
gws classroom courses courseWork studentSubmissions list --params '{"courseId": "COURSE_ID", "courseWorkId": "COURSE_WORK_ID"}'
```

- Output: `{"nextPageToken":"…","studentSubmissions":[{"id":"…","alternateLink":"…","creationTime":"2026-01-01T09:00:00Z"}]}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `courseId` | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `courseWorkId` | string | ✓ | Identifier of the student work to request. |
| `late` | string |  | Requested lateness value. If specified, returned student submissions are restricted by the requested value. One of: `LATE_VALUES_UNSPECIFIED`, `LATE_ONLY`, `NOT_LATE_ONLY`. |
| `pageSize` | integer |  | Maximum number of items to return. |
| `pageToken` | string |  | nextPageToken value returned from a previous list call, indicating that the subsequent page of results should be returned. |
| `states` | string[] |  | Requested submission states. One of: `SUBMISSION_STATE_UNSPECIFIED`, `NEW`, `CREATED`, `TURNED_IN`, `RETURNED`, `RECLAIMED_BY_STUDENT`. |
| `userId` | string |  | Optional argument to restrict returned student work to those owned by the student with the specified identifier. |
