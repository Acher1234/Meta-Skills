# `gws calendar events get`

Google Calendar API `v3`. Resource index: [events](../events.md) · syntax and flags: [shared](../../../shared.md).

### `get`

Returns an event based on its Google Calendar ID.

```bash
gws calendar events get --params '{"calendarId": "primary", "eventId": "EVENT_ID"}'
```

- HTTP: `GET calendars/{calendarId}/events/{eventId}`
- Returns: `Event`
- Scopes: `calendar`, `calendar.app.created`, `calendar.events`, `calendar.events.freebusy` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `calendarId` | path | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. If you want to access the primary calendar of the currently logged in user, use the "primary" keyword. |
| `eventId` | path | string | ✓ | Event identifier. |
| `alwaysIncludeEmail` | query | boolean |  | Deprecated and ignored. A value will always be returned in the email field for the organizer, creator and attendees, even if no real email address is available (i.e. a generated, non-working value will be provided). |
| `maxAttendees` | query | integer |  | The maximum number of attendees to include in the response. |
| `timeZone` | query | string |  | Time zone used in the response. |
