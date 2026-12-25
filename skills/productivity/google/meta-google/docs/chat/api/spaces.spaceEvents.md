# `gws chat spaces spaceEvents`

Google Chat API `v1` — resource `spaces.spaceEvents`. Back to [chat](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema chat.spaces.spaceEvents.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Returns an event from a Google Chat space. |
| [`list`](#list) |  | Lists events from a Google Chat space. |

### `get`

Returns an event from a Google Chat space.

```bash
gws chat spaces spaceEvents get --params '{"name": "spaces/SPACE_ID/spaceEvents/SPACE_EVENT_ID"}'
```

- HTTP: `GET v1/spaces/{spacesId}/spaceEvents/{spaceEventsId}`
- Returns: `SpaceEvent`
- Scopes: `chat.app.all.memberships.readonly`, `chat.app.all.messages.readonly`, `chat.app.all.spaces.readonly`, `chat.app.memberships` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. The resource name of the space event. Format: `spaces/{space}/spaceEvents/{spaceEvent}` |

### `list`

Lists events from a Google Chat space.

```bash
gws chat spaces spaceEvents list --params '{"parent": "spaces/SPACE_ID"}'
```

- HTTP: `GET v1/spaces/{spacesId}/spaceEvents`
- Returns: `ListSpaceEventsResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `chat.app.all.memberships.readonly`, `chat.app.all.messages.readonly`, `chat.app.all.spaces.readonly`, `chat.app.memberships` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `parent` | path | string | ✓ | Required. Resource name of the Google Chat space where the events occurred. Format: `spaces/{space}`. |
| `filter` | query | string |  | Required. A query filter. You must specify at least one event type (`event_type`) using the has `:` operator. To filter by multiple event types, use the `OR` operator. Omit batch event types in your filter. The request… |
| `pageSize` | query | integer |  | Optional. The maximum number of space events returned. The service might return fewer than this value. Negative values return an `INVALID_ARGUMENT` error. |
| `pageToken` | query | string |  | Optional. A page token, received from a previous list space events call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to list space events must match the call that provide… |
