# `gws drive channels`

Google Drive API `v3` — resource `channels`. Back to [drive](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema drive.channels.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`stop`](#stop) | ⚠️ | Stops watching resources through this channel. |

### `stop`  ⚠️ write

Stops watching resources through this channel. For more information, see Notifications for resource changes.

```bash
gws drive channels stop --json '{…}'
```

- HTTP: `POST channels/stop`
- Body `--json`: `Channel` — `resourceUri`, `expiration`, `address`, `type`, `kind`, `resourceId`, `payload`, `params`, …
- Scopes: `drive`, `drive.appdata`, `drive.file`, `drive.meet.readonly` …
