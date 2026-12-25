# `gws people otherContacts`

People (Contacts) API `v1` — resource `otherContacts`. Back to [people](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace. Full request/response schema: `gws schema people.otherContacts.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`copyOtherContactToMyContactsGroup`](#copyothercontacttomycontactsgroup) | ⚠️ | Copies an "Other contact" to a new contact in the user's "myContacts" group Mutate requests for the same user should be… |
| [`list`](#list) |  | List all "Other contacts", that is contacts that are not in a contact group. |
| [`search`](#search) |  | Provides a list of contacts in the authenticated user's other contacts that matches the search query. |

### `copyOtherContactToMyContactsGroup`  ⚠️ write

Copies an "Other contact" to a new contact in the user's "myContacts" group Mutate requests for the same user should be sent sequentially to avoid increased latency and failures.

```bash
gws people otherContacts copyOtherContactToMyContactsGroup --params '{"resourceName": "otherContacts/OTHER_CONTACT_ID"}' --json '{…}'
```

- HTTP: `POST v1/otherContacts/{otherContactsId}:copyOtherContactToMyContactsGroup`
- Body `--json`: `CopyOtherContactToMyContactsGroupRequest` — `sources`, `copyMask`, `readMask`
- Returns: `Person`
- Scopes: `contacts`, `contacts.other.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `resourceName` | path | string | ✓ | Required. The resource name of the "Other contact" to copy. |

### `list`

List all "Other contacts", that is contacts that are not in a contact group.

```bash
gws people otherContacts list
```

- HTTP: `GET v1/otherContacts`
- Returns: `ListOtherContactsResponse`
- Paginated: add `--page-all` (NDJSON, one page per line)
- Scopes: `contacts.other.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `pageSize` | query | integer |  | Optional. The number of "Other contacts" to include in the response. Valid values are between 1 and 1000, inclusive. Defaults to 100 if not set or set to 0. |
| `pageToken` | query | string |  | Optional. A page token, received from a previous response `next_page_token`. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `otherContacts.list` must match the first call… |
| `readMask` | query | string |  | Required. A field mask to restrict which fields on each person are returned. Multiple fields can be specified by separating them with commas. What values are valid depend on what ReadSourceType is used. If READ_SOURCE_T… |
| `requestSyncToken` | query | boolean |  | Optional. Whether the response should return `next_sync_token` on the last page of results. It can be used to get incremental changes since the last request by setting it on the request `sync_token`. More details about… |
| `sources` | query | string[] |  | Optional. A mask of what source types to return. Defaults to READ_SOURCE_TYPE_CONTACT if not set. Possible values for this field are: * READ_SOURCE_TYPE_CONTACT * READ_SOURCE_TYPE_CONTACT,READ_SOURCE_TYPE_PROFILE Specif… One of: `READ_SOURCE_TYPE_UNSPECIFIED`, `READ_SOURCE_TYPE_PROFILE`, `READ_SOURCE_TYPE_CONTACT`, `READ_SOURCE_TYPE_DOMAIN_CONTACT`, `READ_SOURCE_TYPE_OTHER_CONTACT`. |
| `syncToken` | query | string |  | Optional. A sync token, received from a previous response `next_sync_token` Provide this to retrieve only the resources changed since the last request. When syncing, all other parameters provided to `otherContacts.list`… |

### `search`

Provides a list of contacts in the authenticated user's other contacts that matches the search query.

```bash
gws people otherContacts search
```

- HTTP: `GET v1/otherContacts:search`
- Returns: `SearchResponse`
- Scopes: `contacts.other.readonly`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `pageSize` | query | integer |  | Optional. The number of results to return. Defaults to 10 if field is not set, or set to 0. Values greater than 30 will be capped to 30. |
| `query` | query | string |  | Required. The plain-text query for the request. The query is used to match prefix phrases of the fields on a person. For example, a person with name "foo name" matches queries such as "f", "fo", "foo", "foo n", "nam", e… |
| `readMask` | query | string |  | Required. A field mask to restrict which fields on each person are returned. Multiple fields can be specified by separating them with commas. Valid values are: * emailAddresses * metadata * names * phoneNumbers |
