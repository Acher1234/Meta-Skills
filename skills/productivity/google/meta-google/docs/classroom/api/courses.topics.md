# `gws classroom courses topics`

Google Classroom API `v1` — resource `courses.topics`. Back to [classroom](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema classroom.courses.topics.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a topic. |
| [`delete`](#delete) | ⚠️ | Deletes a topic. |
| [`get`](#get) |  | Returns a topic. |
| [`list`](#list) |  | Returns the list of topics that the requester is permitted to view. |
| [`patch`](#patch) | ⚠️ | Updates one or more fields of a topic. |

### `create`  ⚠️ write

Creates a topic. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to access the requested course, create a topic in the requested course, or for access errors. * `INVALID_ARGUMENT` if the request is malformed. * `ALREADY_EXISTS` if there exists a topic in the course with the same name.

```bash
gws classroom courses topics create --params '{"courseId": "COURSE_ID"}' --json '{…}'
```

- HTTP: `POST v1/courses/{courseId}/topics`
- Body `--json`: `Topic` — `courseId`, `name`, `updateTime`, `topicId`
- Returns: `Topic`
- Scopes: `classroom.topics`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |

### `delete`  ⚠️ write

Deletes a topic. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not allowed to delete the requested topic or for access errors. * `FAILED_PRECONDITION` if the requested topic has already been deleted. * `NOT_FOUND` if no course or topic exists with the requested ID.

```bash
gws classroom courses topics delete --params '{"courseId": "COURSE_ID", "id": "TOPIC_ID"}'
```

- HTTP: `DELETE v1/courses/{courseId}/topics/{id}`
- Returns: `Empty`
- Scopes: `classroom.topics`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `id` | path | string | ✓ | Identifier of the topic to delete. |

### `get`

Returns a topic. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to access the requested course or topic, or for access errors. * `INVALID_ARGUMENT` if the request is malformed. * `NOT_FOUND` if the requested course or topic does not exist.

```bash
gws classroom courses topics get --params '{"courseId": "COURSE_ID", "id": "TOPIC_ID"}'
```

- HTTP: `GET v1/courses/{courseId}/topics/{id}`
- Returns: `Topic`
- Scopes: `classroom.topics`, `classroom.topics.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. |
| `id` | path | string | ✓ | Identifier of the topic. |

### `list`

Returns the list of topics that the requester is permitted to view. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting user is not permitted to access the requested course or for access errors. * `INVALID_ARGUMENT` if the request is malformed. * `NOT_FOUND` if the requested course does not exist.

```bash
gws classroom courses topics list --params '{"courseId": "COURSE_ID"}'
```

- HTTP: `GET v1/courses/{courseId}/topics`
- Returns: `ListTopicResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `classroom.topics`, `classroom.topics.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `pageSize` | query | integer |  | Maximum number of items to return. |
| `pageToken` | query | string |  | nextPageToken value returned from a previous list call, indicating that the subsequent page of results should be returned. |

### `patch`  ⚠️ write

Updates one or more fields of a topic. This method returns the following error codes: * `PERMISSION_DENIED` if the requesting developer project did not create the corresponding topic or for access errors. * `INVALID_ARGUMENT` if the request is malformed. * `FAILED_PRECONDITION` if there exists a topic in the course with the same name. * `NOT_FOUND` if the requested course or topic does not exist

```bash
gws classroom courses topics patch --params '{"courseId": "COURSE_ID", "id": "TOPIC_ID"}' --json '{…}'
```

- HTTP: `PATCH v1/courses/{courseId}/topics/{id}`
- Body `--json`: `Topic` — `courseId`, `name`, `updateTime`, `topicId`
- Returns: `Topic`
- Scopes: `classroom.topics`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `courseId` | path | string | ✓ | Identifier of the course. This identifier can be either the Classroom-assigned identifier or an alias. |
| `id` | path | string | ✓ | Identifier of the topic. |
| `updateMask` | query | string |  | Mask that identifies which fields on the topic to update. |
