# `gws events subscriptions`

Workspace Events API `v1` — resource `subscriptions`. Back to [events](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema events.subscriptions.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`create`](#create) | ⚠️ | Creates a Google Workspace subscription. |
| [`delete`](#delete) | ⚠️ | Deletes a Google Workspace subscription. |
| [`get`](#get) |  | Gets details about a Google Workspace subscription. |
| [`list`](#list) |  | Lists Google Workspace subscriptions. |
| [`patch`](#patch) | ⚠️ | Updates or renews a Google Workspace subscription. |
| [`reactivate`](#reactivate) | ⚠️ | Reactivates a suspended Google Workspace subscription. |

### `create`  ⚠️ write

Creates a Google Workspace subscription.

```bash
gws events subscriptions create --json '{…}'
```

- HTTP: `POST v1/subscriptions`
- Body `--json`: `Subscription` — `targetResource`, `createTime`, `etag`, `eventTypes`, `reconciling`, `uid`, `notificationEndpoint`, `authority`, …
- Returns: `Operation`
- Scopes: `chat.app.all.memberships.readonly`, `chat.app.all.messages.readonly`, `chat.app.all.spaces.readonly`, `chat.app.all.users.readstate.readonly` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `validateOnly` | query | boolean |  | Optional. If set to `true`, validates and previews the request, but doesn't create the subscription. |

### `delete`  ⚠️ write

Deletes a Google Workspace subscription.

```bash
gws events subscriptions delete --params '{"name": "subscriptions/SUBSCRIPTION_ID"}'
```

- HTTP: `DELETE v1/subscriptions/{subscriptionsId}`
- Returns: `Operation`
- Scopes: `chat.bot`, `chat.memberships`, `chat.memberships.readonly`, `chat.messages` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. Resource name of the subscription to delete. Format: `subscriptions/{subscription}` |
| `allowMissing` | query | boolean |  | Optional. If set to `true` and the subscription isn't found, the request succeeds but doesn't delete the subscription. |
| `etag` | query | string |  | Optional. Etag of the subscription. If present, it must match with the server's etag. Otherwise, request fails with the status `ABORTED`. |
| `validateOnly` | query | boolean |  | Optional. If set to `true`, validates and previews the request, but doesn't delete the subscription. |

### `get`

Gets details about a Google Workspace subscription.

```bash
gws events subscriptions get --params '{"name": "subscriptions/SUBSCRIPTION_ID"}'
```

- HTTP: `GET v1/subscriptions/{subscriptionsId}`
- Returns: `Subscription`
- Scopes: `chat.bot`, `chat.memberships`, `chat.memberships.readonly`, `chat.messages` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. Resource name of the subscription. Format: `subscriptions/{subscription}` |

### `list`

Lists Google Workspace subscriptions.

```bash
gws events subscriptions list
```

- HTTP: `GET v1/subscriptions`
- Returns: `ListSubscriptionsResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `chat.bot`, `chat.memberships`, `chat.memberships.readonly`, `chat.messages` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `filter` | query | string |  | Required. A query filter. You can filter subscriptions by event type (`event_types`) and target resource (`target_resource`). You must specify at least one event type in your query. To filter for multiple event types, u… |
| `pageSize` | query | integer |  | Optional. The maximum number of subscriptions to return. The service might return fewer than this value. If unspecified or set to `0`, up to 50 subscriptions are returned. The maximum value is 100. If you specify a valu… |
| `pageToken` | query | string |  | Optional. A page token, received from a previous list subscriptions call. Provide this parameter to retrieve the subsequent page. When paginating, the filter value should match the call that provided the page token. Pas… |

### `patch`  ⚠️ write

Updates or renews a Google Workspace subscription.

```bash
gws events subscriptions patch --params '{"name": "subscriptions/SUBSCRIPTION_ID"}' --json '{…}'
```

- HTTP: `PATCH v1/subscriptions/{subscriptionsId}`
- Body `--json`: `Subscription` — `targetResource`, `createTime`, `etag`, `eventTypes`, `reconciling`, `uid`, `notificationEndpoint`, `authority`, …
- Returns: `Operation`
- Scopes: `chat.app.all.memberships.readonly`, `chat.app.all.messages.readonly`, `chat.app.all.spaces.readonly`, `chat.app.all.users.readstate.readonly` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Identifier. Resource name of the subscription. Format: `subscriptions/{subscription}` |
| `updateMask` | query | string |  | Optional. The field to update. If omitted, updates any fields included in the request. You can update one of the following fields in a subscription: * `expire_time`: The timestamp when the subscription expires. * `ttl`:… |
| `validateOnly` | query | boolean |  | Optional. If set to `true`, validates and previews the request, but doesn't update the subscription. |

### `reactivate`  ⚠️ write

Reactivates a suspended Google Workspace subscription.

```bash
gws events subscriptions reactivate --params '{"name": "subscriptions/SUBSCRIPTION_ID"}' --json '{…}'
```

- HTTP: `POST v1/subscriptions/{subscriptionsId}:reactivate`
- Body `--json`: `ReactivateSubscriptionRequest` — 
- Returns: `Operation`
- Scopes: `chat.app.all.memberships.readonly`, `chat.app.all.messages.readonly`, `chat.app.all.spaces.readonly`, `chat.app.all.users.readstate.readonly` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. Resource name of the subscription. Format: `subscriptions/{subscription}` |
