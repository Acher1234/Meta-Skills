# `gws calendar events insert`

Google Calendar API `v3`. Resource index: [events](../events.md) · syntax and flags: [shared](../../../shared.md).

### `insert`  ⚠️ write

Creates an event.

```bash
gws calendar events insert --params '{"calendarId": "primary"}' --json '{…}'
```

- HTTP: `POST calendars/{calendarId}/events`
- Body `--json`: `Event` — `guestsCanSeeOtherGuests`, `eventType`, `transparency`, `birthdayProperties`, `recurrence`, `privateCopy`, `creator`, `location`, …
- Returns: `Event`
- Scopes: `calendar`, `calendar.app.created`, `calendar.events`, `calendar.events.owned`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `calendarId` | path | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. If you want to access the primary calendar of the currently logged in user, use the "primary" keyword. |
| `conferenceDataVersion` | query | integer |  | Version number of conference data supported by the API client. |
| `eventLabelVersion` | query | integer |  | Version number of the event label feature supported by the API client. |
| `maxAttendees` | query | integer |  | The maximum number of attendees to include in the response. |
| `sendNotifications` | query | boolean |  | Deprecated. Please use sendUpdates instead. Whether to send notifications about the creation of the new event. Note that some emails might still be sent even if you set the value to false. The default is false. |
| `sendUpdates` | query | string |  | Guests who should receive notifications about the creation of the new event. One of: `all`, `externalOnly`, `none`. |
| `supportsAttachments` | query | boolean |  | Whether API client performing operation supports event attachments. |
