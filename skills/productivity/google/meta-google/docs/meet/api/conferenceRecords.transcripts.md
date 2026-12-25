# `gws meet conferenceRecords transcripts`

Google Meet API `v2` — resource `conferenceRecords.transcripts`. Back to [meet](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema meet.conferenceRecords.transcripts.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Gets a transcript by transcript ID. |
| [`list`](#list) |  | Lists the set of transcripts from the conference record. |

### `get`

Gets a transcript by transcript ID. For more information, see Work with artifacts.

```bash
gws meet conferenceRecords transcripts get --params '{"name": "conferenceRecords/CONFERENCE_RECORD_ID/transcripts/TRANSCRIPT_ID"}'
```

- HTTP: `GET v2/conferenceRecords/{conferenceRecordsId}/transcripts/{transcriptsId}`
- Returns: `Transcript`
- Scopes: `meetings.space.created`, `meetings.space.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. Resource name of the transcript. |

### `list`

Lists the set of transcripts from the conference record. By default, ordered by start time and in ascending order. For more information, see Work with artifacts.

```bash
gws meet conferenceRecords transcripts list --params '{"parent": "conferenceRecords/CONFERENCE_RECORD_ID"}'
```

- HTTP: `GET v2/conferenceRecords/{conferenceRecordsId}/transcripts`
- Returns: `ListTranscriptsResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `meetings.space.created`, `meetings.space.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `parent` | path | string | ✓ | Required. Format: `conferenceRecords/{conference_record}` |
| `pageSize` | query | integer |  | Maximum number of transcripts to return. |
| `pageToken` | query | string |  | Page token returned from previous List Call. |
