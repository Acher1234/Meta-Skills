# `gws calendar events watch`

Google Calendar API `v3`. Resource index: [events](../events.md) · syntax and flags: [shared](../../../shared.md).

### `watch`  ⚠️ write

Watch for changes to Events resources.

```bash
gws calendar events watch --params '{"calendarId": "primary"}' --json '{"type":"…","address":"…","resourceUri":"…","token":"…","expiration":"1"}'
```

- Output: `{"id":"…","type":"…","address":"…","resourceId":"…","resourceUri":"…"}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `calendarId` | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. |
| `alwaysIncludeEmail` | boolean |  | Deprecated and ignored. |
| `eventTypes` | string[] |  | Event types to return. Optional. One of: `birthday`, `default`, `focusTime`, `fromGmail`, `outOfOffice`, `workingLocation`. |
| `iCalUID` | string |  | Specifies an event ID in the iCalendar format to be provided in the response. |
| `maxAttendees` | integer |  | The maximum number of attendees to include in the response. |
| `maxResults` | integer |  | Maximum number of events returned on one result page. Default `250`. |
| `orderBy` | string |  | The order of the events returned in the result. One of: `startTime`, `updated`. |
| `pageToken` | string |  | Token specifying which result page to return. |
| `privateExtendedProperty` | string[] |  | Extended properties constraint specified as propertyName=value. |
| `q` | string |  | Free text search terms to find events that match these terms in the following fields: - summary - description - location - attendee's displayName - attendee's email - organizer's displayName - organizer's email -… |
| `sharedExtendedProperty` | string[] |  | Extended properties constraint specified as propertyName=value. |
| `showDeleted` | boolean |  | Whether to include deleted events (with status equals "cancelled") in the result. |
| `showHiddenInvitations` | boolean |  | Whether to include hidden invitations in the result. |
| `singleEvents` | boolean |  | Whether to expand recurring events into instances and only return single one-off events and instances of recurring events, but not the underlying recurring events themselves. |
| `syncToken` | string |  | Token obtained from the nextSyncToken field returned on the last page of results from the previous list request. |
| `timeMax` | string |  | Upper bound (exclusive) for an event's start time to filter by. |
| `timeMin` | string |  | Lower bound (exclusive) for an event's end time to filter by. |
| `timeZone` | string |  | Time zone used in the response. |
| `updatedMin` | string |  | Lower bound for an event's last modification time (as a RFC3339 timestamp) to filter by. |
