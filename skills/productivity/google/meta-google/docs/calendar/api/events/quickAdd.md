# `gws calendar events quickAdd`

Google Calendar API `v3`. Resource index: [events](../events.md) · syntax and flags: [shared](../../../shared.md).

### `quickAdd`  ⚠️ write

Creates an event based on a simple text string.

```bash
gws calendar events quickAdd --params '{"calendarId": "primary", "text": "TEXT"}'
```

- Output: `{"id":"…","summary":"…","description":"…","start":{"dateTime":"2026-01-01T09:00:00Z","timeZone":"…"},"end":{"dateTime":"2026-01-01T09:00:00Z","timeZone":"…"}}`

| Param | Type | Req | Description |
|---|---|---|---|
| `calendarId` | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. |
| `text` | string | ✓ | The text describing the event to be created. |
| `sendNotifications` | boolean |  | Deprecated. Please use sendUpdates instead. |
| `sendUpdates` | string |  | Guests who should receive notifications about the creation of the new event. One of: `all`, `externalOnly`, `none`. |
