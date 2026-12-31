# `gws people people connections`

People (Contacts) API `v1` — resource `people.connections`. Back to [people](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema people.people.connections.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`list`](#list) |  | Provides a list of the authenticated user's contacts. |

### `list`

Provides a list of the authenticated user's contacts. Sync tokens expire 7 days after the full sync. A request with an expired sync token will get an error with an google.rpc.ErrorInfo with reason "EXPIRED_SYNC_TOKEN". In the case of such an error clients should make a full sync request without a `sync_token`. The first page of a full sync request has an additional quota.

```bash
gws people people connections list --params '{"resourceName": "people/PEOPLE_ID"}'
```

- Output: `{"totalItems":1,"totalPeople":1,"nextPageToken":"…","nextSyncToken":"…","connections":[{"resourceName":"…","ageRange":"LESS_THAN_EIGHTEEN"}]}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `resourceName` | string | ✓ | Required. The resource name to return connections for. |
| `pageSize` | integer |  | Optional. The number of connections to include in the response. |
| `pageToken` | string |  | Optional. A page token, received from a previous response `next_page_token`. |
| `personFields` | string |  | Required. A field mask to restrict which fields on each person are returned. |
| `requestMask.includeField` | string |  | Required. Comma-separated list of person fields to be included in the response. |
| `requestSyncToken` | boolean |  | Optional. Whether the response should return `next_sync_token` on the last page of results. |
| `sortOrder` | string |  | Optional. The order in which the connections should be sorted. One of: `LAST_MODIFIED_ASCENDING`, `LAST_MODIFIED_DESCENDING`, `FIRST_NAME_ASCENDING`, `LAST_NAME_ASCENDING`. |
| `sources` | string[] |  | Optional. A mask of what source types to return. One of: `READ_SOURCE_TYPE_UNSPECIFIED`, `READ_SOURCE_TYPE_PROFILE`, `READ_SOURCE_TYPE_CONTACT`, `READ_SOURCE_TYPE_DOMAIN_CONTACT`, `READ_SOURCE_TYPE_OTHER_CONTACT`. |
| `syncToken` | string |  | Optional. A sync token, received from a previous response `next_sync_token` Provide this to retrieve only the resources changed since the last request. |
