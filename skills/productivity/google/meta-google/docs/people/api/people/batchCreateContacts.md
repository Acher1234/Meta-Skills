# `gws people people batchCreateContacts`

People (Contacts) API `v1`. Resource index: [people](../people.md) · syntax and flags: [shared](../../../shared.md).

### `batchCreateContacts`  ⚠️ write

Create a batch of new contacts and return the PersonResponses for the newly Mutate requests for the same user should be sent sequentially to avoid increased latency and failures.

```bash
gws people people batchCreateContacts --json '{…}'
```

- HTTP: `POST v1/people:batchCreateContacts`
- Body `--json`: `BatchCreateContactsRequest` — `sources`, `contacts`, `readMask`
- Returns: `BatchCreateContactsResponse`
- Scopes: `contacts`
