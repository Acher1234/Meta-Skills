# `gws chat spaces spaceEvents`

Google Chat API `v1` — resource `spaces.spaceEvents`. Back to [chat](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema chat.spaces.spaceEvents.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Returns an event from a Google Chat space. |
| [`list`](#list) |  | Lists events from a Google Chat space. |

### `get`

Returns an event from a Google Chat space. The event payload contains the most recent version of the resource that changed. For example, if you request an event about a new message but the message was later updated, the server returns the updated `Message` resource in the event payload.

```bash
gws chat spaces spaceEvents get --params '{"name": "spaces/SPACE_ID/spaceEvents/SPACE_EVENT_ID"}'
```

- Output: `{"name":"…","eventType":"…","eventTime":"2026-01-01T09:00:00Z"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Required. The resource name of the space event. |

### `list`

Lists events from a Google Chat space. For each event, the payload contains the most recent version of the Chat resource. For example, if you list events about new space members, the server returns `Membership` resources that contain the latest membership details. If new members were removed during the requested period, the event payload contains an empty `Membership` resource.

```bash
gws chat spaces spaceEvents list --params '{"parent": "spaces/SPACE_ID"}'
```

- Output: `{"nextPageToken":"…","spaceEvents":[{"name":"…","eventType":"…","eventTime":"2026-01-01T09:00:00Z"}]}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `parent` | string | ✓ | Required. Resource name of the Google Chat space where the events occurred. |
| `filter` | string |  | Required. A query filter. You must specify at least one event type (`event_type`) using the has `:` operator. |
| `pageSize` | integer |  | Optional. The maximum number of space events returned. |
| `pageToken` | string |  | Optional. A page token, received from a previous list space events call. |
