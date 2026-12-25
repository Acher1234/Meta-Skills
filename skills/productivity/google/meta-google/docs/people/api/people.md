# `gws people people`

People (Contacts) API `v1` — resource `people`. Back to [people](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema people.people.<method>`.

Split by method (one file each, too large for one file).

| Method | Write | Summary |
|---|---|---|
| [`batchCreateContacts`](people/batchCreateContacts.md) | ⚠️ | Create a batch of new contacts and return the PersonResponses for the newly Mutate requests for the same user should be… |
| [`batchDeleteContacts`](people/batchDeleteContacts.md) | ⚠️ | Delete a batch of contacts. |
| [`batchUpdateContacts`](people/batchUpdateContacts.md) | ⚠️ | Update a batch of contacts and return a map of resource names to PersonResponses for the updated contacts. |
| [`createContact`](people/createContact.md) | ⚠️ | Create a new contact and return the person resource for that contact. |
| [`deleteContact`](people/deleteContact.md) | ⚠️ | Delete a contact person. Any non-contact data will not be deleted. Mutate requests for the same user should be sent seq… |
| [`deleteContactPhoto`](people/deleteContactPhoto.md) | ⚠️ | Delete a contact's photo. Mutate requests for the same user should be done sequentially to avoid // lock contention. |
| [`get`](people/get.md) |  | Provides information about a person by specifying a resource name. |
| [`getBatchGet`](people/getBatchGet.md) |  | Provides information about a list of specific people by specifying a list of requested resource names. |
| [`listDirectoryPeople`](people/listDirectoryPeople.md) |  | Provides a list of domain profiles and domain contacts in the authenticated user's domain directory. |
| [`searchContacts`](people/searchContacts.md) |  | Provides a list of contacts in the authenticated user's grouped contacts that matches the search query. |
| [`searchDirectoryPeople`](people/searchDirectoryPeople.md) |  | Provides a list of domain profiles and domain contacts in the authenticated user's domain directory that match the sear… |
| [`updateContact`](people/updateContact.md) | ⚠️ | Update contact data for an existing contact person. |
| [`updateContactPhoto`](people/updateContactPhoto.md) | ⚠️ | Update a contact's photo. Mutate requests for the same user should be sent sequentially to avoid increased latency and… |
