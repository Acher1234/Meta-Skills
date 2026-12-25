# `gws calendar events quickAdd`

Google Calendar API `v3`. Resource index: [events](../events.md) · syntax and flags: [shared](../../../shared.md).

### `quickAdd`  ⚠️ write

Creates an event based on a simple text string.

```bash
gws calendar events quickAdd --params '{"calendarId": "primary", "text": "TEXT"}'
```

- HTTP: `POST calendars/{calendarId}/events/quickAdd`
- Returns: `Event`
- Scopes: `calendar`, `calendar.app.created`, `calendar.events`, `calendar.events.owned`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `calendarId` | path | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. |
| `text` | query | string | ✓ | The text describing the event to be created. |
| `sendNotifications` | query | boolean |  | Deprecated. Please use sendUpdates instead. |
| `sendUpdates` | query | string |  | Guests who should receive notifications about the creation of the new event. One of: `all`, `externalOnly`, `none`. |
