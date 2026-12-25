# `gws calendar colors`

Google Calendar API `v3` — resource `colors`. Back to [calendar](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema calendar.colors.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Returns the color definitions for calendars and events. |

### `get`

Returns the color definitions for calendars and events.

```bash
gws calendar colors get
```

- HTTP: `GET colors`
- Returns: `Colors`
- Scopes: `calendar`, `calendar.app.created`, `calendar.calendarlist`, `calendar.calendarlist.readonly` …
