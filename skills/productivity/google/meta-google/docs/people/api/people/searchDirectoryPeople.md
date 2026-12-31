# `gws people people searchDirectoryPeople`

People (Contacts) API `v1`. Resource index: [people](../people.md) · syntax and flags: [shared](../../../shared.md).

### `searchDirectoryPeople`

Provides a list of domain profiles and domain contacts in the authenticated user's domain directory that match the search query.

```bash
gws people people searchDirectoryPeople
```

- Output: `{"people":[{"resourceName":"…","ageRange":"LESS_THAN_EIGHTEEN"}],"nextPageToken":"…","totalSize":1}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `mergeSources` | string[] |  | Optional. Additional data to merge into the directory sources if they are connected through verified join keys such as email addresses or phone numbers. One of: `DIRECTORY_MERGE_SOURCE_TYPE_UNSPECIFIED`, `DIRECTORY_MERGE_SOURCE_TYPE_CONTACT`. |
| `pageSize` | integer |  | Optional. The number of people to include in the response. |
| `pageToken` | string |  | Optional. A page token, received from a previous response `next_page_token`. |
| `query` | string |  | Required. Prefix query that matches fields in the person. |
| `readMask` | string |  | Required. A field mask to restrict which fields on each person are returned. |
| `sources` | string[] |  | Required. Directory sources to return. One of: `DIRECTORY_SOURCE_TYPE_UNSPECIFIED`, `DIRECTORY_SOURCE_TYPE_DOMAIN_CONTACT`, `DIRECTORY_SOURCE_TYPE_DOMAIN_PROFILE`. |
