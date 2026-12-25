# `gws admin-reports customerUsageReports`

Admin SDK — Reports API `reports_v1` — resource `customerUsageReports`. Back to [admin-reports](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema admin-reports.customerUsageReports.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`get`](#get) |  | Retrieves a report which is a collection of properties and statistics for a specific customer's account. |

### `get`

Retrieves a report which is a collection of properties and statistics for a specific customer's account. For more information, see the Customers Usage Report guide. For more information about the customer report's parameters, see the Customers Usage parameters reference guides.

```bash
gws admin-reports customerUsageReports get --params '{"date": "(\\d){4}-(\\d){2}-(\\d){2}"}'
```

- HTTP: `GET admin/reports/v1/usage/dates/{date}`
- Returns: `UsageReports`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `admin.reports.usage.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `date` | path | string | ✓ | Represents the date the usage occurred, based on UTC-8:00 (Pacific Standard Time). |
| `customerId` | query | string |  | The unique ID of the customer to retrieve data for. |
| `pageToken` | query | string |  | Token to specify next page. |
| `parameters` | query | string |  | The `parameters` query string is a comma-separated list of event parameters that refine a report's results. |
