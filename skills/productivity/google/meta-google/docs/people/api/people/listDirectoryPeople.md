# `gws people people listDirectoryPeople`

People (Contacts) API `v1`. Resource index: [people](../people.md) · syntax and flags: [shared](../../../shared.md).

### `listDirectoryPeople`

Provides a list of domain profiles and domain contacts in the authenticated user's domain directory. When the `sync_token` is specified, resources deleted since the last sync will be returned as a person with `PersonMetadata.deleted` set to true. When the `page_token` or `sync_token` is specified, all other request parameters must match the first call.

```bash
gws people people listDirectoryPeople
```

- HTTP: `GET v1/people:listDirectoryPeople`
- Returns: `ListDirectoryPeopleResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `directory.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `mergeSources` | query | string[] |  | Optional. Additional data to merge into the directory sources if they are connected through verified join keys such as email addresses or phone numbers. One of: `DIRECTORY_MERGE_SOURCE_TYPE_UNSPECIFIED`, `DIRECTORY_MERGE_SOURCE_TYPE_CONTACT`. |
| `pageSize` | query | integer |  | Optional. The number of people to include in the response. |
| `pageToken` | query | string |  | Optional. A page token, received from a previous response `next_page_token`. |
| `readMask` | query | string |  | Required. A field mask to restrict which fields on each person are returned. |
| `requestSyncToken` | query | boolean |  | Optional. Whether the response should return `next_sync_token`. |
| `sources` | query | string[] |  | Required. Directory sources to return. One of: `DIRECTORY_SOURCE_TYPE_UNSPECIFIED`, `DIRECTORY_SOURCE_TYPE_DOMAIN_CONTACT`, `DIRECTORY_SOURCE_TYPE_DOMAIN_PROFILE`. |
| `syncToken` | query | string |  | Optional. A sync token, received from a previous response `next_sync_token` Provide this to retrieve only the resources changed since the last request. |
