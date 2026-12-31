# `gws people people deleteContact`

People (Contacts) API `v1`. Resource index: [people](../people.md) · syntax and flags: [shared](../../../shared.md).

### `deleteContact`  ⚠️ write

Delete a contact person. Any non-contact data will not be deleted. Mutate requests for the same user should be sent sequentially to avoid increased latency and failures.

```bash
gws people people deleteContact --params '{"resourceName": "people/PEOPLE_ID"}'
```

- Output: `{}`

| Param | Type | Req | Description |
|---|---|---|---|
| `resourceName` | string | ✓ | Required. The resource name of the contact to delete. |
