# `gws meet conferenceRecords`

Google Meet API `v2` — resource `conferenceRecords`. Back to [meet](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema meet.conferenceRecords.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Gets a conference record by conference ID. |
| [`list`](#list) |  | Lists the conference records. |

### `get`

Gets a conference record by conference ID. For more information, see Work with conferences.

```bash
gws meet conferenceRecords get --params '{"name": "conferenceRecords/CONFERENCE_RECORD_ID"}'
```

- Output: `{"name":"…","startTime":"2026-01-01T09:00:00Z","space":"…","expireTime":"2026-01-01T09:00:00Z","endTime":"2026-01-01T09:00:00Z"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Required. Resource name of the conference. |

### `list`

Lists the conference records. By default, ordered by start time and in descending order. For more information, see Work with conferences.

```bash
gws meet conferenceRecords list
```

- Output: `{"conferenceRecords":[{"name":"…","startTime":"2026-01-01T09:00:00Z","space":"…"}],"nextPageToken":"…"}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `filter` | string |  | Optional. User specified filtering condition in EBNF format. |
| `pageSize` | integer |  | Optional. Maximum number of conference records to return. |
| `pageToken` | string |  | Optional. Page token returned from previous List Call. |
