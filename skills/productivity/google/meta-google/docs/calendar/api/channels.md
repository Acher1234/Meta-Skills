# `gws calendar channels`

Google Calendar API `v3` — resource `channels`. Back to [calendar](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema calendar.channels.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`stop`](#stop) | ⚠️ | Stop watching resources through this channel |

### `stop`  ⚠️ write

Stop watching resources through this channel

```bash
gws calendar channels stop --json '{…}'
```

- HTTP: `POST channels/stop`
- Body `--json`: `Channel` — `kind`, `resourceId`, `address`, `id`, `resourceUri`, `params`, `token`, `expiration`, …
- Scopes: `calendar`, `calendar.acls`, `calendar.acls.readonly`, `calendar.app.created` …
