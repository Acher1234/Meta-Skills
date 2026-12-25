# `gws people people get`

People (Contacts) API `v1`. Resource index: [people](../people.md) · syntax and flags: [shared](../../../shared.md).

### `get`

Provides information about a person by specifying a resource name. Use `people/me` to indicate the authenticated user. The request returns a 400 error if 'personFields' is not specified.

```bash
gws people people get --params '{"resourceName": "people/PEOPLE_ID"}'
```

- HTTP: `GET v1/people/{peopleId}`
- Returns: `Person`
- Scopes: `contacts`, `contacts.other.readonly`, `contacts.readonly`, `directory.readonly` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `resourceName` | path | string | ✓ | Required. The resource name of the person to provide information about. |
| `personFields` | query | string |  | Required. A field mask to restrict which fields on the person are returned. |
| `requestMask.includeField` | query | string |  | Required. Comma-separated list of person fields to be included in the response. |
| `sources` | query | string[] |  | Optional. A mask of what source types to return. One of: `READ_SOURCE_TYPE_UNSPECIFIED`, `READ_SOURCE_TYPE_PROFILE`, `READ_SOURCE_TYPE_CONTACT`, `READ_SOURCE_TYPE_DOMAIN_CONTACT`, `READ_SOURCE_TYPE_OTHER_CONTACT`. |
