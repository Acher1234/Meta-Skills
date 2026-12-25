# `gws meet conferenceRecords smartNotes`

Google Meet API `v2` — resource `conferenceRecords.smartNotes`. Back to [meet](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema meet.conferenceRecords.smartNotes.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Gets smart notes by smart note ID. |
| [`list`](#list) |  | Lists the set of smart notes from the conference record. |

### `get`

Gets smart notes by smart note ID. For more information, see Work with artifacts.

```bash
gws meet conferenceRecords smartNotes get --params '{"name": "conferenceRecords/CONFERENCE_RECORD_ID/smartNotes/SMART_NOTE_ID"}'
```

- HTTP: `GET v2/conferenceRecords/{conferenceRecordsId}/smartNotes/{smartNotesId}`
- Returns: `SmartNote`
- Scopes: `meetings.space.created`, `meetings.space.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. Resource name of the smart note. |

### `list`

Lists the set of smart notes from the conference record. By default, ordered by start time and in ascending order. For more information, see Work with artifacts.

```bash
gws meet conferenceRecords smartNotes list --params '{"parent": "conferenceRecords/CONFERENCE_RECORD_ID"}'
```

- HTTP: `GET v2/conferenceRecords/{conferenceRecordsId}/smartNotes`
- Returns: `ListSmartNotesResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `meetings.space.created`, `meetings.space.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `parent` | path | string | ✓ | Required. Format: `conferenceRecords/{conference_record}` |
| `pageSize` | query | integer |  | Optional. Maximum number of smart notes to return. |
| `pageToken` | query | string |  | Optional. Page token returned from previous List Call. |
