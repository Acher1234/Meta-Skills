# `gws forms forms responses`

Google Forms API `v1` — resource `forms.responses`. Back to [forms](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema forms.forms.responses.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Get one response from the form. |
| [`list`](#list) |  | List a form's responses. |

### `get`

Get one response from the form.

```bash
gws forms forms responses get --params '{"formId": "FORM_ID", "responseId": "RESPONSE_ID"}'
```

- Output: `{"totalScore":1,"formId":"…","responseId":"…","createTime":"2026-01-01T09:00:00Z","lastSubmittedTime":"2026-01-01T09:00:00Z"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `formId` | string | ✓ | Required. The form ID. |
| `responseId` | string | ✓ | Required. The response ID within the form. |

### `list`

List a form's responses.

```bash
gws forms forms responses list --params '{"formId": "FORM_ID"}'
```

- Output: `{"responses":[{"totalScore":1,"formId":"…","responseId":"…"}],"nextPageToken":"…"}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `formId` | string | ✓ | Required. ID of the Form whose responses to list. |
| `filter` | string |  | Which form responses to return. |
| `pageSize` | integer |  | The maximum number of responses to return. |
| `pageToken` | string |  | A page token returned by a previous list response. |
