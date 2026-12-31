# `gws calendar events get`

Google Calendar API `v3`. Resource index: [events](../events.md) · syntax and flags: [shared](../../../shared.md).

### `get`

Returns an event based on its Google Calendar ID. To retrieve an event using its iCalendar ID, call the events.list method using the iCalUID parameter.

```bash
gws calendar events get --params '{"calendarId": "primary", "eventId": "EVENT_ID"}'
```

- Output: `{"id":"…","summary":"…","description":"…","start":{"dateTime":"2026-01-01T09:00:00Z","timeZone":"…"},"end":{"dateTime":"2026-01-01T09:00:00Z","timeZone":"…"}}`

| Param | Type | Req | Description |
|---|---|---|---|
| `calendarId` | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. |
| `eventId` | string | ✓ | Event identifier. |
| `alwaysIncludeEmail` | boolean |  | Deprecated and ignored. A value will always be returned in the email field for the organizer, creator and attendees, even if no real email address is available (i.e. |
| `maxAttendees` | integer |  | The maximum number of attendees to include in the response. |
| `timeZone` | string |  | Time zone used in the response. |
