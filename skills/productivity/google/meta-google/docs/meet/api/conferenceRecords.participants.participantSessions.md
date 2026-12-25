# `gws meet conferenceRecords participants participantSessions`

Google Meet API `v2` — resource `conferenceRecords.participants.participantSessions`. Back to [meet](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema meet.conferenceRecords.participants.participantSessions.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Gets a participant session by participant session ID. |
| [`list`](#list) |  | Lists the participant sessions of a participant in a conference record. |

### `get`

Gets a participant session by participant session ID. For more information, see Work with participants.

```bash
gws meet conferenceRecords participants participantSessions get --params '{"name": "conferenceRecords/CONFERENCE_RECORD_ID/participants/PARTICIPANT_ID/participantSessions/PARTICIPANT_SESSION_ID"}'
```

- Output: `{"name":"…","endTime":"2026-01-01T09:00:00Z","startTime":"2026-01-01T09:00:00Z"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Required. Resource name of the participant. |

### `list`

Lists the participant sessions of a participant in a conference record. By default, ordered by join time and in descending order. This API supports `fields` as standard parameters like every other API. However, when the `fields` request parameter is omitted this API defaults to `'participantsessions/*, next_page_token'`. For more information, see Work with participants.

```bash
gws meet conferenceRecords participants participantSessions list --params '{"parent": "conferenceRecords/CONFERENCE_RECORD_ID/participants/PARTICIPANT_ID"}'
```

- Output: `{"nextPageToken":"…","participantSessions":[{"name":"…","endTime":"2026-01-01T09:00:00Z","startTime":"2026-01-01T09:00:00Z"}]}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `parent` | string | ✓ | Required. Format: `conferenceRecords/{conference_record}/participants/{participant}` |
| `filter` | string |  | Optional. User specified filtering condition in EBNF format. |
| `pageSize` | integer |  | Optional. Maximum number of participant sessions to return. |
| `pageToken` | string |  | Optional. Page token returned from previous List Call. |
