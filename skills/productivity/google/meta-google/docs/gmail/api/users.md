# `gws gmail users`

Gmail API `v1` — resource `users`. Back to [gmail](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema gmail.users.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`getProfile`](#getprofile) |  | Gets the current user's Gmail profile. |
| [`stop`](#stop) | ⚠️ | Turn off push notification delivery for the given user mailbox. |
| [`watch`](#watch) | ⚠️ | Set up or update a push notification watch on the given user mailbox. |

### `getProfile`

Gets the current user's Gmail profile.

```bash
gws gmail users getProfile --params '{"userId": "me"}'
```

- HTTP: `GET gmail/v1/users/{userId}/profile`
- Returns: `Profile`
- Scopes: `https://mail.google.com/`, `gmail.compose`, `gmail.metadata`, `gmail.modify` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |

### `stop`  ⚠️ write

Turn off push notification delivery for the given user mailbox. For more information, see Configure push notifications in Gmail API.

```bash
gws gmail users stop --params '{"userId": "me"}'
```

- HTTP: `POST gmail/v1/users/{userId}/stop`
- Scopes: `https://mail.google.com/`, `gmail.metadata`, `gmail.modify`, `gmail.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |

### `watch`  ⚠️ write

Set up or update a push notification watch on the given user mailbox. For more information, see Configure push notifications in Gmail API.

```bash
gws gmail users watch --params '{"userId": "me"}' --json '{…}'
```

- HTTP: `POST gmail/v1/users/{userId}/watch`
- Body `--json`: `WatchRequest` — `labelFilterAction`, `labelFilterBehavior`, `topicName`, `labelIds`
- Returns: `WatchResponse`
- Scopes: `https://mail.google.com/`, `gmail.metadata`, `gmail.modify`, `gmail.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
