# `gws people people searchContacts`

People (Contacts) API `v1`. Resource index: [people](../people.md) · syntax and flags: [shared](../../../shared.md).

### `searchContacts`

Provides a list of contacts in the authenticated user's grouped contacts that matches the search query.

```bash
gws people people searchContacts
```

- HTTP: `GET v1/people:searchContacts`
- Returns: `SearchResponse`
- Scopes: `contacts`, `contacts.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `pageSize` | query | integer |  | Optional. The number of results to return. Defaults to 10 if field is not set, or set to 0. Values greater than 30 will be capped to 30. |
| `query` | query | string |  | Required. The plain-text query for the request. The query is used to match prefix phrases of the fields on a person. For example, a person with name "foo name" matches queries such as "f", "fo", "foo", "foo n", "nam", e… |
| `readMask` | query | string |  | Required. A field mask to restrict which fields on each person are returned. Multiple fields can be specified by separating them with commas. Valid values are: * addresses * ageRanges * biographies * birthdays * calenda… |
| `sources` | query | string[] |  | Optional. A mask of what source types to return. Defaults to READ_SOURCE_TYPE_CONTACT if not set. One of: `READ_SOURCE_TYPE_UNSPECIFIED`, `READ_SOURCE_TYPE_PROFILE`, `READ_SOURCE_TYPE_CONTACT`, `READ_SOURCE_TYPE_DOMAIN_CONTACT`, `READ_SOURCE_TYPE_OTHER_CONTACT`. |
