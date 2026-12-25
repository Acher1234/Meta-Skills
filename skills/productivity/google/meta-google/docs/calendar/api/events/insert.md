# `gws calendar events insert`

Google Calendar API `v3`. Resource index: [events](../events.md) · syntax and flags: [shared](../../../shared.md).

### `insert`  ⚠️ write

Creates an event.

```bash
gws calendar events insert --params '{"calendarId": "primary"}' --json '{"summary":"…","description":"…","start":{"dateTime":"2026-01-01T09:00:00Z","timeZone":"…"},"end":{"dateTime":"2026-01-01T09:00:00Z","timeZone":"…"},"source":{"title":"…","url":"…"}}'
```

- Output: `{"id":"…","summary":"…","description":"…","start":{"dateTime":"2026-01-01T09:00:00Z","timeZone":"…"},"end":{"dateTime":"2026-01-01T09:00:00Z","timeZone":"…"}}`

| Param | Type | Req | Description |
|---|---|---|---|
| `calendarId` | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. |
| `conferenceDataVersion` | integer |  | Version number of conference data supported by the API client. |
| `eventLabelVersion` | integer |  | Version number of the event label feature supported by the API client. |
| `maxAttendees` | integer |  | The maximum number of attendees to include in the response. |
| `sendNotifications` | boolean |  | Deprecated. Please use sendUpdates instead. |
| `sendUpdates` | string |  | Guests who should receive notifications about the creation of the new event. One of: `all`, `externalOnly`, `none`. |
| `supportsAttachments` | boolean |  | Whether API client performing operation supports event attachments. |
