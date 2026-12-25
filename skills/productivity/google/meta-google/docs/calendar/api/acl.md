# `gws calendar acl`

Google Calendar API `v3` — resource `acl`. Back to [calendar](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema calendar.acl.<method>`.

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

- HTTP: `DELETE calendars/{calendarId}/acl/{ruleId}`
- Scopes: `calendar`, `calendar.acls`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `calendarId` | path | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. If you want to access the primary calendar of the currently logged in user, use the "primary" keyword. |
| `ruleId` | path | string | ✓ | ACL rule identifier. |

### `get`

Returns an access control rule.

```bash
gws calendar acl get --params '{"calendarId": "primary", "ruleId": "RULE_ID"}'
```

- HTTP: `GET calendars/{calendarId}/acl/{ruleId}`
- Returns: `AclRule`
- Scopes: `calendar`, `calendar.acls`, `calendar.acls.readonly`, `calendar.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `calendarId` | path | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. If you want to access the primary calendar of the currently logged in user, use the "primary" keyword. |
| `ruleId` | path | string | ✓ | ACL rule identifier. |

### `insert`  ⚠️ write

Creates an access control rule.

```bash
gws calendar acl insert --params '{"calendarId": "primary"}' --json '{…}'
```

- HTTP: `POST calendars/{calendarId}/acl`
- Body `--json`: `AclRule` — `id`, `role`, `scope`, `kind`, `etag`
- Returns: `AclRule`
- Scopes: `calendar`, `calendar.acls`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `calendarId` | path | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. If you want to access the primary calendar of the currently logged in user, use the "primary" keyword. |
| `sendNotifications` | query | boolean |  | Whether to send notifications about the calendar sharing change. |

### `list`

Returns the rules in the access control list for the calendar.

```bash
gws calendar acl list --params '{"calendarId": "primary"}'
```

- HTTP: `GET calendars/{calendarId}/acl`
- Returns: `Acl`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `calendar`, `calendar.acls`, `calendar.acls.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `calendarId` | path | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. If you want to access the primary calendar of the currently logged in user, use the "primary" keyword. |
| `maxResults` | query | integer |  | Maximum number of entries returned on one result page. |
| `pageToken` | query | string |  | Token specifying which result page to return. |
| `showDeleted` | query | boolean |  | Whether to include deleted ACLs in the result. |
| `syncToken` | query | string |  | Token obtained from the nextSyncToken field returned on the last page of results from the previous list request. |

### `patch`  ⚠️ write

Updates an access control rule.

```bash
gws calendar acl patch --params '{"calendarId": "primary", "ruleId": "RULE_ID"}' --json '{…}'
```

- HTTP: `PATCH calendars/{calendarId}/acl/{ruleId}`
- Body `--json`: `AclRule` — `id`, `role`, `scope`, `kind`, `etag`
- Returns: `AclRule`
- Scopes: `calendar`, `calendar.acls`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `calendarId` | path | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. If you want to access the primary calendar of the currently logged in user, use the "primary" keyword. |
| `ruleId` | path | string | ✓ | ACL rule identifier. |
| `sendNotifications` | query | boolean |  | Whether to send notifications about the calendar sharing change. |

### `update`  ⚠️ write

Updates an access control rule.

```bash
gws calendar acl update --params '{"calendarId": "primary", "ruleId": "RULE_ID"}' --json '{…}'
```

- HTTP: `PUT calendars/{calendarId}/acl/{ruleId}`
- Body `--json`: `AclRule` — `id`, `role`, `scope`, `kind`, `etag`
- Returns: `AclRule`
- Scopes: `calendar`, `calendar.acls`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `calendarId` | path | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. If you want to access the primary calendar of the currently logged in user, use the "primary" keyword. |
| `ruleId` | path | string | ✓ | ACL rule identifier. |
| `sendNotifications` | query | boolean |  | Whether to send notifications about the calendar sharing change. |

### `watch`  ⚠️ write

Watch for changes to ACL resources.

```bash
gws calendar acl watch --params '{"calendarId": "primary"}' --json '{…}'
```

- HTTP: `POST calendars/{calendarId}/acl/watch`
- Body `--json`: `Channel` — `id`, `kind`, `resourceUri`, `payload`, `resourceId`, `expiration`, `token`, `type`, …
- Returns: `Channel`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `calendar`, `calendar.acls`, `calendar.acls.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `calendarId` | path | string | ✓ | Calendar identifier. To retrieve calendar IDs call the calendarList.list method. If you want to access the primary calendar of the currently logged in user, use the "primary" keyword. |
| `maxResults` | query | integer |  | Maximum number of entries returned on one result page. |
| `pageToken` | query | string |  | Token specifying which result page to return. |
| `showDeleted` | query | boolean |  | Whether to include deleted ACLs in the result. |
| `syncToken` | query | string |  | Token obtained from the nextSyncToken field returned on the last page of results from the previous list request. |
