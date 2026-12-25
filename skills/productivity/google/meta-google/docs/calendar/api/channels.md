# `gws calendar channels`

Google Calendar API `v3` — resource `channels`. Back to [calendar](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema calendar.channels.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`stop`](#stop) | ⚠️ | Stop watching resources through this channel |

### `stop`  ⚠️ write

Stop watching resources through this channel

```bash
gws calendar channels stop --json '{"type":"…","address":"…","resourceUri":"…","token":"…","expiration":"1"}'
```
