# `gws people people updateContactPhoto`

People (Contacts) API `v1`. Resource index: [people](../people.md) · syntax and flags: [shared](../../../shared.md).

### `updateContactPhoto`  ⚠️ write

Update a contact's photo. Mutate requests for the same user should be sent sequentially to avoid increased latency and failures.

```bash
gws people people updateContactPhoto --params '{"resourceName": "people/PEOPLE_ID"}' --json '{…}'
```

- HTTP: `PATCH v1/people/{peopleId}:updateContactPhoto`
- Body `--json`: `UpdateContactPhotoRequest` — `photoBytes`, `sources`, `personFields`
- Returns: `UpdateContactPhotoResponse`
- Scopes: `contacts`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `resourceName` | path | string | ✓ | Required. Person resource name |
