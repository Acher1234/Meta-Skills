# `gws people people batchDeleteContacts`

People (Contacts) API `v1`. Resource index: [people](../people.md) · syntax and flags: [shared](../../../shared.md).

### `batchDeleteContacts`  ⚠️ write

Delete a batch of contacts. Any non-contact data will not be deleted. Mutate requests for the same user should be sent sequentially to avoid increased latency and failures.

```bash
gws people people batchDeleteContacts --json '{…}'
```

- HTTP: `POST v1/people:batchDeleteContacts`
- Body `--json`: `BatchDeleteContactsRequest` — `resourceNames`
- Returns: `Empty`
- Scopes: `contacts`
