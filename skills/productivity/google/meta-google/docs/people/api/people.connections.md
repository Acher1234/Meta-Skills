# `gws people people connections`

People (Contacts) API `v1` — resource `people.connections`. Back to [people](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema people.people.connections.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`list`](#list) |  | Provides a list of the authenticated user's contacts. |

### `list`

Provides a list of the authenticated user's contacts.

```bash
gws people people connections list --params '{"resourceName": "people/PEOPLE_ID"}'
```

- HTTP: `GET v1/people/{peopleId}/connections`
- Returns: `ListConnectionsResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `contacts`, `contacts.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `resourceName` | path | string | ✓ | Required. The resource name to return connections for. Only `people/me` is valid. |
| `pageSize` | query | integer |  | Optional. The number of connections to include in the response. Valid values are between 1 and 1000, inclusive. Defaults to 100 if not set or set to 0. |
| `pageToken` | query | string |  | Optional. A page token, received from a previous response `next_page_token`. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `people.connections.list` must match the first… |
| `personFields` | query | string |  | Required. A field mask to restrict which fields on each person are returned. Multiple fields can be specified by separating them with commas. Valid values are: * addresses * ageRanges * biographies * birthdays * calenda… |
| `requestMask.includeField` | query | string |  | Required. Comma-separated list of person fields to be included in the response. Each path should start with `person.`: for example, `person.names` or `person.photos`. |
| `requestSyncToken` | query | boolean |  | Optional. Whether the response should return `next_sync_token` on the last page of results. It can be used to get incremental changes since the last request by setting it on the request `sync_token`. More details about… |
| `sortOrder` | query | string |  | Optional. The order in which the connections should be sorted. Defaults to `LAST_MODIFIED_ASCENDING`. One of: `LAST_MODIFIED_ASCENDING`, `LAST_MODIFIED_DESCENDING`, `FIRST_NAME_ASCENDING`, `LAST_NAME_ASCENDING`. |
| `sources` | query | string[] |  | Optional. A mask of what source types to return. Defaults to READ_SOURCE_TYPE_CONTACT and READ_SOURCE_TYPE_PROFILE if not set. One of: `READ_SOURCE_TYPE_UNSPECIFIED`, `READ_SOURCE_TYPE_PROFILE`, `READ_SOURCE_TYPE_CONTACT`, `READ_SOURCE_TYPE_DOMAIN_CONTACT`, `READ_SOURCE_TYPE_OTHER_CONTACT`. |
| `syncToken` | query | string |  | Optional. A sync token, received from a previous response `next_sync_token` Provide this to retrieve only the resources changed since the last request. When syncing, all other parameters provided to `people.connections.… |
