# `gws keep media`

Google Keep API `v1` — resource `media`. Back to [keep](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema keep.media.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`download`](#download) |  | Gets an attachment. To download attachment media via REST requires the alt=media query parameter. |

### `download`

Gets an attachment. To download attachment media via REST requires the alt=media query parameter.

```bash
gws keep media download --params '{"name": "notes/NOTE_ID/attachments/ATTACHMENT_ID"}'
```

- HTTP: `GET v1/notes/{notesId}/attachments/{attachmentsId}`
- Returns: `Attachment`
- Binary content: add `"alt": "media"` and `-o FILE`
- Scopes: `keep`, `keep.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. The name of the attachment. |
| `mimeType` | query | string |  | The IANA MIME type format requested. |
