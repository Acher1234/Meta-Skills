# `gws forms forms`

Google Forms API `v1` — resource `forms`. Back to [forms](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema forms.forms.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`batchUpdate`](#batchupdate) | ⚠️ | Change the form with a batch of updates. |
| [`create`](#create) | ⚠️ | Create a new form using the title given in the provided form message in the request. |
| [`get`](#get) |  | Get a form. |
| [`setPublishSettings`](#setpublishsettings) | ⚠️ | Updates the publish settings of a form. |

### `batchUpdate`  ⚠️ write

Change the form with a batch of updates.

```bash
gws forms forms batchUpdate --params '{"formId": "FORM_ID"}' --json '{"includeFormInResponse":true}'
```

- Output: `{"writeControl":{"targetRevisionId":"…","requiredRevisionId":"…"},"form":{"revisionId":"…","formId":"…","linkedSheetId":"…"}}`

| Param | Type | Req | Description |
|---|---|---|---|
| `formId` | string | ✓ | Required. The form ID. |

### `create`  ⚠️ write

Create a new form using the title given in the provided form message in the request. *Important:* Only the form.info.title and form.info.document_title fields are copied to the new form. All other fields including the form description, items and settings are disallowed.

```bash
gws forms forms create --json '{"settings":{"emailCollectionType":"DO_NOT_COLLECT"},"info":{"title":"…","description":"…"},"items":[{"title":"…","description":"…"}]}'
```

- Output: `{"settings":{"emailCollectionType":"DO_NOT_COLLECT"},"revisionId":"…","info":{"title":"…","description":"…","documentTitle":"…"},"formId":"…","items":[{"title":"…","description":"…","itemId":"…"}]}`

| Param | Type | Req | Description |
|---|---|---|---|
| `unpublished` | boolean |  | Optional. Whether the form is unpublished. |

### `get`

Get a form.

```bash
gws forms forms get --params '{"formId": "FORM_ID"}'
```

- Output: `{"settings":{"emailCollectionType":"DO_NOT_COLLECT"},"revisionId":"…","info":{"title":"…","description":"…","documentTitle":"…"},"formId":"…","items":[{"title":"…","description":"…","itemId":"…"}]}`

| Param | Type | Req | Description |
|---|---|---|---|
| `formId` | string | ✓ | Required. The form ID. |

### `setPublishSettings`  ⚠️ write

Updates the publish settings of a form. Legacy forms aren't supported because they don't have the `publish_settings` field.

```bash
gws forms forms setPublishSettings --params '{"formId": "FORM_ID"}' --json '{"updateMask":"…"}'
```

- Output: `{"formId":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `formId` | string | ✓ | Required. The ID of the form. |
