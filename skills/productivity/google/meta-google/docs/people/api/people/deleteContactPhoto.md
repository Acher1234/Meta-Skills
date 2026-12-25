# `gws people people deleteContactPhoto`

People (Contacts) API `v1`. Resource index: [people](../people.md) · syntax and flags: [shared](../../../shared.md).

### `deleteContactPhoto`  ⚠️ write

Delete a contact's photo. Mutate requests for the same user should be done sequentially to avoid // lock contention.

```bash
gws people people deleteContactPhoto --params '{"resourceName": "people/PEOPLE_ID"}'
```

- Output: `{"person":{"resourceName":"…","ageRange":"LESS_THAN_EIGHTEEN"}}`

| Param | Type | Req | Description |
|---|---|---|---|
| `resourceName` | string | ✓ | Required. The resource name of the contact whose photo will be deleted. |
| `personFields` | string |  | Optional. A field mask to restrict which fields on the person are returned. |
| `sources` | string[] |  | Optional. A mask of what source types to return. One of: `READ_SOURCE_TYPE_UNSPECIFIED`, `READ_SOURCE_TYPE_PROFILE`, `READ_SOURCE_TYPE_CONTACT`, `READ_SOURCE_TYPE_DOMAIN_CONTACT`, `READ_SOURCE_TYPE_OTHER_CONTACT`. |
