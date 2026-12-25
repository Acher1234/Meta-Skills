# `gws people people getBatchGet`

People (Contacts) API `v1`. Resource index: [people](../people.md) · syntax and flags: [shared](../../../shared.md).

### `getBatchGet`

Provides information about a list of specific people by specifying a list of requested resource names. Use `people/me` to indicate the authenticated user. The request returns a 400 error if 'personFields' is not specified.

```bash
gws people people getBatchGet
```

- HTTP: `GET v1/people:batchGet`
- Returns: `GetPeopleResponse`
- Scopes: `contacts`, `contacts.other.readonly`, `contacts.readonly`, `directory.readonly` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `personFields` | query | string |  | Required. A field mask to restrict which fields on each person are returned. |
| `requestMask.includeField` | query | string |  | Required. Comma-separated list of person fields to be included in the response. |
| `resourceNames` | query | string[] |  | Required. The resource names of the people to provide information about. |
| `sources` | query | string[] |  | Optional. A mask of what source types to return. One of: `READ_SOURCE_TYPE_UNSPECIFIED`, `READ_SOURCE_TYPE_PROFILE`, `READ_SOURCE_TYPE_CONTACT`, `READ_SOURCE_TYPE_DOMAIN_CONTACT`, `READ_SOURCE_TYPE_OTHER_CONTACT`. |
