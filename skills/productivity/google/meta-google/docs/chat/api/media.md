# `gws chat media`

Google Chat API `v1` — resource `media`. Back to [chat](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema chat.media.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`download`](#download) |  | Downloads media. Download is supported on the URI `/v1/media/{+name}?alt=media`. |
| [`upload`](#upload) | ⚠️ | Uploads an attachment. For an example, see Upload media as a file attachment. |

### `download`

Downloads media. Download is supported on the URI `/v1/media/{+name}?alt=media`.

```bash
gws chat media download --params '{"resourceName": "RESOURCE_NAME_ID"}'
```

- HTTP: `GET v1/media/{mediaId}`
- Returns: `Media`
- Binary content: add `"alt": "media"` and `-o FILE`
- Scopes: `chat.bot`, `chat.messages`, `chat.messages.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `resourceName` | path | string | ✓ | Name of the media that is being downloaded. |

### `upload`  ⚠️ write

Uploads an attachment. For an example, see Upload media as a file attachment.

```bash
gws chat media upload --params '{"parent": "spaces/SPACE_ID"}' --json '{…}' [--upload FILE]
```

- HTTP: `POST v1/spaces/{spacesId}/attachments:upload`
- Body `--json`: `UploadAttachmentRequest` — `filename`
- Returns: `UploadAttachmentResponse`
- Scopes: `chat.bot`, `chat.import`, `chat.messages`, `chat.messages.create`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `parent` | path | string | ✓ | Required. Resource name of the Chat space in which the attachment is uploaded. |
