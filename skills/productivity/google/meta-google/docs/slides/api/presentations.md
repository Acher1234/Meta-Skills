# `gws slides presentations`

Google Slides API `v1` — resource `presentations`. Back to [slides](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema slides.presentations.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`batchUpdate`](#batchupdate) | ⚠️ | Applies one or more updates to the presentation. |
| [`create`](#create) | ⚠️ | Creates a blank presentation using the title given in the request. |
| [`get`](#get) |  | Gets the latest version of the specified presentation. |

### `batchUpdate`  ⚠️ write

Applies one or more updates to the presentation.

```bash
gws slides presentations batchUpdate --params '{"presentationId": "PRESENTATION_ID"}' --json '{…}'
```

- HTTP: `POST v1/presentations/{presentationId}:batchUpdate`
- Body `--json`: `BatchUpdatePresentationRequest` — `requests`, `writeControl`
- Returns: `BatchUpdatePresentationResponse`
- Scopes: `drive`, `drive.file`, `drive.readonly`, `presentations` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `presentationId` | path | string | ✓ | The presentation to apply the updates to. |

### `create`  ⚠️ write

Creates a blank presentation using the title given in the request.

```bash
gws slides presentations create --json '{…}'
```

- HTTP: `POST v1/presentations`
- Body `--json`: `Presentation` — `comments`, `commentsViewMode`, `locale`, `layouts`, `revisionId`, `presentationId`, `title`, `slides`, …
- Returns: `Presentation`
- Scopes: `drive`, `drive.file`, `presentations`

### `get`

Gets the latest version of the specified presentation.

```bash
gws slides presentations get --params '{"presentationId": "PRESENTATION_ID_ID"}'
```

- HTTP: `GET v1/presentations/{presentationsId}`
- Returns: `Presentation`
- Scopes: `drive`, `drive.file`, `drive.readonly`, `presentations` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `presentationId` | path | string | ✓ | The ID of the presentation to retrieve. |
| `commentsViewMode` | query | string |  | The comments view mode to apply to the presentation. One of: `COMMENTS_VIEW_MODE_UNSPECIFIED`, `COMMENTS_VIEW_MODE_DEFAULT_FOR_CURRENT_ACCESS`, `COMMENTS_VIEW_MODE_OMITTED`, `COMMENTS_VIEW_MODE_INCLUDED`. |
