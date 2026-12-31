# `gws calendar acl`

Google Calendar API `v3` — resource `acl`. Back to [calendar](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema calendar.acl.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`delete`](#delete) | ⚠️ | Deletes an access control rule. |
| [`get`](#get) |  | Returns an access control rule. |
| [`insert`](#insert) | ⚠️ | Creates an access control rule. |
| [`list`](#list) |  | Returns the rules in the access control list for the calendar. |
| [`patch`](#patch) | ⚠️ | Updates an access control rule. |
| [`update`](#update) | ⚠️ | Updates an access control rule. |
| [`watch`](#watch) | ⚠️ | Watch for changes to ACL resources. |

### `delete`  ⚠️ write

Deletes an access control rule.

```bash
gws calendar acl delete --params '{"calendarId": "primary", "ruleId": "RULE_ID"}'
```


| Param | Type | Req | Description |
|---|---|---|---|
| `calendarId` | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. |
| `ruleId` | string | ✓ | ACL rule identifier. |

### `get`

Returns an access control rule.

```bash
gws calendar acl get --params '{"calendarId": "primary", "ruleId": "RULE_ID"}'
```

- Output: `{"id":"…","role":"…","scope":{"type":"…","value":"…"}}`

| Param | Type | Req | Description |
|---|---|---|---|
| `calendarId` | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. |
| `ruleId` | string | ✓ | ACL rule identifier. |

### `insert`  ⚠️ write

Creates an access control rule.

```bash
gws calendar acl insert --params '{"calendarId": "primary"}' --json '{"role":"…","scope":{"type":"…","value":"…"}}'
```

- Output: `{"id":"…","role":"…","scope":{"type":"…","value":"…"}}`

| Param | Type | Req | Description |
|---|---|---|---|
| `calendarId` | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. |
| `sendNotifications` | boolean |  | Whether to send notifications about the calendar sharing change. |

### `list`

Returns the rules in the access control list for the calendar.

```bash
gws calendar acl list --params '{"calendarId": "primary"}'
```

- Output: `{"nextPageToken":"…","items":[{"id":"…","role":"…"}],"nextSyncToken":"…"}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `calendarId` | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. |
| `maxResults` | integer |  | Maximum number of entries returned on one result page. |
| `pageToken` | string |  | Token specifying which result page to return. |
| `showDeleted` | boolean |  | Whether to include deleted ACLs in the result. |
| `syncToken` | string |  | Token obtained from the nextSyncToken field returned on the last page of results from the previous list request. |

### `patch`  ⚠️ write

Updates an access control rule. This method supports patch semantics.

```bash
gws calendar acl patch --params '{"calendarId": "primary", "ruleId": "RULE_ID"}' --json '{"role":"…","scope":{"type":"…","value":"…"}}'
```

- Output: `{"id":"…","role":"…","scope":{"type":"…","value":"…"}}`

| Param | Type | Req | Description |
|---|---|---|---|
| `calendarId` | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. |
| `ruleId` | string | ✓ | ACL rule identifier. |
| `sendNotifications` | boolean |  | Whether to send notifications about the calendar sharing change. |

### `update`  ⚠️ write

Updates an access control rule.

```bash
gws calendar acl update --params '{"calendarId": "primary", "ruleId": "RULE_ID"}' --json '{"role":"…","scope":{"type":"…","value":"…"}}'
```

- Output: `{"id":"…","role":"…","scope":{"type":"…","value":"…"}}`

| Param | Type | Req | Description |
|---|---|---|---|
| `calendarId` | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. |
| `ruleId` | string | ✓ | ACL rule identifier. |
| `sendNotifications` | boolean |  | Whether to send notifications about the calendar sharing change. |

### `watch`  ⚠️ write

Watch for changes to ACL resources.

```bash
gws calendar acl watch --params '{"calendarId": "primary"}' --json '{"type":"…","address":"…","resourceUri":"…","token":"…","expiration":"1"}'
```

- Output: `{"id":"…","type":"…","address":"…","resourceId":"…","resourceUri":"…"}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `calendarId` | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. |
| `maxResults` | integer |  | Maximum number of entries returned on one result page. |
| `pageToken` | string |  | Token specifying which result page to return. |
| `showDeleted` | boolean |  | Whether to include deleted ACLs in the result. |
| `syncToken` | string |  | Token obtained from the nextSyncToken field returned on the last page of results from the previous list request. |
