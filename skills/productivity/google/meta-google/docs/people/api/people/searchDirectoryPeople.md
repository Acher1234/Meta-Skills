# `gws people people searchDirectoryPeople`

People (Contacts) API `v1`. Resource index: [people](../people.md) · syntax and flags: [shared](../../../shared.md).

### `searchDirectoryPeople`

Provides a list of domain profiles and domain contacts in the authenticated user's domain directory that match the search query.

```bash
gws people people searchDirectoryPeople
```

- HTTP: `GET v1/people:searchDirectoryPeople`
- Returns: `SearchDirectoryPeopleResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `directory.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `mergeSources` | query | string[] |  | Optional. Additional data to merge into the directory sources if they are connected through verified join keys such as email addresses or phone numbers. One of: `DIRECTORY_MERGE_SOURCE_TYPE_UNSPECIFIED`, `DIRECTORY_MERGE_SOURCE_TYPE_CONTACT`. |
| `pageSize` | query | integer |  | Optional. The number of people to include in the response. Valid values are between 1 and 500, inclusive. Defaults to 100 if not set or set to 0. |
| `pageToken` | query | string |  | Optional. A page token, received from a previous response `next_page_token`. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `SearchDirectoryPeople` must match the first c… |
| `query` | query | string |  | Required. Prefix query that matches fields in the person. Does NOT use the read_mask for determining what fields to match. |
| `readMask` | query | string |  | Required. A field mask to restrict which fields on each person are returned. Multiple fields can be specified by separating them with commas. Valid values are: * addresses * ageRanges * biographies * birthdays * calenda… |
| `sources` | query | string[] |  | Required. Directory sources to return. One of: `DIRECTORY_SOURCE_TYPE_UNSPECIFIED`, `DIRECTORY_SOURCE_TYPE_DOMAIN_CONTACT`, `DIRECTORY_SOURCE_TYPE_DOMAIN_PROFILE`. |
