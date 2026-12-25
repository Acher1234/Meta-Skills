# `gws events subscriptions`

Workspace Events API `v1` — resource `subscriptions`. Back to [events](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema events.subscriptions.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a Google Workspace subscription. |
| [`delete`](#delete) | ⚠️ | Deletes a Google Workspace subscription. |
| [`get`](#get) |  | Gets details about a Google Workspace subscription. |
| [`list`](#list) |  | Lists Google Workspace subscriptions. |
| [`patch`](#patch) | ⚠️ | Updates or renews a Google Workspace subscription. |
| [`reactivate`](#reactivate) | ⚠️ | Reactivates a suspended Google Workspace subscription. |

### `create`  ⚠️ write

Creates a Google Workspace subscription. To learn how to use this method, see Create a Google Workspace subscription. For a subscription on a Chat target resource, you can create a subscription as: - A Chat app subscribing to space events where the app is a member by specifying an authorization scope that begins with `chat.app` and getting one-time administrator approval.

```bash
gws events subscriptions create --json '{"name":"…","payloadOptions":{"fieldMask":"…","includeResource":true},"ttl":"…","targetResource":"…","driveOptions":{"includeDescendants":true}}'
```

- Output: `{"name":"…","error":{"message":"…","code":1},"done":true}`

| Param | Type | Req | Description |
|---|---|---|---|
| `validateOnly` | boolean |  | Optional. If set to `true`, validates and previews the request, but doesn't create the subscription. |

### `delete`  ⚠️ write

Deletes a Google Workspace subscription. To learn how to use this method, see Delete a Google Workspace subscription.

```bash
gws events subscriptions delete --params '{"name": "subscriptions/SUBSCRIPTION_ID"}'
```

- Output: `{"name":"…","error":{"message":"…","code":1},"done":true}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Required. Resource name of the subscription to delete. |
| `allowMissing` | boolean |  | Optional. If set to `true` and the subscription isn't found, the request succeeds but doesn't delete the subscription. |
| `etag` | string |  | Optional. Etag of the subscription. |
| `validateOnly` | boolean |  | Optional. If set to `true`, validates and previews the request, but doesn't delete the subscription. |

### `get`

Gets details about a Google Workspace subscription. To learn how to use this method, see Get details about a Google Workspace subscription.

```bash
gws events subscriptions get --params '{"name": "subscriptions/SUBSCRIPTION_ID"}'
```

- Output: `{"name":"…","userAuthority":"…","state":"ACTIVE","payloadOptions":{"fieldMask":"…","includeResource":true},"authority":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Required. Resource name of the subscription. |

### `list`

Lists Google Workspace subscriptions. To learn how to use this method, see List Google Workspace subscriptions.

```bash
gws events subscriptions list
```

- Output: `{"subscriptions":[{"name":"…","userAuthority":"…","state":"ACTIVE"}],"nextPageToken":"…"}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `filter` | string |  | Required. A query filter. You can filter subscriptions by event type (`event_types`) and target resource (`target_resource`). |
| `pageSize` | integer |  | Optional. The maximum number of subscriptions to return. |
| `pageToken` | string |  | Optional. A page token, received from a previous list subscriptions call. |

### `patch`  ⚠️ write

Updates or renews a Google Workspace subscription. To learn how to use this method, see Update or renew a Google Workspace subscription. For a subscription on a Chat target resource, you can update a subscription as: - A Chat app subscribing to space events where the app is a member by specifying an authorization scope that begins with `chat.app` and getting one-time administrator approval.

```bash
gws events subscriptions patch --params '{"name": "subscriptions/SUBSCRIPTION_ID"}' --json '{"name":"…","payloadOptions":{"fieldMask":"…","includeResource":true},"ttl":"…","targetResource":"…","driveOptions":{"includeDescendants":true}}'
```

- Output: `{"name":"…","error":{"message":"…","code":1},"done":true}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Identifier. Resource name of the subscription. |
| `updateMask` | string |  | Optional. The field to update. |
| `validateOnly` | boolean |  | Optional. If set to `true`, validates and previews the request, but doesn't update the subscription. |

### `reactivate`  ⚠️ write

Reactivates a suspended Google Workspace subscription. This method resets your subscription's `State` field to `ACTIVE`. Before you use this method, you must fix the error that suspended the subscription. This method will ignore or reject any subscription that isn't currently in a suspended state. To learn how to use this method, see Reactivate a Google Workspace subscription.

```bash
gws events subscriptions reactivate --params '{"name": "subscriptions/SUBSCRIPTION_ID"}' --json '{}'
```

- Output: `{"name":"…","error":{"message":"…","code":1},"done":true}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Required. Resource name of the subscription. |
