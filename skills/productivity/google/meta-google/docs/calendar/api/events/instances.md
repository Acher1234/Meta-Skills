# `gws calendar events instances`

Google Calendar API `v3`. Resource index: [events](../events.md) · syntax and flags: [shared](../../../shared.md).

### `instances`

Returns instances of the specified recurring event.

```bash
gws calendar events instances --params '{"calendarId": "primary", "eventId": "EVENT_ID"}'
```

- Output: `{"summary":"…","description":"…","items":[{"id":"…","summary":"…","description":"…"}],"defaultReminders":[{"method":"…","minutes":1}],"accessRole":"…"}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `calendarId` | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. |
| `eventId` | string | ✓ | Recurring event identifier. |
| `alwaysIncludeEmail` | boolean |  | Deprecated and ignored. A value will always be returned in the email field for the organizer, creator and attendees, even if no real email address is available (i.e. |
| `maxAttendees` | integer |  | The maximum number of attendees to include in the response. |
| `maxResults` | integer |  | Maximum number of events returned on one result page. |
| `originalStart` | string |  | The original start time of the instance in the result. |
| `pageToken` | string |  | Token specifying which result page to return. |
| `showDeleted` | boolean |  | Whether to include deleted events (with status equals "cancelled") in the result. |
| `timeMax` | string |  | Upper bound (exclusive) for an event's start time to filter by. |
| `timeMin` | string |  | Lower bound (inclusive) for an event's end time to filter by. |
| `timeZone` | string |  | Time zone used in the response. |
