# `gws people people batchDeleteContacts`

People (Contacts) API `v1`. Resource index: [people](../people.md) · syntax and flags: [shared](../../../shared.md).

### `batchDeleteContacts`  ⚠️ write

Delete a batch of contacts.

```bash
gws people people batchDeleteContacts --json '{…}'
```

- HTTP: `POST v1/people:batchDeleteContacts`
- Body `--json`: `BatchDeleteContactsRequest` — `resourceNames`
- Returns: `Empty`
- Scopes: `contacts`
