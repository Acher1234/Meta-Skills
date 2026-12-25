# `gws meet conferenceRecords`

Google Meet API `v2` — resource `conferenceRecords`. Back to [meet](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema meet.conferenceRecords.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Gets a conference record by conference ID. |
| [`list`](#list) |  | Lists the conference records. |

### `get`

Gets a conference record by conference ID. For more information, see Work with conferences.

```bash
gws meet conferenceRecords get --params '{"name": "conferenceRecords/CONFERENCE_RECORD_ID"}'
```

- HTTP: `GET v2/conferenceRecords/{conferenceRecordsId}`
- Returns: `ConferenceRecord`
- Scopes: `meetings.space.created`, `meetings.space.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. Resource name of the conference. |

### `list`

Lists the conference records. By default, ordered by start time and in descending order. For more information, see Work with conferences.

```bash
gws meet conferenceRecords list
```

- HTTP: `GET v2/conferenceRecords`
- Returns: `ListConferenceRecordsResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `meetings.space.created`, `meetings.space.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `filter` | query | string |  | Optional. User specified filtering condition in EBNF format. |
| `pageSize` | query | integer |  | Optional. Maximum number of conference records to return. |
| `pageToken` | query | string |  | Optional. Page token returned from previous List Call. |
