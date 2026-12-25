# `gws people people getBatchGet`

People (Contacts) API `v1`. Resource index: [people](../people.md) · syntax and flags: [shared](../../../shared.md).

### `getBatchGet`

Provides information about a list of specific people by specifying a list of requested resource names.

```bash
gws people people getBatchGet
```

- HTTP: `GET v1/people:batchGet`
- Returns: `GetPeopleResponse`
- Scopes: `contacts`, `contacts.other.readonly`, `contacts.readonly`, `directory.readonly` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `personFields` | query | string |  | Required. A field mask to restrict which fields on each person are returned. Multiple fields can be specified by separating them with commas. Valid values are: * addresses * ageRanges * biographies * birthdays * calenda… |
| `requestMask.includeField` | query | string |  | Required. Comma-separated list of person fields to be included in the response. Each path should start with `person.`: for example, `person.names` or `person.photos`. |
| `resourceNames` | query | string[] |  | Required. The resource names of the people to provide information about. It's repeatable. The URL query parameter should be resourceNames=<name1>&resourceNames=<name2>&... - To get information about the authenticated us… |
| `sources` | query | string[] |  | Optional. A mask of what source types to return. Defaults to READ_SOURCE_TYPE_CONTACT and READ_SOURCE_TYPE_PROFILE if not set. One of: `READ_SOURCE_TYPE_UNSPECIFIED`, `READ_SOURCE_TYPE_PROFILE`, `READ_SOURCE_TYPE_CONTACT`, `READ_SOURCE_TYPE_DOMAIN_CONTACT`, `READ_SOURCE_TYPE_OTHER_CONTACT`. |
