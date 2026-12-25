# `gws calendar events import`

Google Calendar API `v3`. Resource index: [events](../events.md) · syntax and flags: [shared](../../../shared.md).

### `import`  ⚠️ write

Imports an event. This operation is used to add a private copy of an existing event to a calendar. Only events with an eventType of default may be imported. Deprecated behavior: If a non-default event is imported, its type will be changed to default and any event-type-specific properties it may have will be dropped.

```bash
gws calendar events import --params '{"calendarId": "primary"}' --json '{"summary":"…","description":"…","start":{"dateTime":"2026-01-01T09:00:00Z","timeZone":"…"},"end":{"dateTime":"2026-01-01T09:00:00Z","timeZone":"…"},"source":{"title":"…","url":"…"}}'
```

- Output: `{"id":"…","summary":"…","description":"…","start":{"dateTime":"2026-01-01T09:00:00Z","timeZone":"…"},"end":{"dateTime":"2026-01-01T09:00:00Z","timeZone":"…"}}`

| Param | Type | Req | Description |
|---|---|---|---|
| `calendarId` | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. |
| `conferenceDataVersion` | integer |  | Version number of conference data supported by the API client. |
| `eventLabelVersion` | integer |  | Version number of the event label feature supported by the API client. |
| `supportsAttachments` | boolean |  | Whether API client performing operation supports event attachments. |
