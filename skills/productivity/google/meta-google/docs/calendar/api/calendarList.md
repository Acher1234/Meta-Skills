# `gws calendar calendarList`

Google Calendar API `v3` — resource `calendarList`. Back to [calendar](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema calendar.calendarList.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`delete`](#delete) | ⚠️ | Removes a calendar from the user's calendar list. |
| [`get`](#get) |  | Returns a calendar from the user's calendar list. |
| [`insert`](#insert) | ⚠️ | Inserts an existing calendar into the user's calendar list. |
| [`list`](#list) |  | Returns the calendars on the user's calendar list. |
| [`patch`](#patch) | ⚠️ | Updates an existing calendar on the user's calendar list. |
| [`update`](#update) | ⚠️ | Updates an existing calendar on the user's calendar list. |
| [`watch`](#watch) | ⚠️ | Watch for changes to CalendarList resources. |

### `delete`  ⚠️ write

Removes a calendar from the user's calendar list.

```bash
gws calendar calendarList delete --params '{"calendarId": "primary"}'
```


| Param | Type | Req | Description |
|---|---|---|---|
| `calendarId` | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. |

### `get`

Returns a calendar from the user's calendar list.

```bash
gws calendar calendarList get --params '{"calendarId": "primary"}'
```

- Output: `{"id":"…","summary":"…","description":"…","backgroundColor":"…","colorId":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `calendarId` | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. |

### `insert`  ⚠️ write

Inserts an existing calendar into the user's calendar list.

```bash
gws calendar calendarList insert --json '{"summary":"…","description":"…","backgroundColor":"…","location":"…","selected":true}'
```

- Output: `{"id":"…","summary":"…","description":"…","backgroundColor":"…","colorId":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `colorRgbFormat` | boolean |  | Whether to use the foregroundColor and backgroundColor fields to write the calendar colors (RGB). |

### `list`

Returns the calendars on the user's calendar list.

```bash
gws calendar calendarList list
```

- Output: `{"nextSyncToken":"…","items":[{"id":"…","summary":"…","description":"…"}],"nextPageToken":"…"}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `maxResults` | integer |  | Maximum number of entries returned on one result page. |
| `minAccessRole` | string |  | The minimum access role for the user in the returned entries. One of: `freeBusyReader`, `owner`, `reader`, `writer`, `writerWithoutPrivateAccess`. |
| `pageToken` | string |  | Token specifying which result page to return. |
| `showDeleted` | boolean |  | Whether to include deleted calendar list entries in the result. |
| `showHidden` | boolean |  | Whether to show hidden entries. |
| `showOwnOrganizationOnly` | boolean |  | Whether to show only entries for calendars from the organization. |
| `syncToken` | string |  | Token obtained from the nextSyncToken field returned on the last page of results from the previous list request. |

### `patch`  ⚠️ write

Updates an existing calendar on the user's calendar list. This method supports patch semantics.

```bash
gws calendar calendarList patch --params '{"calendarId": "primary"}' --json '{"summary":"…","description":"…","backgroundColor":"…","location":"…","selected":true}'
```

- Output: `{"id":"…","summary":"…","description":"…","backgroundColor":"…","colorId":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `calendarId` | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. |
| `colorRgbFormat` | boolean |  | Whether to use the foregroundColor and backgroundColor fields to write the calendar colors (RGB). |

### `update`  ⚠️ write

Updates an existing calendar on the user's calendar list.

```bash
gws calendar calendarList update --params '{"calendarId": "primary"}' --json '{"summary":"…","description":"…","backgroundColor":"…","location":"…","selected":true}'
```

- Output: `{"id":"…","summary":"…","description":"…","backgroundColor":"…","colorId":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `calendarId` | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. |
| `colorRgbFormat` | boolean |  | Whether to use the foregroundColor and backgroundColor fields to write the calendar colors (RGB). |

### `watch`  ⚠️ write

Watch for changes to CalendarList resources.

```bash
gws calendar calendarList watch --json '{"type":"…","address":"…","resourceUri":"…","token":"…","expiration":"1"}'
```

- Output: `{"id":"…","type":"…","address":"…","resourceId":"…","resourceUri":"…"}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `maxResults` | integer |  | Maximum number of entries returned on one result page. |
| `minAccessRole` | string |  | The minimum access role for the user in the returned entries. One of: `freeBusyReader`, `owner`, `reader`, `writer`, `writerWithoutPrivateAccess`. |
| `pageToken` | string |  | Token specifying which result page to return. |
| `showDeleted` | boolean |  | Whether to include deleted calendar list entries in the result. |
| `showHidden` | boolean |  | Whether to show hidden entries. |
| `showOwnOrganizationOnly` | boolean |  | Whether to show only entries for calendars from the organization. |
| `syncToken` | string |  | Token obtained from the nextSyncToken field returned on the last page of results from the previous list request. |
