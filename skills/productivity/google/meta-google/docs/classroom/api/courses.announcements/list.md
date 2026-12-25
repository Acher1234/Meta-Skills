# `gws classroom courses announcements list`

Google Classroom API `v1`. Resource index: [courses.announcements](../courses.announcements.md) · syntax and flags: [shared](../../../shared.md).

### `list`

Returns a list of announcements that the requester is permitted to view. Course students may only view `PUBLISHED` announcements. Course teachers and domain administrators may view all announcements. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to access the requested course or for access errors.

```bash
gws classroom courses announcements list --params '{"courseId": "COURSE_ID"}'
```

- HTTP: `GET v1/courses/{courseId}/announcements`
- Returns: `ListAnnouncementsResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `classroom.announcements`, `classroom.announcements.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `announcementStates` | query | string[] |  | Restriction on the `state` of announcements returned. One of: `ANNOUNCEMENT_STATE_UNSPECIFIED`, `PUBLISHED`, `DRAFT`, `DELETED`. |
| `orderBy` | query | string |  | Optional sort ordering for results. |
| `pageSize` | query | integer |  | Maximum number of items to return. |
| `pageToken` | query | string |  | nextPageToken value returned from a previous list call, indicating that the subsequent page of results should be returned. |
