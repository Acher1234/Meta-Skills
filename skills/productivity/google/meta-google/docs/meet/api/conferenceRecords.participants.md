# `gws meet conferenceRecords participants`

Google Meet API `v2` — resource `conferenceRecords.participants`. Back to [meet](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema meet.conferenceRecords.participants.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Gets a participant by participant ID. |
| [`list`](#list) |  | Lists the participants in a conference record. |

### `get`

Gets a participant by participant ID.

```bash
gws meet conferenceRecords participants get --params '{"name": "conferenceRecords/CONFERENCE_RECORD_ID/participants/PARTICIPANT_ID"}'
```

- HTTP: `GET v2/conferenceRecords/{conferenceRecordsId}/participants/{participantsId}`
- Returns: `Participant`
- Scopes: `meetings.space.created`, `meetings.space.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. Resource name of the participant. |

### `list`

Lists the participants in a conference record.

```bash
gws meet conferenceRecords participants list --params '{"parent": "conferenceRecords/CONFERENCE_RECORD_ID"}'
```

- HTTP: `GET v2/conferenceRecords/{conferenceRecordsId}/participants`
- Returns: `ListParticipantsResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `meetings.space.created`, `meetings.space.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `parent` | path | string | ✓ | Required. Format: `conferenceRecords/{conference_record}` |
| `filter` | query | string |  | Optional. User specified filtering condition in EBNF format. The following are the filterable fields: * `earliest_start_time` * `latest_end_time` For example, `latest_end_time IS NULL` returns active participants in the… |
| `pageSize` | query | integer |  | Maximum number of participants to return. |
| `pageToken` | query | string |  | Page token returned from previous List Call. |
