# `gws drive channels`

Google Drive API `v3` — resource `channels`. Back to [drive](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema drive.channels.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`stop`](#stop) | ⚠️ | Stops watching resources through this channel. |

### `stop`  ⚠️ write

Stops watching resources through this channel. For more information, see Notifications for resource changes.

```bash
gws drive channels stop --json '{"type":"…","address":"…","resourceUri":"…","expiration":"1","payload":true}'
```
