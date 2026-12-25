# `gws people people createContact`

People (Contacts) API `v1`. Resource index: [people](../people.md) · syntax and flags: [shared](../../../shared.md).

### `createContact`  ⚠️ write

Create a new contact and return the person resource for that contact.

```bash
gws people people createContact --json '{…}'
```

- HTTP: `POST v1/people:createContact`
- Body `--json`: `Person` — `names`, `birthdays`, `miscKeywords`, `calendarUrls`, `urls`, `braggingRights`, `coverPhotos`, `occupations`, …
- Returns: `Person`
- Scopes: `contacts`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `personFields` | query | string |  | Required. A field mask to restrict which fields on each person are returned. Multiple fields can be specified by separating them with commas. Defaults to all fields if not set. Valid values are: * addresses * ageRanges… |
| `sources` | query | string[] |  | Optional. A mask of what source types to return. Defaults to READ_SOURCE_TYPE_CONTACT and READ_SOURCE_TYPE_PROFILE if not set. One of: `READ_SOURCE_TYPE_UNSPECIFIED`, `READ_SOURCE_TYPE_PROFILE`, `READ_SOURCE_TYPE_CONTACT`, `READ_SOURCE_TYPE_DOMAIN_CONTACT`, `READ_SOURCE_TYPE_OTHER_CONTACT`. |
