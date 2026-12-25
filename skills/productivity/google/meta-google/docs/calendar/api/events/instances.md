# `gws calendar events instances`

Google Calendar API `v3`. Resource index: [events](../events.md) · syntax and flags: [shared](../../../shared.md).

### `instances`

Returns instances of the specified recurring event.

```bash
gws calendar events instances --params '{"calendarId": "primary", "eventId": "EVENT_ID"}'
```

- HTTP: `GET calendars/{calendarId}/events/{eventId}/instances`
- Returns: `Events`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `calendar`, `calendar.app.created`, `calendar.events`, `calendar.events.freebusy` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `calendarId` | path | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. If you want to access the primary calendar of the currently logged in user, use the "primary" keyword. |
| `eventId` | path | string | ✓ | Recurring event identifier. |
| `alwaysIncludeEmail` | query | boolean |  | Deprecated and ignored. A value will always be returned in the email field for the organizer, creator and attendees, even if no real email address is available (i.e. a generated, non-working value will be provided). |
| `maxAttendees` | query | integer |  | The maximum number of attendees to include in the response. |
| `maxResults` | query | integer |  | Maximum number of events returned on one result page. |
| `originalStart` | query | string |  | The original start time of the instance in the result. |
| `pageToken` | query | string |  | Token specifying which result page to return. |
| `showDeleted` | query | boolean |  | Whether to include deleted events (with status equals "cancelled") in the result. |
| `timeMax` | query | string |  | Upper bound (exclusive) for an event's start time to filter by. |
| `timeMin` | query | string |  | Lower bound (inclusive) for an event's end time to filter by. |
| `timeZone` | query | string |  | Time zone used in the response. |
