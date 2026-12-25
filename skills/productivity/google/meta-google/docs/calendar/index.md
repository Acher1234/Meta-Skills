# Google Calendar — `gws calendar`

API `calendar` `v3` · 38 methods in 8 resources · 2 helpers · Discovery revision `20261209`

Calendars, events, attendees, free/busy, ACLs and settings. `calendarId` `primary` = the user's main calendar. Times are RFC 3339 with offset (`2026-06-17T09:00:00+02:00`).

Syntax, flags, auth and safety rules: [shared](../shared.md).

## Common tasks

Agenda (today / week):

```bash
gws calendar +agenda --today
```

List events in a window:

```bash
gws calendar events list --params '{"calendarId": "primary", "timeMin": "2026-12-14T00:00:00Z", "timeMax": "2026-12-21T00:00:00Z", "singleEvents": true, "orderBy": "startTime"}'
```

Create an event:

```bash
gws calendar +insert --summary 'Standup' --start '2026-12-15T09:00:00+02:00' --end '2026-12-15T09:15:00+02:00' --attendee alice@example.com
```

Move / edit an event:

```bash
gws calendar events patch --params '{"calendarId": "primary", "eventId": "EVENT_ID"}' --json '{"summary": "New title"}'
```

Delete an event:

```bash
gws calendar events delete --params '{"calendarId": "primary", "eventId": "EVENT_ID"}'
```

Find free time:

```bash
gws calendar freebusy query --json '{"timeMin": "2026-12-15T08:00:00Z", "timeMax": "2026-12-15T18:00:00Z", "items": [{"id": "primary"}]}'
```

List my calendars:

```bash
gws calendar calendarList list
```

## Good to know

- `singleEvents: true` expands recurring events; required for `orderBy: startTime`.

## Helpers (`+` commands)

Hand-written shortcuts, prefixed with `+`.

| Command | Write | What it does | Doc |
|---|---|---|---|
| `gws calendar +agenda` |  | Show upcoming events across all calendars. | [helpers/agenda.md](helpers/agenda.md) |
| `gws calendar +insert` | ⚠️ | Create a new event. | [helpers/insert.md](helpers/insert.md) |

## API resources

Every method of the API, one file per resource (params, body, scopes, example).

| Command prefix | Methods | Doc |
|---|---|---|
| `gws calendar acl` | `delete`, `get`, `insert`, `list`, `patch`, `update`, `watch` | [api/acl.md](api/acl.md) |
| `gws calendar calendarList` | `delete`, `get`, `insert`, `list`, `patch`, `update`, `watch` | [api/calendarList.md](api/calendarList.md) |
| `gws calendar calendars` | `clear`, `delete`, `get`, `insert`, `patch`, `transferOwnership`, `update` | [api/calendars.md](api/calendars.md) |
| `gws calendar channels` | `stop` | [api/channels.md](api/channels.md) |
| `gws calendar colors` | `get` | [api/colors.md](api/colors.md) |
| `gws calendar events` | `delete`, `get`, `import`, `insert`, `instances`, `list`, `move`, `patch`, `quickAdd`, `update`, `watch` | [api/events.md](api/events.md) |
| `gws calendar freebusy` | `query` | [api/freebusy.md](api/freebusy.md) |
| `gws calendar settings` | `get`, `list`, `watch` | [api/settings.md](api/settings.md) |

## Inspect from the CLI

```bash
gws calendar --help                 # resources + helpers
gws calendar <resource> --help      # methods of a resource
gws schema calendar.acl.delete   # params + body schema of one method
```
