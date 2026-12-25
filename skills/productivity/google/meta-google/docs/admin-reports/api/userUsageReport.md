# `gws admin-reports userUsageReport`

Admin SDK — Reports API `reports_v1` — resource `userUsageReport`. Back to [admin-reports](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema admin-reports.userUsageReport.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Retrieves a report which is a collection of properties and statistics for a set of users with the account. |

### `get`

Retrieves a report which is a collection of properties and statistics for a set of users with the account. For more information, see the User Usage Report guide. For more information about the user report's parameters, see the Users Usage parameters reference guides.

```bash
gws admin-reports userUsageReport get --params '{"userKey": "USER_KEY", "date": "(\\d){4}-(\\d){2}-(\\d){2}"}'
```

- Output: `{"warnings":[{"message":"…","code":"…"}],"usageReports":[{"date":"…"}],"nextPageToken":"…"}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `userKey` | string | ✓ | Represents the profile ID or the user email for which the data should be filtered. |
| `date` | string | ✓ | Represents the date the usage occurred, based on UTC-8:00 (Pacific Standard Time). |
| `customerId` | string |  | The unique ID of the customer to retrieve data for. |
| `filters` | string |  | The `filters` query string is a comma-separated list of an application's event parameters where the parameter's value is manipulated by a relational operator. |
| `groupIdFilter` | string |  | Comma separated group ids (obfuscated) on which user activities are filtered, i.e. |
| `maxResults` | integer |  | Determines how many activity records are shown on each response page. Default `1000`. |
| `orgUnitID` | string |  | ID of the organizational unit to report on. Default ``. |
| `pageToken` | string |  | Token to specify next page. |
| `parameters` | string |  | The `parameters` query string is a comma-separated list of event parameters that refine a report's results. |
