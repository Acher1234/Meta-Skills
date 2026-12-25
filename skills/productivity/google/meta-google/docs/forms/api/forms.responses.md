# `gws forms forms responses`

Google Forms API `v1` — resource `forms.responses`. Back to [forms](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema forms.forms.responses.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Get one response from the form. |
| [`list`](#list) |  | List a form's responses. |

### `get`

Get one response from the form.

```bash
gws forms forms responses get --params '{"formId": "FORM_ID", "responseId": "RESPONSE_ID"}'
```

- HTTP: `GET v1/forms/{formId}/responses/{responseId}`
- Returns: `FormResponse`
- Scopes: `drive`, `drive.file`, `forms.responses.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `formId` | path | string | ✓ | Required. The form ID. |
| `responseId` | path | string | ✓ | Required. The response ID within the form. |

### `list`

List a form's responses.

```bash
gws forms forms responses list --params '{"formId": "FORM_ID"}'
```

- HTTP: `GET v1/forms/{formId}/responses`
- Returns: `ListFormResponsesResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `drive`, `drive.file`, `forms.responses.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `formId` | path | string | ✓ | Required. ID of the Form whose responses to list. |
| `filter` | query | string |  | Which form responses to return. |
| `pageSize` | query | integer |  | The maximum number of responses to return. |
| `pageToken` | query | string |  | A page token returned by a previous list response. |
