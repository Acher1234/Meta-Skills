# `gws calendar events import`

Google Calendar API `v3`. Resource index: [events](../events.md) · syntax and flags: [shared](../../../shared.md).

### `import`  ⚠️ write

Imports an event. This operation is used to add a private copy of an existing event to a calendar. Only events with an eventType of default may be imported. Deprecated behavior: If a non-default event is imported, its type will be changed to default and any event-type-specific properties it may have will be dropped.

```bash
gws calendar events import --params '{"calendarId": "primary"}' --json '{…}'
```

- HTTP: `POST calendars/{calendarId}/events/import`
- Body `--json`: `Event` — `guestsCanSeeOtherGuests`, `eventType`, `transparency`, `birthdayProperties`, `recurrence`, `privateCopy`, `creator`, `location`, …
- Returns: `Event`
- Scopes: `calendar`, `calendar.app.created`, `calendar.events`, `calendar.events.owned`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `calendarId` | path | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. If you want to access the primary calendar of the currently logged in user, use the "primary" keyword. |
| `conferenceDataVersion` | query | integer |  | Version number of conference data supported by the API client. |
| `eventLabelVersion` | query | integer |  | Version number of the event label feature supported by the API client. |
| `supportsAttachments` | query | boolean |  | Whether API client performing operation supports event attachments. |
