# `gws people contactGroups`

People (Contacts) API `v1` — resource `contactGroups`. Back to [people](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema people.contactGroups.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`batchGet`](#batchget) |  | Get a list of contact groups owned by the authenticated user by specifying a list of contact group resource names. |
| [`create`](#create) | ⚠️ | Create a new contact group owned by the authenticated user. |
| [`delete`](#delete) | ⚠️ | Delete an existing contact group owned by the authenticated user by specifying a contact group resource name. |
| [`get`](#get) |  | Get a specific contact group owned by the authenticated user by specifying a contact group resource name. |
| [`list`](#list) |  | List all contact groups owned by the authenticated user. |
| [`update`](#update) | ⚠️ | Update the name of an existing contact group owned by the authenticated user. |

### `batchGet`

Get a list of contact groups owned by the authenticated user by specifying a list of contact group resource names.

```bash
gws people contactGroups batchGet
```

- HTTP: `GET v1/contactGroups:batchGet`
- Returns: `BatchGetContactGroupsResponse`
- Scopes: `contacts`, `contacts.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `groupFields` | query | string |  | Optional. A field mask to restrict which fields on the group are returned. Defaults to `metadata`, `groupType`, `memberCount`, and `name` if not set or set to empty. Valid fields are: * clientData * groupType * memberCo… |
| `maxMembers` | query | integer |  | Optional. Specifies the maximum number of members to return for each group. Defaults to 0 if not set, which will return zero members. |
| `resourceNames` | query | string[] |  | Required. The resource names of the contact groups to get. There is a maximum of 200 resource names. |

### `create`  ⚠️ write

Create a new contact group owned by the authenticated user.

```bash
gws people contactGroups create --json '{…}'
```

- HTTP: `POST v1/contactGroups`
- Body `--json`: `CreateContactGroupRequest` — `readGroupFields`, `contactGroup`
- Returns: `ContactGroup`
- Scopes: `contacts`

### `delete`  ⚠️ write

Delete an existing contact group owned by the authenticated user by specifying a contact group resource name.

```bash
gws people contactGroups delete --params '{"resourceName": "contactGroups/CONTACT_GROUP_ID"}'
```

- HTTP: `DELETE v1/contactGroups/{contactGroupsId}`
- Returns: `Empty`
- Scopes: `contacts`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `resourceName` | path | string | ✓ | Required. The resource name of the contact group to delete. |
| `deleteContacts` | query | boolean |  | Optional. Set to true to also delete the contacts in the specified group. |

### `get`

Get a specific contact group owned by the authenticated user by specifying a contact group resource name.

```bash
gws people contactGroups get --params '{"resourceName": "contactGroups/CONTACT_GROUP_ID"}'
```

- HTTP: `GET v1/contactGroups/{contactGroupsId}`
- Returns: `ContactGroup`
- Scopes: `contacts`, `contacts.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `resourceName` | path | string | ✓ | Required. The resource name of the contact group to get. |
| `groupFields` | query | string |  | Optional. A field mask to restrict which fields on the group are returned. Defaults to `metadata`, `groupType`, `memberCount`, and `name` if not set or set to empty. Valid fields are: * clientData * groupType * memberCo… |
| `maxMembers` | query | integer |  | Optional. Specifies the maximum number of members to return. Defaults to 0 if not set, which will return zero members. |

### `list`

List all contact groups owned by the authenticated user.

```bash
gws people contactGroups list
```

- HTTP: `GET v1/contactGroups`
- Returns: `ListContactGroupsResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `contacts`, `contacts.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `groupFields` | query | string |  | Optional. A field mask to restrict which fields on the group are returned. Defaults to `metadata`, `groupType`, `memberCount`, and `name` if not set or set to empty. Valid fields are: * clientData * groupType * memberCo… |
| `pageSize` | query | integer |  | Optional. The maximum number of resources to return. Valid values are between 1 and 1000, inclusive. Defaults to 30 if not set or set to 0. |
| `pageToken` | query | string |  | Optional. The next_page_token value returned from a previous call to ListContactGroups. Requests the next page of resources. |
| `syncToken` | query | string |  | Optional. A sync token, returned by a previous call to `contactgroups.list`. Only resources changed since the sync token was created will be returned. |

### `update`  ⚠️ write

Update the name of an existing contact group owned by the authenticated user.

```bash
gws people contactGroups update --params '{"resourceName": "contactGroups/CONTACT_GROUP_ID"}' --json '{…}'
```

- HTTP: `PUT v1/contactGroups/{contactGroupsId}`
- Body `--json`: `UpdateContactGroupRequest` — `readGroupFields`, `contactGroup`, `updateGroupFields`
- Returns: `ContactGroup`
- Scopes: `contacts`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `resourceName` | path | string | ✓ | The resource name for the contact group, assigned by the server. |
