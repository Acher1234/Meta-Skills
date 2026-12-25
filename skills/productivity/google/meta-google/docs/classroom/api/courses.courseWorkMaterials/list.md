# `gws classroom courses courseWorkMaterials list`

Google Classroom API `v1`. Resource index: [courses.courseWorkMaterials](../courses.courseWorkMaterials.md) · syntax and flags: [shared](../../../shared.md).

### `list`

Returns a list of course work material that the requester is permitted to view. Course students may only view `PUBLISHED` course work material. Course teachers and domain administrators may view all course work material. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to access the requested course or for access errors.

```bash
gws classroom courses courseWorkMaterials list --params '{"courseId": "COURSE_ID"}'
```

- HTTP: `GET v1/courses/{courseId}/courseWorkMaterials`
- Returns: `ListCourseWorkMaterialResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `classroom.courseworkmaterials`, `classroom.courseworkmaterials.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `courseWorkMaterialStates` | query | string[] |  | Restriction on the work status to return. One of: `COURSEWORK_MATERIAL_STATE_UNSPECIFIED`, `PUBLISHED`, `DRAFT`, `DELETED`. |
| `materialDriveId` | query | string |  | Optional filtering for course work material with at least one Drive material whose ID matches the provided string. |
| `materialLink` | query | string |  | Optional filtering for course work material with at least one link material whose URL partially matches the provided string. |
| `orderBy` | query | string |  | Optional sort ordering for results. |
| `pageSize` | query | integer |  | Maximum number of items to return. |
| `pageToken` | query | string |  | nextPageToken value returned from a previous list call, indicating that the subsequent page of results should be returned. |
