# `gws calendar events move`

Google Calendar API `v3`. Resource index: [events](../events.md) · syntax and flags: [shared](../../../shared.md).

### `move`  ⚠️ write

Moves an event to another calendar, i.e. changes an event's organizer. Note that only default events can be moved; birthday, focusTime, fromGmail, outOfOffice and workingLocation events cannot be moved.

```bash
gws calendar events move --params '{"calendarId": "primary", "eventId": "EVENT_ID", "destination": "DESTINATION"}'
```

- Output: `{"id":"…","summary":"…","description":"…","start":{"dateTime":"2026-01-01T09:00:00Z","timeZone":"…"},"end":{"dateTime":"2026-01-01T09:00:00Z","timeZone":"…"}}`

| Param | Type | Req | Description |
|---|---|---|---|
| `calendarId` | string | ✓ | Calendar identifier of the source calendar where the event currently is on. |
| `eventId` | string | ✓ | Event identifier. |
| `destination` | string | ✓ | Calendar identifier of the target calendar where the event is to be moved to. |
| `sendNotifications` | boolean |  | Deprecated. Please use sendUpdates instead. |
| `sendUpdates` | string |  | Guests who should receive notifications about the change of the event's organizer. One of: `all`, `externalOnly`, `none`. |
