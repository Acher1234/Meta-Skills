# `gws meet conferenceRecords recordings`

Google Meet API `v2` — resource `conferenceRecords.recordings`. Back to [meet](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema meet.conferenceRecords.recordings.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Gets a recording by recording ID. |
| [`list`](#list) |  | Lists the recording resources from the conference record. |

### `get`

Gets a recording by recording ID. For more information, see Work with artifacts.

```bash
gws meet conferenceRecords recordings get --params '{"name": "conferenceRecords/CONFERENCE_RECORD_ID/recordings/RECORDING_ID"}'
```

- HTTP: `GET v2/conferenceRecords/{conferenceRecordsId}/recordings/{recordingsId}`
- Returns: `Recording`
- Scopes: `meetings.space.created`, `meetings.space.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. Resource name of the recording. |

### `list`

Lists the recording resources from the conference record. By default, ordered by start time and in ascending order. For more information, see Work with artifacts.

```bash
gws meet conferenceRecords recordings list --params '{"parent": "conferenceRecords/CONFERENCE_RECORD_ID"}'
```

- HTTP: `GET v2/conferenceRecords/{conferenceRecordsId}/recordings`
- Returns: `ListRecordingsResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `meetings.space.created`, `meetings.space.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `parent` | path | string | ✓ | Required. Format: `conferenceRecords/{conference_record}` |
| `pageSize` | query | integer |  | Maximum number of recordings to return. |
| `pageToken` | query | string |  | Page token returned from previous List Call. |
