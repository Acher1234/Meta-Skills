# `gws calendar events patch`

Google Calendar API `v3`. Resource index: [events](../events.md) · syntax and flags: [shared](../../../shared.md).

### `patch`  ⚠️ write

Updates an event. This method supports patch semantics.

```bash
gws calendar events patch --params '{"calendarId": "primary", "eventId": "EVENT_ID"}' --json '{…}'
```

- HTTP: `PATCH calendars/{calendarId}/events/{eventId}`
- Body `--json`: `Event` — `source`, `etag`, `id`, `attendeesOmitted`, `location`, `colorId`, `privateCopy`, `guestsCanModify`, …
- Returns: `Event`
- Scopes: `calendar`, `calendar.app.created`, `calendar.events`, `calendar.events.owned`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `calendarId` | path | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. |
| `eventId` | path | string | ✓ | Event identifier. |
| `alwaysIncludeEmail` | query | boolean |  | Deprecated and ignored. A value will always be returned in the email field for the organizer, creator and attendees, even if no real email address is available (i.e. |
| `conferenceDataVersion` | query | integer |  | Version number of conference data supported by the API client. |
| `eventLabelVersion` | query | integer |  | Version number of the event label feature supported by the API client. |
| `maxAttendees` | query | integer |  | The maximum number of attendees to include in the response. |
| `sendNotifications` | query | boolean |  | Deprecated. Please use sendUpdates instead. |
| `sendUpdates` | query | string |  | Guests who should receive notifications about the event update (for example, title changes, etc.). One of: `all`, `externalOnly`, `none`. |
| `supportsAttachments` | query | boolean |  | Whether API client performing operation supports event attachments. |
