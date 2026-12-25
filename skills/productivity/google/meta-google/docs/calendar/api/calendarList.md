# `gws calendar calendarList`

Google Calendar API `v3` — resource `calendarList`. Back to [calendar](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema calendar.calendarList.<method>`.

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

- HTTP: `DELETE users/me/calendarList/{calendarId}`
- Scopes: `calendar`, `calendar.app.created`, `calendar.calendarlist`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `calendarId` | path | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. If you want to access the primary calendar of the currently logged in user, use the "primary" keyword. |

### `get`

Returns a calendar from the user's calendar list.

```bash
gws calendar calendarList get --params '{"calendarId": "primary"}'
```

- HTTP: `GET users/me/calendarList/{calendarId}`
- Returns: `CalendarListEntry`
- Scopes: `calendar`, `calendar.app.created`, `calendar.calendarlist`, `calendar.calendarlist.readonly` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `calendarId` | path | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. If you want to access the primary calendar of the currently logged in user, use the "primary" keyword. |

### `insert`  ⚠️ write

Inserts an existing calendar into the user's calendar list.

```bash
gws calendar calendarList insert --json '{…}'
```

- HTTP: `POST users/me/calendarList`
- Body `--json`: `CalendarListEntry` — `summary`, `description`, `selected`, `hidden`, `timeZone`, `etag`, `defaultReminders`, `location`, …
- Returns: `CalendarListEntry`
- Scopes: `calendar`, `calendar.calendarlist`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `colorRgbFormat` | query | boolean |  | Whether to use the foregroundColor and backgroundColor fields to write the calendar colors (RGB). |

### `list`

Returns the calendars on the user's calendar list.

```bash
gws calendar calendarList list
```

- HTTP: `GET users/me/calendarList`
- Returns: `CalendarList`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `calendar`, `calendar.calendarlist`, `calendar.calendarlist.readonly`, `calendar.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `maxResults` | query | integer |  | Maximum number of entries returned on one result page. |
| `minAccessRole` | query | string |  | The minimum access role for the user in the returned entries. One of: `freeBusyReader`, `owner`, `reader`, `writer`, `writerWithoutPrivateAccess`. |
| `pageToken` | query | string |  | Token specifying which result page to return. |
| `showDeleted` | query | boolean |  | Whether to include deleted calendar list entries in the result. |
| `showHidden` | query | boolean |  | Whether to show hidden entries. |
| `showOwnOrganizationOnly` | query | boolean |  | Whether to show only entries for calendars from the organization. |
| `syncToken` | query | string |  | Token obtained from the nextSyncToken field returned on the last page of results from the previous list request. |

### `patch`  ⚠️ write

Updates an existing calendar on the user's calendar list.

```bash
gws calendar calendarList patch --params '{"calendarId": "primary"}' --json '{…}'
```

- HTTP: `PATCH users/me/calendarList/{calendarId}`
- Body `--json`: `CalendarListEntry` — `summary`, `description`, `selected`, `hidden`, `timeZone`, `etag`, `defaultReminders`, `location`, …
- Returns: `CalendarListEntry`
- Scopes: `calendar`, `calendar.app.created`, `calendar.calendarlist`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `calendarId` | path | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. If you want to access the primary calendar of the currently logged in user, use the "primary" keyword. |
| `colorRgbFormat` | query | boolean |  | Whether to use the foregroundColor and backgroundColor fields to write the calendar colors (RGB). |

### `update`  ⚠️ write

Updates an existing calendar on the user's calendar list.

```bash
gws calendar calendarList update --params '{"calendarId": "primary"}' --json '{…}'
```

- HTTP: `PUT users/me/calendarList/{calendarId}`
- Body `--json`: `CalendarListEntry` — `summary`, `description`, `selected`, `hidden`, `timeZone`, `etag`, `defaultReminders`, `location`, …
- Returns: `CalendarListEntry`
- Scopes: `calendar`, `calendar.app.created`, `calendar.calendarlist`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `calendarId` | path | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. If you want to access the primary calendar of the currently logged in user, use the "primary" keyword. |
| `colorRgbFormat` | query | boolean |  | Whether to use the foregroundColor and backgroundColor fields to write the calendar colors (RGB). |

### `watch`  ⚠️ write

Watch for changes to CalendarList resources.

```bash
gws calendar calendarList watch --json '{…}'
```

- HTTP: `POST users/me/calendarList/watch`
- Body `--json`: `Channel` — `id`, `kind`, `resourceUri`, `payload`, `resourceId`, `expiration`, `token`, `type`, …
- Returns: `Channel`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `calendar`, `calendar.calendarlist`, `calendar.calendarlist.readonly`, `calendar.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `maxResults` | query | integer |  | Maximum number of entries returned on one result page. |
| `minAccessRole` | query | string |  | The minimum access role for the user in the returned entries. One of: `freeBusyReader`, `owner`, `reader`, `writer`, `writerWithoutPrivateAccess`. |
| `pageToken` | query | string |  | Token specifying which result page to return. |
| `showDeleted` | query | boolean |  | Whether to include deleted calendar list entries in the result. |
| `showHidden` | query | boolean |  | Whether to show hidden entries. |
| `showOwnOrganizationOnly` | query | boolean |  | Whether to show only entries for calendars from the organization. |
| `syncToken` | query | string |  | Token obtained from the nextSyncToken field returned on the last page of results from the previous list request. |
