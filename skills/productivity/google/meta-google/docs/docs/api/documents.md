# `gws docs documents`

Google Docs API `v1` — resource `documents`. Back to [docs](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema docs.documents.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`batchUpdate`](#batchupdate) | ⚠️ | Applies one or more updates to the document. |
| [`create`](#create) | ⚠️ | Creates a blank document using the title given in the request. |
| [`get`](#get) |  | Gets the latest version of the specified document. |

### `batchUpdate`  ⚠️ write

Applies one or more updates to the document.

```bash
gws docs documents batchUpdate --params '{"documentId": "DOCUMENT_ID"}' --json '{…}'
```

- HTTP: `POST v1/documents/{documentId}:batchUpdate`
- Body `--json`: `BatchUpdateDocumentRequest` — `requests`, `writeControl`
- Returns: `BatchUpdateDocumentResponse`
- Scopes: `documents`, `drive`, `drive.file`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `documentId` | path | string | ✓ | The ID of the document to update. |

### `create`  ⚠️ write

Creates a blank document using the title given in the request.

```bash
gws docs documents create --json '{…}'
```

- HTTP: `POST v1/documents`
- Body `--json`: `Document` — `suggestedDocumentStyleChanges`, `footers`, `inlineObjects`, `tabs`, `lists`, `namedRanges`, `headers`, `commentsViewMode`, …
- Returns: `Document`
- Scopes: `documents`, `drive`, `drive.file`

### `get`

Gets the latest version of the specified document.

```bash
gws docs documents get --params '{"documentId": "DOCUMENT_ID"}'
```

- HTTP: `GET v1/documents/{documentId}`
- Returns: `Document`
- Scopes: `documents`, `documents.readonly`, `drive`, `drive.file` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `documentId` | path | string | ✓ | The ID of the document to retrieve. |
| `commentsViewMode` | query | string |  | The comments view mode to apply to the document. One of: `COMMENTS_VIEW_MODE_UNSPECIFIED`, `COMMENTS_VIEW_MODE_DEFAULT_FOR_CURRENT_ACCESS`, `COMMENTS_VIEW_MODE_OMITTED`, `COMMENTS_VIEW_MODE_INCLUDED`. |
| `includeTabsContent` | query | boolean |  | Whether to populate the `Document.tabs` field instead of the text content fields like `body` and `documentStyle` on `Document`. |
| `suggestionsViewMode` | query | string |  | The suggestions view mode to apply to the document. One of: `DEFAULT_FOR_CURRENT_ACCESS`, `SUGGESTIONS_INLINE`, `PREVIEW_SUGGESTIONS_ACCEPTED`, `PREVIEW_WITHOUT_SUGGESTIONS`. |
