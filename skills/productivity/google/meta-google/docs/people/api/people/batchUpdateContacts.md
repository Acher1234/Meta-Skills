# `gws people people batchUpdateContacts`

People (Contacts) API `v1`. Resource index: [people](../people.md) · syntax and flags: [shared](../../../shared.md).

### `batchUpdateContacts`  ⚠️ write

Update a batch of contacts and return a map of resource names to PersonResponses for the updated contacts.

```bash
gws people people batchUpdateContacts --json '{…}'
```

- HTTP: `POST v1/people:batchUpdateContacts`
- Body `--json`: `BatchUpdateContactsRequest` — `contacts`, `updateMask`, `readMask`, `sources`
- Returns: `BatchUpdateContactsResponse`
- Scopes: `contacts`
