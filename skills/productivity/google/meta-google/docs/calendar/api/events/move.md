# `gws calendar events move`

Google Calendar API `v3`. Resource index: [events](../events.md) · syntax and flags: [shared](../../../shared.md).

### `move`  ⚠️ write

Moves an event to another calendar, i.e.

```bash
gws calendar events move --params '{"calendarId": "primary", "eventId": "EVENT_ID", "destination": "DESTINATION"}'
```

- HTTP: `POST calendars/{calendarId}/events/{eventId}/move`
- Returns: `Event`
- Scopes: `calendar`, `calendar.events`, `calendar.events.owned`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `calendarId` | path | string | ✓ | Calendar identifier of the source calendar where the event currently is on. |
| `eventId` | path | string | ✓ | Event identifier. |
| `destination` | query | string | ✓ | Calendar identifier of the target calendar where the event is to be moved to. |
| `sendNotifications` | query | boolean |  | Deprecated. Please use sendUpdates instead. Whether to send notifications about the change of the event's organizer. Note that some emails might still be sent even if you set the value to false. The default is false. |
| `sendUpdates` | query | string |  | Guests who should receive notifications about the change of the event's organizer. One of: `all`, `externalOnly`, `none`. |
