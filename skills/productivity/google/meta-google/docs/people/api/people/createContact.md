# `gws people people createContact`

People (Contacts) API `v1`. Resource index: [people](../people.md) · syntax and flags: [shared](../../../shared.md).

### `createContact`  ⚠️ write

Create a new contact and return the person resource for that contact. The request returns a 400 error if more than one field is specified on a field that is a singleton for contact sources: * biographies * birthdays * genders * names Mutate requests for the same user should be sent sequentially to avoid increased latency and failures.

```bash
gws people people createContact --json '{…}'
```

- HTTP: `POST v1/people:createContact`
- Body `--json`: `Person` — `relationshipStatuses`, `organizations`, `metadata`, `fileAses`, `relations`, `photos`, `miscKeywords`, `emailAddresses`, …
- Returns: `Person`
- Scopes: `contacts`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `personFields` | query | string |  | Required. A field mask to restrict which fields on each person are returned. |
| `sources` | query | string[] |  | Optional. A mask of what source types to return. One of: `READ_SOURCE_TYPE_UNSPECIFIED`, `READ_SOURCE_TYPE_PROFILE`, `READ_SOURCE_TYPE_CONTACT`, `READ_SOURCE_TYPE_DOMAIN_CONTACT`, `READ_SOURCE_TYPE_OTHER_CONTACT`. |
