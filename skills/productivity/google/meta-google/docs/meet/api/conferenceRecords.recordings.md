# `gws meet conferenceRecords recordings`

Google Meet API `v2` — resource `conferenceRecords.recordings`. Back to [meet](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema meet.conferenceRecords.recordings.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Gets a recording by recording ID. |
| [`list`](#list) |  | Lists the recording resources from the conference record. |

### `get`

Gets a recording by recording ID. For more information, see Work with artifacts.

```bash
gws meet conferenceRecords recordings get --params '{"name": "conferenceRecords/CONFERENCE_RECORD_ID/recordings/RECORDING_ID"}'
```

- Output: `{"name":"…","state":"STARTED","endTime":"2026-01-01T09:00:00Z","driveDestination":{"file":"…","exportUri":"…"},"startTime":"2026-01-01T09:00:00Z"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Required. Resource name of the recording. |

### `list`

Lists the recording resources from the conference record. By default, ordered by start time and in ascending order. For more information, see Work with artifacts.

```bash
gws meet conferenceRecords recordings list --params '{"parent": "conferenceRecords/CONFERENCE_RECORD_ID"}'
```

- Output: `{"recordings":[{"name":"…","state":"STARTED","endTime":"2026-01-01T09:00:00Z"}],"nextPageToken":"…"}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `parent` | string | ✓ | Required. Format: `conferenceRecords/{conference_record}` |
| `pageSize` | integer |  | Maximum number of recordings to return. |
| `pageToken` | string |  | Page token returned from previous List Call. |
