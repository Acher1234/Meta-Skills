# `gws slides presentations`

Google Slides API `v1` — resource `presentations`. Back to [slides](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema slides.presentations.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`batchUpdate`](#batchupdate) | ⚠️ | Applies one or more updates to the presentation. |
| [`create`](#create) | ⚠️ | Creates a blank presentation using the title given in the request. |
| [`get`](#get) |  | Gets the latest version of the specified presentation. |

### `batchUpdate`  ⚠️ write

Applies one or more updates to the presentation. Each request is validated before being applied. If any request is not valid, then the entire request will fail and nothing will be applied. Some requests have replies to give you some information about how they are applied. Other requests do not need to return information; these each return an empty reply.

```bash
gws slides presentations batchUpdate --params '{"presentationId": "PRESENTATION_ID"}' --json '{}'
```

- Output: `{"presentationId":"…","commentUpdateState":"NO_UPDATES_REQUESTED","writeControl":{"requiredRevisionId":"…"}}`

| Param | Type | Req | Description |
|---|---|---|---|
| `presentationId` | string | ✓ | The presentation to apply the updates to. |

### `create`  ⚠️ write

Creates a blank presentation using the title given in the request. If a `presentationId` is provided, it is used as the ID of the new presentation. Otherwise, a new ID is generated. Other fields in the request, including any provided content, are ignored. Returns the created presentation.

```bash
gws slides presentations create --json '{"title":"…","locale":"…","layouts":[{"pageType":"SLIDE"}],"slides":[{"pageType":"SLIDE"}],"notesMaster":{"pageType":"SLIDE"}}'
```

- Output: `{"title":"…","comments":[{"status":"OPEN","anchorId":"…","plainTextQuote":"…"}],"commentsViewMode":"COMMENTS_VIEW_MODE_DEFAULT_FOR_CURRENT_ACCESS","locale":"…","layouts":[{"objectId":"…","pageType":"SLIDE","commentsViewMode":"COMMENTS_VIEW_MODE_DEFAULT_FOR_CURRENT_ACCESS"}]}`

### `get`

Gets the latest version of the specified presentation.

```bash
gws slides presentations get --params '{"presentationId": "PRESENTATION_ID_ID"}'
```

- Output: `{"title":"…","comments":[{"status":"OPEN","anchorId":"…","plainTextQuote":"…"}],"commentsViewMode":"COMMENTS_VIEW_MODE_DEFAULT_FOR_CURRENT_ACCESS","locale":"…","layouts":[{"objectId":"…","pageType":"SLIDE","commentsViewMode":"COMMENTS_VIEW_MODE_DEFAULT_FOR_CURRENT_ACCESS"}]}`

| Param | Type | Req | Description |
|---|---|---|---|
| `presentationId` | string | ✓ | The ID of the presentation to retrieve. |
| `commentsViewMode` | string |  | The comments view mode to apply to the presentation. One of: `COMMENTS_VIEW_MODE_UNSPECIFIED`, `COMMENTS_VIEW_MODE_DEFAULT_FOR_CURRENT_ACCESS`, `COMMENTS_VIEW_MODE_OMITTED`, `COMMENTS_VIEW_MODE_INCLUDED`. |
