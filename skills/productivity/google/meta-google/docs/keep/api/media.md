# `gws keep media`

Google Keep API `v1` — resource `media`. Back to [keep](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema keep.media.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`download`](#download) |  | Gets an attachment. To download attachment media via REST requires the alt=media query parameter. |

### `download`

Gets an attachment. To download attachment media via REST requires the alt=media query parameter. Returns a 400 bad request error if attachment media is not available in the requested MIME type.

```bash
gws keep media download --params '{"name": "notes/NOTE_ID/attachments/ATTACHMENT_ID"}'
```

- Output: `{"name":"…","mimeType":["…"]}`
- Binary content: add `"alt": "media"` and `-o FILE`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Required. The name of the attachment. |
| `mimeType` | string |  | The IANA MIME type format requested. |
