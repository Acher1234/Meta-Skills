# `gws people people createContact`

People (Contacts) API `v1`. Resource index: [people](../people.md) · syntax and flags: [shared](../../../shared.md).

### `createContact`  ⚠️ write

Create a new contact and return the person resource for that contact. The request returns a 400 error if more than one field is specified on a field that is a singleton for contact sources: * biographies * birthdays * genders * names Mutate requests for the same user should be sent sequentially to avoid increased latency and failures.

```bash
gws people people createContact --json '{"organizations":[{"name":"…","title":"…","type":"…"}],"fileAses":[{"value":"…"}],"relations":[{"type":"…","person":"…"}],"miscKeywords":[{"type":"OUTLOOK_BILLING_INFORMATION","value":"…"}],"emailAddresses":[{"displayName":"…","type":"…","value":"…"}]}'
```

- Output: `{"relationshipStatuses":[{"value":"…","formattedValue":"…"}],"organizations":[{"name":"…","title":"…","type":"…"}],"metadata":{"deleted":true,"previousResourceNames":["…"],"objectType":"PERSON"},"fileAses":[{"value":"…"}],"relations":[{"type":"…","formattedType":"…","person":"…"}]}`

| Param | Type | Req | Description |
|---|---|---|---|
| `personFields` | string |  | Required. A field mask to restrict which fields on each person are returned. |
| `sources` | string[] |  | Optional. A mask of what source types to return. One of: `READ_SOURCE_TYPE_UNSPECIFIED`, `READ_SOURCE_TYPE_PROFILE`, `READ_SOURCE_TYPE_CONTACT`, `READ_SOURCE_TYPE_DOMAIN_CONTACT`, `READ_SOURCE_TYPE_OTHER_CONTACT`. |
