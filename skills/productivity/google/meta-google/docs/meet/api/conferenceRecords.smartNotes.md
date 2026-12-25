# `gws meet conferenceRecords smartNotes`

Google Meet API `v2` — resource `conferenceRecords.smartNotes`. Back to [meet](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema meet.conferenceRecords.smartNotes.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Gets smart notes by smart note ID. |
| [`list`](#list) |  | Lists the set of smart notes from the conference record. |

### `get`

Gets smart notes by smart note ID. For more information, see Work with artifacts.

```bash
gws meet conferenceRecords smartNotes get --params '{"name": "conferenceRecords/CONFERENCE_RECORD_ID/smartNotes/SMART_NOTE_ID"}'
```

- Output: `{"name":"…","endTime":"2026-01-01T09:00:00Z","docsDestination":{"document":"…","exportUri":"…"},"startTime":"2026-01-01T09:00:00Z","state":"STARTED"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Required. Resource name of the smart note. |

### `list`

Lists the set of smart notes from the conference record. By default, ordered by start time and in ascending order. For more information, see Work with artifacts.

```bash
gws meet conferenceRecords smartNotes list --params '{"parent": "conferenceRecords/CONFERENCE_RECORD_ID"}'
```

- Output: `{"nextPageToken":"…","smartNotes":[{"name":"…","endTime":"2026-01-01T09:00:00Z","startTime":"2026-01-01T09:00:00Z"}]}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `parent` | string | ✓ | Required. Format: `conferenceRecords/{conference_record}` |
| `pageSize` | integer |  | Optional. Maximum number of smart notes to return. |
| `pageToken` | string |  | Optional. Page token returned from previous List Call. |
