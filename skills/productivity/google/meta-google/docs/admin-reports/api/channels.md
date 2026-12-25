# `gws admin-reports channels`

Admin SDK — Reports API `reports_v1` — resource `channels`. Back to [admin-reports](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema admin-reports.channels.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`stop`](#stop) | ⚠️ | Stop watching resources through this channel. |

### `stop`  ⚠️ write

Stop watching resources through this channel.

```bash
gws admin-reports channels stop --json '{…}'
```

- HTTP: `POST admin/reports_v1/channels/stop`
- Body `--json`: `Channel` — `payload`, `id`, `address`, `resourceId`, `params`, `expiration`, `token`, `kind`, …
- Scopes: `admin.reports.audit.readonly`
