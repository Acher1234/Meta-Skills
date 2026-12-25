# `gws chat spaces spaceEvents`

Google Chat API `v1` — resource `spaces.spaceEvents`. Back to [chat](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema chat.spaces.spaceEvents.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Returns an event from a Google Chat space. |
| [`list`](#list) |  | Lists events from a Google Chat space. |

### `get`

Returns an event from a Google Chat space. The event payload contains the most recent version of the resource that changed. For example, if you request an event about a new message but the message was later updated, the server returns the updated `Message` resource in the event payload.

```bash
gws chat spaces spaceEvents get --params '{"name": "spaces/SPACE_ID/spaceEvents/SPACE_EVENT_ID"}'
```

- HTTP: `GET v1/spaces/{spacesId}/spaceEvents/{spaceEventsId}`
- Returns: `SpaceEvent`
- Scopes: `chat.app.all.memberships.readonly`, `chat.app.all.messages.readonly`, `chat.app.all.spaces.readonly`, `chat.app.memberships` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. The resource name of the space event. |

### `list`

Lists events from a Google Chat space. For each event, the payload contains the most recent version of the Chat resource. For example, if you list events about new space members, the server returns `Membership` resources that contain the latest membership details. If new members were removed during the requested period, the event payload contains an empty `Membership` resource.

```bash
gws chat spaces spaceEvents list --params '{"parent": "spaces/SPACE_ID"}'
```

- HTTP: `GET v1/spaces/{spacesId}/spaceEvents`
- Returns: `ListSpaceEventsResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `chat.app.all.memberships.readonly`, `chat.app.all.messages.readonly`, `chat.app.all.spaces.readonly`, `chat.app.memberships` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `parent` | path | string | ✓ | Required. Resource name of the Google Chat space where the events occurred. |
| `filter` | query | string |  | Required. A query filter. You must specify at least one event type (`event_type`) using the has `:` operator. |
| `pageSize` | query | integer |  | Optional. The maximum number of space events returned. |
| `pageToken` | query | string |  | Optional. A page token, received from a previous list space events call. |
