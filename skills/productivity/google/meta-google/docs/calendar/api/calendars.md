# `gws calendar calendars`

Google Calendar API `v3` — resource `calendars`. Back to [calendar](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema calendar.calendars.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`clear`](#clear) | ⚠️ | Clears a primary calendar. |
| [`delete`](#delete) | ⚠️ | Deletes a secondary calendar. |
| [`get`](#get) |  | Returns metadata for a calendar. |
| [`insert`](#insert) | ⚠️ | Creates a secondary calendar. |
| [`patch`](#patch) | ⚠️ | Updates metadata for a calendar. |
| [`transferOwnership`](#transferownership) | ⚠️ | Transfers a secondary calendar between users within a Google Workspace organization. |
| [`update`](#update) | ⚠️ | Updates metadata for a calendar. |

### `clear`  ⚠️ write

Clears a primary calendar. This operation deletes all events associated with the primary calendar of an account.

```bash
gws calendar calendars clear --params '{"calendarId": "primary"}'
```

- HTTP: `POST calendars/{calendarId}/clear`
- Scopes: `calendar`, `calendar.calendars`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `calendarId` | path | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. |

### `delete`  ⚠️ write

Deletes a secondary calendar. Use calendars.clear for clearing all events on primary calendars.

```bash
gws calendar calendars delete --params '{"calendarId": "primary"}'
```

- HTTP: `DELETE calendars/{calendarId}`
- Scopes: `calendar`, `calendar.app.created`, `calendar.calendars`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `calendarId` | path | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. |

### `get`

Returns metadata for a calendar.

```bash
gws calendar calendars get --params '{"calendarId": "primary"}'
```

- HTTP: `GET calendars/{calendarId}`
- Returns: `Calendar`
- Scopes: `calendar`, `calendar.app.created`, `calendar.calendars`, `calendar.calendars.readonly` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `calendarId` | path | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. |

### `insert`  ⚠️ write

Creates a secondary calendar. The authenticated user for the request is made the data owner of the new calendar. Note: We recommend to authenticate as the intended data owner of the calendar. You can use domain-wide delegation of authority to allow applications to act on behalf of a specific user. Don't use a service account for authentication.

```bash
gws calendar calendars insert --json '{…}'
```

- HTTP: `POST calendars`
- Body `--json`: `Calendar` — `autoAcceptInvitations`, `workingHours`, `location`, `dataOwner`, `summary`, `timeZone`, `id`, `etag`, …
- Returns: `Calendar`
- Scopes: `calendar`, `calendar.app.created`, `calendar.calendars`

### `patch`  ⚠️ write

Updates metadata for a calendar. This method supports patch semantics.

```bash
gws calendar calendars patch --params '{"calendarId": "primary"}' --json '{…}'
```

- HTTP: `PATCH calendars/{calendarId}`
- Body `--json`: `Calendar` — `autoAcceptInvitations`, `workingHours`, `location`, `dataOwner`, `summary`, `timeZone`, `id`, `etag`, …
- Returns: `Calendar`
- Scopes: `calendar`, `calendar.app.created`, `calendar.calendars`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `calendarId` | path | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. |

### `transferOwnership`  ⚠️ write

Transfers a secondary calendar between users within a Google Workspace organization. Requires user authentication with Manage Calendars administrator privilege, and one of the following authorization scopes: - https://www.googleapis.com/auth/calendar - https://www.googleapis.com/auth/calendar.calendars In the request, set useAdminAccess to true.

```bash
gws calendar calendars transferOwnership --params '{"calendarId": "primary", "newDataOwner": "NEW_DATA_OWNER", "useAdminAccess": true}'
```

- HTTP: `POST calendars/{calendarId}/transferOwnership`
- Scopes: `calendar`, `calendar.calendars`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `calendarId` | path | string | ✓ | Calendar identifier. To retrieve calendar IDs, call the calendarList.list method. |
| `newDataOwner` | query | string | ✓ | The email address of a user who will become the data owner of the calendar. |
| `useAdminAccess` | query | boolean | ✓ | When true, the method runs using the user's Google Workspace administrator privileges. |

### `update`  ⚠️ write

Updates metadata for a calendar.

```bash
gws calendar calendars update --params '{"calendarId": "primary"}' --json '{…}'
```

- HTTP: `PUT calendars/{calendarId}`
- Body `--json`: `Calendar` — `autoAcceptInvitations`, `workingHours`, `location`, `dataOwner`, `summary`, `timeZone`, `id`, `etag`, …
- Returns: `Calendar`
- Scopes: `calendar`, `calendar.app.created`, `calendar.calendars`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `calendarId` | path | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. |
