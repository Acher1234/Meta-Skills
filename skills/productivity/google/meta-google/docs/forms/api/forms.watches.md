# `gws forms forms watches`

Google Forms API `v1` — resource `forms.watches`. Back to [forms](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema forms.forms.watches.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Create a new watch. If a watch ID is provided, it must be unused. |
| [`delete`](#delete) | ⚠️ | Delete a watch. |
| [`list`](#list) |  | Return a list of the watches owned by the invoking project. |
| [`renew`](#renew) | ⚠️ | Renew an existing watch for seven days. |

### `create`  ⚠️ write

Create a new watch. If a watch ID is provided, it must be unused. For each invoking project, the per form limit is one watch per Watch.EventType. A watch expires seven days after it is created (see Watch.expire_time).

```bash
gws forms forms watches create --params '{"formId": "FORM_ID"}' --json '{…}'
```

- HTTP: `POST v1/forms/{formId}/watches`
- Body `--json`: `CreateWatchRequest` — `watch`, `watchId`
- Returns: `Watch`
- Scopes: `drive`, `drive.file`, `drive.readonly`, `forms.body` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `formId` | path | string | ✓ | Required. ID of the Form to watch. |

### `delete`  ⚠️ write

Delete a watch.

```bash
gws forms forms watches delete --params '{"formId": "FORM_ID", "watchId": "WATCH_ID"}'
```

- HTTP: `DELETE v1/forms/{formId}/watches/{watchId}`
- Returns: `Empty`
- Scopes: `drive`, `drive.file`, `drive.readonly`, `forms.body` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `formId` | path | string | ✓ | Required. The ID of the Form. |
| `watchId` | path | string | ✓ | Required. The ID of the Watch to delete. |

### `list`

Return a list of the watches owned by the invoking project. The maximum number of watches is two: For each invoker, the limit is one for each event type per form.

```bash
gws forms forms watches list --params '{"formId": "FORM_ID"}'
```

- HTTP: `GET v1/forms/{formId}/watches`
- Returns: `ListWatchesResponse`
- Scopes: `drive`, `drive.file`, `drive.readonly`, `forms.body` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `formId` | path | string | ✓ | Required. ID of the Form whose watches to list. |

### `renew`  ⚠️ write

Renew an existing watch for seven days. The state of the watch after renewal is `ACTIVE`, and the `expire_time` is seven days from the renewal. Renewing a watch in an error state (e.g. `SUSPENDED`) succeeds if the error is no longer present, but fail otherwise. After a watch has expired, RenewWatch returns `NOT_FOUND`.

```bash
gws forms forms watches renew --params '{"formId": "FORM_ID", "watchId": "WATCH_ID"}' --json '{…}'
```

- HTTP: `POST v1/forms/{formId}/watches/{watchId}:renew`
- Body `--json`: `RenewWatchRequest` — 
- Returns: `Watch`
- Scopes: `drive`, `drive.file`, `drive.readonly`, `forms.body` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `formId` | path | string | ✓ | Required. The ID of the Form. |
| `watchId` | path | string | ✓ | Required. The ID of the Watch to renew. |
