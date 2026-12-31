# `gws chat media`

Google Chat API `v1` — resource `media`. Back to [chat](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema chat.media.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`download`](#download) |  | Downloads media. Download is supported on the URI `/v1/media/{+name}?alt=media`. |
| [`upload`](#upload) | ⚠️ | Uploads an attachment. For an example, see Upload media as a file attachment. |

### `download`

Downloads media. Download is supported on the URI `/v1/media/{+name}?alt=media`.

```bash
gws chat media download --params '{"resourceName": "RESOURCE_NAME_ID"}'
```

- Output: `{"resourceName":"…"}`
- Binary content: add `"alt": "media"` and `-o FILE`

| Param | Type | Req | Description |
|---|---|---|---|
| `resourceName` | string | ✓ | Name of the media that is being downloaded. |

### `upload`  ⚠️ write

Uploads an attachment. For an example, see Upload media as a file attachment.

```bash
gws chat media upload --params '{"parent": "spaces/SPACE_ID"}' --json '{"filename":"…"}' [--upload FILE]
```

- Output: `{"attachmentDataRef":{"attachmentUploadToken":"…","resourceName":"…"}}`

| Param | Type | Req | Description |
|---|---|---|---|
| `parent` | string | ✓ | Required. Resource name of the Chat space in which the attachment is uploaded. |
