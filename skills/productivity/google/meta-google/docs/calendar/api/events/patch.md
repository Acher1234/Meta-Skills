# `gws calendar events patch`

Google Calendar API `v3`. Resource index: [events](../events.md) · syntax and flags: [shared](../../../shared.md).

### `patch`  ⚠️ write

Updates an event. This method supports patch semantics.

```bash
gws calendar events patch --params '{"calendarId": "primary", "eventId": "EVENT_ID"}' --json '{"summary":"…","description":"…","start":{"dateTime":"2026-01-01T09:00:00Z","timeZone":"…"},"end":{"dateTime":"2026-01-01T09:00:00Z","timeZone":"…"},"source":{"title":"…","url":"…"}}'
```

- Output: `{"id":"…","summary":"…","description":"…","start":{"dateTime":"2026-01-01T09:00:00Z","timeZone":"…"},"end":{"dateTime":"2026-01-01T09:00:00Z","timeZone":"…"}}`

| Param | Type | Req | Description |
|---|---|---|---|
| `calendarId` | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. |
| `eventId` | string | ✓ | Event identifier. |
| `alwaysIncludeEmail` | boolean |  | Deprecated and ignored. A value will always be returned in the email field for the organizer, creator and attendees, even if no real email address is available (i.e. |
| `conferenceDataVersion` | integer |  | Version number of conference data supported by the API client. |
| `eventLabelVersion` | integer |  | Version number of the event label feature supported by the API client. |
| `maxAttendees` | integer |  | The maximum number of attendees to include in the response. |
| `sendNotifications` | boolean |  | Deprecated. Please use sendUpdates instead. |
| `sendUpdates` | string |  | Guests who should receive notifications about the event update (for example, title changes, etc.). One of: `all`, `externalOnly`, `none`. |
| `supportsAttachments` | boolean |  | Whether API client performing operation supports event attachments. |
