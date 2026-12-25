# `gws people people updateContact`

People (Contacts) API `v1`. Resource index: [people](../people.md) · syntax and flags: [shared](../../../shared.md).

### `updateContact`  ⚠️ write

Update contact data for an existing contact person.

```bash
gws people people updateContact --params '{"resourceName": "people/PEOPLE_ID"}' --json '{…}'
```

- HTTP: `PATCH v1/people/{peopleId}:updateContact`
- Body `--json`: `Person` — `relationshipStatuses`, `organizations`, `metadata`, `fileAses`, `relations`, `photos`, `miscKeywords`, `emailAddresses`, …
- Returns: `Person`
- Scopes: `contacts`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `resourceName` | path | string | ✓ | The resource name for the person, assigned by the server. |
| `personFields` | query | string |  | Optional. A field mask to restrict which fields on each person are returned. |
| `sources` | query | string[] |  | Optional. A mask of what source types to return. One of: `READ_SOURCE_TYPE_UNSPECIFIED`, `READ_SOURCE_TYPE_PROFILE`, `READ_SOURCE_TYPE_CONTACT`, `READ_SOURCE_TYPE_DOMAIN_CONTACT`, `READ_SOURCE_TYPE_OTHER_CONTACT`. |
| `updatePersonFields` | query | string |  | Required. A field mask to restrict which fields on the person are updated. |
