# `gws forms forms`

Google Forms API `v1` — resource `forms`. Back to [forms](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema forms.forms.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`batchUpdate`](#batchupdate) | ⚠️ | Change the form with a batch of updates. |
| [`create`](#create) | ⚠️ | Create a new form using the title given in the provided form message in the request. |
| [`get`](#get) |  | Get a form. |
| [`setPublishSettings`](#setpublishsettings) | ⚠️ | Updates the publish settings of a form. |

### `batchUpdate`  ⚠️ write

Change the form with a batch of updates.

```bash
gws forms forms batchUpdate --params '{"formId": "FORM_ID"}' --json '{…}'
```

- HTTP: `POST v1/forms/{formId}:batchUpdate`
- Body `--json`: `BatchUpdateFormRequest` — `writeControl`, `requests`, `includeFormInResponse`
- Returns: `BatchUpdateFormResponse`
- Scopes: `drive`, `drive.file`, `forms.body`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `formId` | path | string | ✓ | Required. The form ID. |

### `create`  ⚠️ write

Create a new form using the title given in the provided form message in the request.

```bash
gws forms forms create --json '{…}'
```

- HTTP: `POST v1/forms`
- Body `--json`: `Form` — `items`, `formId`, `settings`, `info`, `revisionId`, `responderUri`, `publishSettings`, `linkedSheetId`
- Returns: `Form`
- Scopes: `drive`, `drive.file`, `forms.body`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `unpublished` | query | boolean |  | Optional. Whether the form is unpublished. If set to `true`, the form doesn't accept responses. If set to `false` or unset, the form is published and accepts responses. |

### `get`

Get a form.

```bash
gws forms forms get --params '{"formId": "FORM_ID"}'
```

- HTTP: `GET v1/forms/{formId}`
- Returns: `Form`
- Scopes: `drive`, `drive.file`, `drive.readonly`, `forms.body` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `formId` | path | string | ✓ | Required. The form ID. |

### `setPublishSettings`  ⚠️ write

Updates the publish settings of a form.

```bash
gws forms forms setPublishSettings --params '{"formId": "FORM_ID"}' --json '{…}'
```

- HTTP: `POST v1/forms/{formId}:setPublishSettings`
- Body `--json`: `SetPublishSettingsRequest` — `updateMask`, `publishSettings`
- Returns: `SetPublishSettingsResponse`
- Scopes: `drive`, `drive.file`, `forms.body`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `formId` | path | string | ✓ | Required. The ID of the form. You can get the id from Form.form_id field. |
