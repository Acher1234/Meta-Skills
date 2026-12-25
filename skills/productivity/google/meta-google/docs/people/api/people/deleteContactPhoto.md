# `gws people people deleteContactPhoto`

People (Contacts) API `v1`. Resource index: [people](../people.md) · syntax and flags: [shared](../../../shared.md).

### `deleteContactPhoto`  ⚠️ write

Delete a contact's photo. Mutate requests for the same user should be done sequentially to avoid // lock contention.

```bash
gws people people deleteContactPhoto --params '{"resourceName": "people/PEOPLE_ID"}'
```

- HTTP: `DELETE v1/people/{peopleId}:deleteContactPhoto`
- Returns: `DeleteContactPhotoResponse`
- Scopes: `contacts`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `resourceName` | path | string | ✓ | Required. The resource name of the contact whose photo will be deleted. |
| `personFields` | query | string |  | Optional. A field mask to restrict which fields on the person are returned. Multiple fields can be specified by separating them with commas. Defaults to empty if not set, which will skip the post mutate get. Valid value… |
| `sources` | query | string[] |  | Optional. A mask of what source types to return. Defaults to READ_SOURCE_TYPE_CONTACT and READ_SOURCE_TYPE_PROFILE if not set. One of: `READ_SOURCE_TYPE_UNSPECIFIED`, `READ_SOURCE_TYPE_PROFILE`, `READ_SOURCE_TYPE_CONTACT`, `READ_SOURCE_TYPE_DOMAIN_CONTACT`, `READ_SOURCE_TYPE_OTHER_CONTACT`. |
