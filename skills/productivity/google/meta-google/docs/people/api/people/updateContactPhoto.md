# `gws people people updateContactPhoto`

People (Contacts) API `v1`. Resource index: [people](../people.md) · syntax and flags: [shared](../../../shared.md).

### `updateContactPhoto`  ⚠️ write

Update a contact's photo. Mutate requests for the same user should be sent sequentially to avoid increased latency and failures.

```bash
gws people people updateContactPhoto --params '{"resourceName": "people/PEOPLE_ID"}' --json '{"sources":["READ_SOURCE_TYPE_PROFILE"],"photoBytes":"…","personFields":"…"}'
```

- Output: `{"person":{"resourceName":"…","ageRange":"LESS_THAN_EIGHTEEN"}}`

| Param | Type | Req | Description |
|---|---|---|---|
| `resourceName` | string | ✓ | Required. Person resource name |
