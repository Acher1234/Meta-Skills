# `gws calendar events watch`

Google Calendar API `v3`. Resource index: [events](../events.md) · syntax and flags: [shared](../../../shared.md).

### `watch`  ⚠️ write

Watch for changes to Events resources.

```bash
gws calendar events watch --params '{"calendarId": "primary"}' --json '{…}'
```

- HTTP: `POST calendars/{calendarId}/events/watch`
- Body `--json`: `Channel` — `id`, `kind`, `resourceUri`, `payload`, `resourceId`, `expiration`, `token`, `type`, …
- Returns: `Channel`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `calendar`, `calendar.app.created`, `calendar.events`, `calendar.events.freebusy` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `calendarId` | path | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. If you want to access the primary calendar of the currently logged in user, use the "primary" keyword. |
| `alwaysIncludeEmail` | query | boolean |  | Deprecated and ignored. |
| `eventTypes` | query | string[] |  | Event types to return. Optional. This parameter can be repeated multiple times to return events of different types. If unset, returns all event types. One of: `birthday`, `default`, `focusTime`, `fromGmail`, `outOfOffice`, `workingLocation`. |
| `iCalUID` | query | string |  | Specifies an event ID in the iCalendar format to be provided in the response. |
| `maxAttendees` | query | integer |  | The maximum number of attendees to include in the response. |
| `maxResults` | query | integer |  | Maximum number of events returned on one result page. Default `250`. |
| `orderBy` | query | string |  | The order of the events returned in the result. One of: `startTime`, `updated`. |
| `pageToken` | query | string |  | Token specifying which result page to return. |
| `privateExtendedProperty` | query | string[] |  | Extended properties constraint specified as propertyName=value. |
| `q` | query | string |  | Free text search terms to find events that match these terms in the following fields: - summary - description - location - attendee's displayName - attendee's email - organizer's displayName - organizer's email - workin… |
| `sharedExtendedProperty` | query | string[] |  | Extended properties constraint specified as propertyName=value. |
| `showDeleted` | query | boolean |  | Whether to include deleted events (with status equals "cancelled") in the result. |
| `showHiddenInvitations` | query | boolean |  | Whether to include hidden invitations in the result. |
| `singleEvents` | query | boolean |  | Whether to expand recurring events into instances and only return single one-off events and instances of recurring events, but not the underlying recurring events themselves. |
| `syncToken` | query | string |  | Token obtained from the nextSyncToken field returned on the last page of results from the previous list request. |
| `timeMax` | query | string |  | Upper bound (exclusive) for an event's start time to filter by. |
| `timeMin` | query | string |  | Lower bound (exclusive) for an event's end time to filter by. |
| `timeZone` | query | string |  | Time zone used in the response. |
| `updatedMin` | query | string |  | Lower bound for an event's last modification time (as a RFC3339 timestamp) to filter by. |
