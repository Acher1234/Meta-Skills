# `gws calendar freebusy`

Google Calendar API `v3` — resource `freebusy`. Back to [calendar](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema calendar.freebusy.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`query`](#query) |  | Returns free/busy information for a set of calendars. |

### `query`

Returns free/busy information for a set of calendars.

```bash
gws calendar freebusy query --json '{"groupExpansionMax":1,"timeMax":"2026-01-01T09:00:00Z","calendarExpansionMax":1,"timeZone":"…","timeMin":"2026-01-01T09:00:00Z"}'
```

- Output: `{"timeMax":"2026-01-01T09:00:00Z","timeMin":"2026-01-01T09:00:00Z"}`
