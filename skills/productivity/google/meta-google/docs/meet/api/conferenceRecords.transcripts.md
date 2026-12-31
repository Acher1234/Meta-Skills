# `gws meet conferenceRecords transcripts`

Google Meet API `v2` — resource `conferenceRecords.transcripts`. Back to [meet](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema meet.conferenceRecords.transcripts.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Gets a transcript by transcript ID. |
| [`list`](#list) |  | Lists the set of transcripts from the conference record. |

### `get`

Gets a transcript by transcript ID. For more information, see Work with artifacts.

```bash
gws meet conferenceRecords transcripts get --params '{"name": "conferenceRecords/CONFERENCE_RECORD_ID/transcripts/TRANSCRIPT_ID"}'
```

- Output: `{"name":"…","state":"STARTED","docsDestination":{"document":"…","exportUri":"…"},"startTime":"2026-01-01T09:00:00Z","endTime":"2026-01-01T09:00:00Z"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Required. Resource name of the transcript. |

### `list`

Lists the set of transcripts from the conference record. By default, ordered by start time and in ascending order. For more information, see Work with artifacts.

```bash
gws meet conferenceRecords transcripts list --params '{"parent": "conferenceRecords/CONFERENCE_RECORD_ID"}'
```

- Output: `{"nextPageToken":"…","transcripts":[{"name":"…","state":"STARTED","startTime":"2026-01-01T09:00:00Z"}]}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `parent` | string | ✓ | Required. Format: `conferenceRecords/{conference_record}` |
| `pageSize` | integer |  | Maximum number of transcripts to return. |
| `pageToken` | string |  | Page token returned from previous List Call. |
