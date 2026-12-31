# `gws meet conferenceRecords transcripts entries`

Google Meet API `v2` — resource `conferenceRecords.transcripts.entries`. Back to [meet](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema meet.conferenceRecords.transcripts.entries.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Gets a `TranscriptEntry` resource by entry ID. |
| [`list`](#list) |  | Lists the structured transcript entries per transcript. |

### `get`

Gets a `TranscriptEntry` resource by entry ID. For more information, see Work with artifacts. Note: The transcript entries returned by the Google Meet API might not match the transcription found in the Google Docs transcript file. This can occur when 1) we have interleaved speakers within milliseconds, or 2) the Google Docs transcript file is modified after generation.

```bash
gws meet conferenceRecords transcripts entries get --params '{"name": "conferenceRecords/CONFERENCE_RECORD_ID/transcripts/TRANSCRIPT_ID/entries/ENTRY_ID"}'
```

- Output: `{"name":"…","text":"…","participant":"…","endTime":"2026-01-01T09:00:00Z","languageCode":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Required. Resource name of the `TranscriptEntry`. |

### `list`

Lists the structured transcript entries per transcript. By default, ordered by start time and in ascending order. For more information, see Work with artifacts. Note: The transcript entries returned by the Google Meet API might not match the transcription found in the Google Docs transcript file.

```bash
gws meet conferenceRecords transcripts entries list --params '{"parent": "conferenceRecords/CONFERENCE_RECORD_ID/transcripts/TRANSCRIPT_ID"}'
```

- Output: `{"transcriptEntries":[{"name":"…","text":"…","participant":"…"}],"nextPageToken":"…"}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `parent` | string | ✓ | Required. Format: `conferenceRecords/{conference_record}/transcripts/{transcript}` |
| `pageSize` | integer |  | Maximum number of entries to return. |
| `pageToken` | string |  | Page token returned from previous List Call. |
