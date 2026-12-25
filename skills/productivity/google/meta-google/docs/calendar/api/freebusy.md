# `gws calendar freebusy`

Google Calendar API `v3` — resource `freebusy`. Back to [calendar](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema calendar.freebusy.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`query`](#query) |  | Returns free/busy information for a set of calendars. |

### `query`

Returns free/busy information for a set of calendars.

```bash
gws calendar freebusy query --json '{…}'
```

- HTTP: `POST freeBusy`
- Body `--json`: `FreeBusyRequest` — `groupExpansionMax`, `items`, `timeMax`, `calendarExpansionMax`, `timeZone`, `timeMin`
- Returns: `FreeBusyResponse`
- Scopes: `calendar`, `calendar.events.freebusy`, `calendar.freebusy`, `calendar.readonly`
