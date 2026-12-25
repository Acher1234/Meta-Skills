# `gws admin-reports channels`

Admin SDK — Reports API `reports_v1` — resource `channels`. Back to [admin-reports](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema admin-reports.channels.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`stop`](#stop) | ⚠️ | Stop watching resources through this channel. |

### `stop`  ⚠️ write

Stop watching resources through this channel.

```bash
gws admin-reports channels stop --json '{"type":"…","address":"…","payload":true,"token":"…","resourceUri":"…"}'
```
