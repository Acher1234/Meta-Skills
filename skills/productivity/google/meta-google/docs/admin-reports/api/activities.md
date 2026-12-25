# `gws admin-reports activities`

Admin SDK — Reports API `reports_v1` — resource `activities`. Back to [admin-reports](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema admin-reports.activities.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`list`](#list) |  | Retrieves a list of activities for a specific customer's account and application such as the Admin console application… |
| [`watch`](#watch) | ⚠️ | Start receiving notifications for account activities. |

### `list`

Retrieves a list of activities for a specific customer's account and application such as the Admin console application or the Google Drive application.

```bash
gws admin-reports activities list --params '{"userKey": "USER_KEY", "applicationName": "(access_evaluation)|(access_transparency)|(admin)|(admin_data_action)|(assignments)|(calendar)|(chat)|(chrome)|(classroom)|(cloud_search)|(contacts)|(context_aware_access)|(data_studio)|(data_migration)|(directory_sync)|(drive)|(gcp)|(gmail)|(gplus)|(graduation)|(groups)|(groups_enterprise)|(jamboard)|(keep)|(ldap)|(login)|(meet)|(meet_hardware)|(mobile)|(profile)|(rules)|(saml)|(token)|(user_accounts)|(vault)|(gemini_in_workspace_apps)|(tasks)|(takeout)|(voice)|(chrome_sync)|(workspace_studio)|(gemini_notebook)"}'
```

- HTTP: `GET admin/reports/v1/activity/users/{userKey}/applications/{applicationName}`
- Returns: `Activities`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `admin.reports.audit.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userKey` | path | string | ✓ | Represents the profile ID or the user email for which the data should be filtered. |
| `applicationName` | path | string | ✓ | Application name for which the events are to be retrieved. |
| `actorIpAddress` | query | string |  | The Internet Protocol (IP) Address of host where the event was performed. |
| `agentInfoFilter` | query | string |  | Optional. Filters on agent info fields in the activity. This filter gets applied in conjunction(AND) with other filters. Example: "agentInfoFilter=agentId=\"agent-id\" AND agentName=\"agent-name\" AND agentOwnerEmail=\"… |
| `applicationInfoFilter` | query | string |  | Optional. Used to filter on the `oAuthClientId` field present in `ApplicationInfo` message. **Usage** ``` GET...&applicationInfoFilter=oAuthClientId="clientId" GET...&applicationInfoFilter=oAuthClientId=%22clientId%22 `… |
| `customerId` | query | string |  | The unique ID of the customer to retrieve data for. |
| `deviceFilter` | query | string |  | Optional. Used to filter on the fields present in `UserDeviceInfo` message like `deviceId`, `deviceType`, and `deviceOsVersion`. **Usage** ``` GET...&deviceFilter=deviceId="123" GET...&deviceFilter=deviceType="ANDROID"… |
| `endTime` | query | string |  | Sets the end of the range of time shown in the report. |
| `eventName` | query | string |  | The name of the event being queried by the API. |
| `filters` | query | string |  | The `filters` query string is a comma-separated list composed of event parameters manipulated by relational operators. |
| `groupIdFilter` | query | string |  | Comma separated group ids (obfuscated) on which user activities are filtered, i.e. |
| `includeSensitiveData` | query | boolean |  | Optional. When set to `true`, this field allows sensitive user-generated content to be included in the returned audit logs. This parameter is supported only for Rules (DLP), Chat and Workspace Studio applications; using… |
| `maxResults` | query | integer |  | Determines how many activity records are shown on each response page. Default `1000`. |
| `networkInfoFilter` | query | string |  | Optional. Used to filter on the `regionCode` field present in `NetworkInfo` message. **Usage** ``` GET...&networkInfoFilter=regionCode="IN" GET...&networkInfoFilter=regionCode=%22IN%22 ``` |
| `orgUnitID` | query | string |  | ID of the organizational unit to report on. Default ``. |
| `pageToken` | query | string |  | The token to specify next page. |
| `resourceDetailsFilter` | query | string |  | Optional. The `resourceDetailsFilter` query string is an AND separated list composed of Resource Details fields manipulated by relational operators. Resource Details Filters are in the form `{resourceDetails.field1}{rel… |
| `startTime` | query | string |  | Sets the beginning of the range of time shown in the report. |
| `statusFilter` | query | string |  | Optional. Used to filter on the `statusCode` field present in `Status` message. **Usage** ``` GET...&statusFilter=statusCode="200" GET...&statusFilter=statusCode=%22200%22 ``` |

### `watch`  ⚠️ write

Start receiving notifications for account activities.

```bash
gws admin-reports activities watch --params '{"userKey": "USER_KEY", "applicationName": "(access_transparency)|(admin)|(calendar)|(chat)|(chrome)|(classroom)|(context_aware_access)|(data_studio)|(drive)|(gcp)|(gplus)|(groups)|(groups_enterprise)|(jamboard)|(keep)|(login)|(meet)|(mobile)|(rules)|(saml)|(token)|(user_accounts)"}' --json '{…}'
```

- HTTP: `POST admin/reports/v1/activity/users/{userKey}/applications/{applicationName}/watch`
- Body `--json`: `Channel` — `payload`, `id`, `address`, `resourceId`, `params`, `expiration`, `token`, `kind`, …
- Returns: `Channel`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `admin.reports.audit.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userKey` | path | string | ✓ | Represents the profile ID or the user email for which the data should be filtered. |
| `applicationName` | path | string | ✓ | Application name for which the events are to be retrieved. |
| `actorIpAddress` | query | string |  | The Internet Protocol (IP) Address of host where the event was performed. |
| `customerId` | query | string |  | The unique ID of the customer to retrieve data for. |
| `endTime` | query | string |  | Sets the end of the range of time shown in the report. |
| `eventName` | query | string |  | The name of the event being queried by the API. |
| `filters` | query | string |  | The `filters` query string is a comma-separated list composed of event parameters manipulated by relational operators. |
| `groupIdFilter` | query | string |  | `Deprecated`. This field is deprecated and is no longer supported. Comma separated group ids (obfuscated) on which user activities are filtered, i.e. the response will contain activities for only those users that are a… |
| `maxResults` | query | integer |  | Determines how many activity records are shown on each response page. Default `1000`. |
| `orgUnitID` | query | string |  | `Deprecated`. This field is deprecated and is no longer supported. ID of the organizational unit to report on. Activity records will be shown only for users who belong to the specified organizational unit. Data before D… Default ``. |
| `pageToken` | query | string |  | The token to specify next page. |
| `startTime` | query | string |  | Sets the beginning of the range of time shown in the report. |
