# `gws calendar events delete`

Google Calendar API `v3`. Resource index: [events](../events.md) · syntax and flags: [shared](../../../shared.md).

### `delete`  ⚠️ write

Deletes an event.

```bash
gws calendar events delete --params '{"calendarId": "primary", "eventId": "EVENT_ID"}'
```

- HTTP: `DELETE calendars/{calendarId}/events/{eventId}`
- Scopes: `calendar`, `calendar.app.created`, `calendar.events`, `calendar.events.owned`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `calendarId` | path | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. If you want to access the primary calendar of the currently logged in user, use the "primary" keyword. |
| `eventId` | path | string | ✓ | Event identifier. |
| `sendNotifications` | query | boolean |  | Deprecated. Please use sendUpdates instead. Whether to send notifications about the deletion of the event. Note that some emails might still be sent even if you set the value to false. The default is false. |
| `sendUpdates` | query | string |  | Guests who should receive notifications about the deletion of the event. One of: `all`, `externalOnly`, `none`. |
