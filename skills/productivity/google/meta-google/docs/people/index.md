# People (Contacts) — `gws people`

API `people` `v1` · 24 methods in 5 resources · 0 helpers · Discovery revision `20261210`

Contacts, contact groups, the user's own profile and the domain directory. Always pass `personFields` / `readMask` (which fields to return). Resource names look like `people/c123…`; the user is `people/me`.

Syntax, flags, auth and safety rules: [shared](../shared.md).

## Common tasks

List my contacts:

```bash
gws people people connections list --params '{"resourceName": "people/me", "personFields": "names,emailAddresses,phoneNumbers", "pageSize": 50}'
```

Search contacts:

```bash
gws people people searchContacts --params '{"query": "alice", "readMask": "names,emailAddresses"}'
```

My profile:

```bash
gws people people get --params '{"resourceName": "people/me", "personFields": "names,emailAddresses"}'
```

Create a contact:

```bash
gws people people createContact --json '{"names": [{"givenName": "Alice"}], "emailAddresses": [{"value": "alice@example.com"}]}'
```

Search the company directory:

```bash
gws people people searchDirectoryPeople --params '{"query": "alice", "readMask": "names,emailAddresses", "sources": ["DIRECTORY_SOURCE_TYPE_DOMAIN_PROFILE"]}'
```

## Good to know

- Create / update / delete need the `contacts` scope; `contacts.readonly` is enough to read.

## API resources

Every method of the API, one file per resource (params, body, scopes, example).

| Command prefix | Methods | Doc |
|---|---|---|
| `gws people contactGroups` | `batchGet`, `create`, `delete`, `get`, `list`, `update` | [api/contactGroups.md](api/contactGroups.md) |
| `gws people contactGroups members` | `modify` | [api/contactGroups.members.md](api/contactGroups.members.md) |
| `gws people otherContacts` | `copyOtherContactToMyContactsGroup`, `list`, `search` | [api/otherContacts.md](api/otherContacts.md) |
| `gws people people` | `batchCreateContacts`, `batchDeleteContacts`, `batchUpdateContacts`, `createContact`, `deleteContact`, `deleteContactPhoto`, `get`, `getBatchGet`, `listDirectoryPeople`, `searchContacts`, `searchDirectoryPeople`, `updateContact`, `updateContactPhoto` | [api/people.md](api/people.md) |
| `gws people people connections` | `list` | [api/people.connections.md](api/people.connections.md) |

## Inspect from the CLI

```bash
gws people --help                 # resources + helpers
gws people <resource> --help      # methods of a resource
gws schema people.contactGroups.batchGet   # params + body schema of one method
```
