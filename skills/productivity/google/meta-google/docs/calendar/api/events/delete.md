# `gws calendar events delete`

Google Calendar API `v3`. Resource index: [events](../events.md) · syntax and flags: [shared](../../../shared.md).

### `delete`  ⚠️ write

Deletes an event.

```bash
gws calendar events delete --params '{"calendarId": "primary", "eventId": "EVENT_ID"}'
```


| Param | Type | Req | Description |
|---|---|---|---|
| `calendarId` | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. |
| `eventId` | string | ✓ | Event identifier. |
| `sendNotifications` | boolean |  | Deprecated. Please use sendUpdates instead. |
| `sendUpdates` | string |  | Guests who should receive notifications about the deletion of the event. One of: `all`, `externalOnly`, `none`. |
