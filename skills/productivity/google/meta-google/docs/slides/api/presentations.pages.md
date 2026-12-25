# `gws slides presentations pages`

Google Slides API `v1` — resource `presentations.pages`. Back to [slides](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema slides.presentations.pages.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Gets the latest version of the specified page in the presentation. |
| [`getThumbnail`](#getthumbnail) |  | Generates a thumbnail of the latest version of the specified page in the presentation and returns a URL to the… |

### `get`

Gets the latest version of the specified page in the presentation.

```bash
gws slides presentations pages get --params '{"presentationId": "PRESENTATION_ID", "pageObjectId": "PAGE_OBJECT_ID"}'
```

- HTTP: `GET v1/presentations/{presentationId}/pages/{pageObjectId}`
- Returns: `Page`
- Scopes: `drive`, `drive.file`, `drive.readonly`, `presentations` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `presentationId` | path | string | ✓ | The ID of the presentation to retrieve. |
| `pageObjectId` | path | string | ✓ | The object ID of the page to retrieve. |
| `commentsViewMode` | query | string |  | The comments view mode to apply to the page. One of: `COMMENTS_VIEW_MODE_UNSPECIFIED`, `COMMENTS_VIEW_MODE_DEFAULT_FOR_CURRENT_ACCESS`, `COMMENTS_VIEW_MODE_OMITTED`, `COMMENTS_VIEW_MODE_INCLUDED`. |

### `getThumbnail`

Generates a thumbnail of the latest version of the specified page in the presentation and returns a URL to the thumbnail image. This request counts as an expensive read request for quota purposes.

```bash
gws slides presentations pages getThumbnail --params '{"presentationId": "PRESENTATION_ID", "pageObjectId": "PAGE_OBJECT_ID"}'
```

- HTTP: `GET v1/presentations/{presentationId}/pages/{pageObjectId}/thumbnail`
- Returns: `Thumbnail`
- Scopes: `drive`, `drive.file`, `drive.readonly`, `presentations` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `presentationId` | path | string | ✓ | The ID of the presentation to retrieve. |
| `pageObjectId` | path | string | ✓ | The object ID of the page whose thumbnail to retrieve. |
| `thumbnailProperties.mimeType` | query | string |  | The optional mime type of the thumbnail image. One of: `PNG`. |
| `thumbnailProperties.thumbnailSize` | query | string |  | The optional thumbnail image size. One of: `THUMBNAIL_SIZE_UNSPECIFIED`, `LARGE`, `MEDIUM`, `SMALL`, `WIDTH2000_PX`. |
