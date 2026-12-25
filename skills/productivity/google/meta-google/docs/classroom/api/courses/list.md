# `gws classroom courses list`

Google Classroom API `v1`. Resource index: [courses](../courses.md) · syntax and flags: [shared](../../../shared.md).

### `list`

Returns a list of courses that the requesting user is permitted to view, restricted to those that match the request. Returned courses are ordered by creation time, with the most recently created coming first. This method returns the following error codes: * `PERMISSION_DENIED` for access errors. * `INVALID_ARGUMENT` if the query argument is malformed.

```bash
gws classroom courses list
```

- HTTP: `GET v1/courses`
- Returns: `ListCoursesResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `classroom.courses`, `classroom.courses.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseStates` | query | string[] |  | Restricts returned courses to those in one of the specified states. One of: `COURSE_STATE_UNSPECIFIED`, `ACTIVE`, `ARCHIVED`, `PROVISIONED`, `DECLINED`, `SUSPENDED`. |
| `pageSize` | query | integer |  | Maximum number of items to return. |
| `pageToken` | query | string |  | nextPageToken value returned from a previous list call, indicating that the subsequent page of results should be returned. |
| `studentId` | query | string |  | Restricts returned courses to those having a student with the specified identifier. |
| `teacherId` | query | string |  | Restricts returned courses to those having a teacher with the specified identifier. |
