# `gws meet conferenceRecords participants participantSessions`

Google Meet API `v2` — resource `conferenceRecords.participants.participantSessions`. Back to [meet](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema meet.conferenceRecords.participants.participantSessions.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Gets a participant session by participant session ID. |
| [`list`](#list) |  | Lists the participant sessions of a participant in a conference record. |

### `get`

Gets a participant session by participant session ID. For more information, see Work with participants.

```bash
gws meet conferenceRecords participants participantSessions get --params '{"name": "conferenceRecords/CONFERENCE_RECORD_ID/participants/PARTICIPANT_ID/participantSessions/PARTICIPANT_SESSION_ID"}'
```

- HTTP: `GET v2/conferenceRecords/{conferenceRecordsId}/participants/{participantsId}/participantSessions/{participantSessionsId}`
- Returns: `ParticipantSession`
- Scopes: `meetings.space.created`, `meetings.space.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. Resource name of the participant. |

### `list`

Lists the participant sessions of a participant in a conference record. By default, ordered by join time and in descending order. This API supports `fields` as standard parameters like every other API. However, when the `fields` request parameter is omitted this API defaults to `'participantsessions/*, next_page_token'`. For more information, see Work with participants.

```bash
gws meet conferenceRecords participants participantSessions list --params '{"parent": "conferenceRecords/CONFERENCE_RECORD_ID/participants/PARTICIPANT_ID"}'
```

- HTTP: `GET v2/conferenceRecords/{conferenceRecordsId}/participants/{participantsId}/participantSessions`
- Returns: `ListParticipantSessionsResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `meetings.space.created`, `meetings.space.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `parent` | path | string | ✓ | Required. Format: `conferenceRecords/{conference_record}/participants/{participant}` |
| `filter` | query | string |  | Optional. User specified filtering condition in EBNF format. |
| `pageSize` | query | integer |  | Optional. Maximum number of participant sessions to return. |
| `pageToken` | query | string |  | Optional. Page token returned from previous List Call. |
