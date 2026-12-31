# `gws admin-reports activities`

Admin SDK — Reports API `reports_v1` — resource `activities`. Back to [admin-reports](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema admin-reports.activities.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`list`](#list) |  | Retrieves a list of activities for a specific customer's account and application such as the Admin console application… |
| [`watch`](#watch) | ⚠️ | Start receiving notifications for account activities. |

### `list`

Retrieves a list of activities for a specific customer's account and application such as the Admin console application or the Google Drive application. For more information, see the guides for administrator and Google Drive activity reports. For more information about the activity report's parameters, see the activity parameters reference guides.

```bash
gws admin-reports activities list --params '{"userKey": "USER_KEY", "applicationName": "(access_evaluation)|(access_transparency)|(admin)|(admin_data_action)|(assignments)|(calendar)|(chat)|(chrome)|(classroom)|(cloud_search)|(contacts)|(context_aware_access)|(data_studio)|(data_migration)|(directory_sync)|(drive)|(gcp)|(gmail)|(gplus)|(graduation)|(groups)|(groups_enterprise)|(jamboard)|(keep)|(ldap)|(login)|(meet)|(meet_hardware)|(mobile)|(profile)|(rules)|(saml)|(token)|(user_accounts)|(vault)|(gemini_in_workspace_apps)|(tasks)|(takeout)|(voice)|(chrome_sync)|(workspace_studio)|(gemini_notebook)"}'
```

- Output: `{"items":[{"ipAddress":"…","isAgenticAction":true,"ownerDomain":"…"}],"nextPageToken":"…"}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `userKey` | string | ✓ | Represents the profile ID or the user email for which the data should be filtered. |
| `applicationName` | string | ✓ | Application name for which the events are to be retrieved. |
| `actorIpAddress` | string |  | The Internet Protocol (IP) Address of host where the event was performed. |
| `agentInfoFilter` | string |  | Optional. Filters on agent info fields in the activity. |
| `applicationInfoFilter` | string |  | Optional. Used to filter on the `oAuthClientId` field present in `ApplicationInfo` message. |
| `customerId` | string |  | The unique ID of the customer to retrieve data for. |
| `deviceFilter` | string |  | Optional. Used to filter on the fields present in `UserDeviceInfo` message like `deviceId`, `deviceType`, and `deviceOsVersion`. |
| `endTime` | string |  | Sets the end of the range of time shown in the report. |
| `eventName` | string |  | The name of the event being queried by the API. |
| `filters` | string |  | The `filters` query string is a comma-separated list composed of event parameters manipulated by relational operators. |
| `groupIdFilter` | string |  | Comma separated group ids (obfuscated) on which user activities are filtered, i.e. |
| `includeSensitiveData` | boolean |  | Optional. When set to `true`, this field allows sensitive user-generated content to be included in the returned audit logs. |
| `maxResults` | integer |  | Determines how many activity records are shown on each response page. Default `1000`. |
| `networkInfoFilter` | string |  | Optional. Used to filter on the `regionCode` field present in `NetworkInfo` message. |
| `orgUnitID` | string |  | ID of the organizational unit to report on. Default ``. |
| `pageToken` | string |  | The token to specify next page. |
| `resourceDetailsFilter` | string |  | Optional. The `resourceDetailsFilter` query string is an AND separated list composed of Resource Details fields manipulated by relational operators. |
| `startTime` | string |  | Sets the beginning of the range of time shown in the report. |
| `statusFilter` | string |  | Optional. Used to filter on the `statusCode` field present in `Status` message. |

### `watch`  ⚠️ write

Start receiving notifications for account activities. For more information, see Receiving Push Notifications.

```bash
gws admin-reports activities watch --params '{"userKey": "USER_KEY", "applicationName": "(access_transparency)|(admin)|(calendar)|(chat)|(chrome)|(classroom)|(context_aware_access)|(data_studio)|(drive)|(gcp)|(gplus)|(groups)|(groups_enterprise)|(jamboard)|(keep)|(login)|(meet)|(mobile)|(rules)|(saml)|(token)|(user_accounts)"}' --json '{"type":"…","address":"…","payload":true,"token":"…","resourceUri":"…"}'
```

- Output: `{"id":"…","type":"…","address":"…","payload":true,"token":"…"}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `userKey` | string | ✓ | Represents the profile ID or the user email for which the data should be filtered. |
| `applicationName` | string | ✓ | Application name for which the events are to be retrieved. |
| `actorIpAddress` | string |  | The Internet Protocol (IP) Address of host where the event was performed. |
| `customerId` | string |  | The unique ID of the customer to retrieve data for. |
| `endTime` | string |  | Sets the end of the range of time shown in the report. |
| `eventName` | string |  | The name of the event being queried by the API. |
| `filters` | string |  | The `filters` query string is a comma-separated list composed of event parameters manipulated by relational operators. |
| `groupIdFilter` | string |  | `Deprecated`. This field is deprecated and is no longer supported. |
| `maxResults` | integer |  | Determines how many activity records are shown on each response page. Default `1000`. |
| `orgUnitID` | string |  | `Deprecated`. This field is deprecated and is no longer supported. Default ``. |
| `pageToken` | string |  | The token to specify next page. |
| `startTime` | string |  | Sets the beginning of the range of time shown in the report. |
