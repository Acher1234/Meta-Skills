# `gws people otherContacts`

People (Contacts) API `v1` — resource `otherContacts`. Back to [people](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema people.otherContacts.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`copyOtherContactToMyContactsGroup`](#copyothercontacttomycontactsgroup) | ⚠️ | Copies an "Other contact" to a new contact in the user's "myContacts" group Mutate requests for the same user should… |
| [`list`](#list) |  | List all "Other contacts", that is contacts that are not in a contact group. |
| [`search`](#search) |  | Provides a list of contacts in the authenticated user's other contacts that matches the search query. |

### `copyOtherContactToMyContactsGroup`  ⚠️ write

Copies an "Other contact" to a new contact in the user's "myContacts" group Mutate requests for the same user should be sent sequentially to avoid increased latency and failures.

```bash
gws people otherContacts copyOtherContactToMyContactsGroup --params '{"resourceName": "otherContacts/OTHER_CONTACT_ID"}' --json '{"readMask":"…","sources":["READ_SOURCE_TYPE_PROFILE"],"copyMask":"…"}'
```

- Output: `{"relationshipStatuses":[{"value":"…","formattedValue":"…"}],"organizations":[{"name":"…","title":"…","type":"…"}],"metadata":{"deleted":true,"previousResourceNames":["…"],"objectType":"PERSON"},"fileAses":[{"value":"…"}],"relations":[{"type":"…","formattedType":"…","person":"…"}]}`

| Param | Type | Req | Description |
|---|---|---|---|
| `resourceName` | string | ✓ | Required. The resource name of the "Other contact" to copy. |

### `list`

List all "Other contacts", that is contacts that are not in a contact group. "Other contacts" are typically auto created contacts from interactions. Sync tokens expire 7 days after the full sync. A request with an expired sync token will get an error with an google.rpc.ErrorInfo with reason "EXPIRED_SYNC_TOKEN".

```bash
gws people otherContacts list
```

- Output: `{"totalSize":1,"nextPageToken":"…","otherContacts":[{"resourceName":"…","ageRange":"LESS_THAN_EIGHTEEN"}],"nextSyncToken":"…"}`
- Paginated: add `--page-all` (NDJSON, one page per line)

| Param | Type | Req | Description |
|---|---|---|---|
| `pageSize` | integer |  | Optional. The number of "Other contacts" to include in the response. |
| `pageToken` | string |  | Optional. A page token, received from a previous response `next_page_token`. |
| `readMask` | string |  | Required. A field mask to restrict which fields on each person are returned. |
| `requestSyncToken` | boolean |  | Optional. Whether the response should return `next_sync_token` on the last page of results. |
| `sources` | string[] |  | Optional. A mask of what source types to return. One of: `READ_SOURCE_TYPE_UNSPECIFIED`, `READ_SOURCE_TYPE_PROFILE`, `READ_SOURCE_TYPE_CONTACT`, `READ_SOURCE_TYPE_DOMAIN_CONTACT`, `READ_SOURCE_TYPE_OTHER_CONTACT`. |
| `syncToken` | string |  | Optional. A sync token, received from a previous response `next_sync_token` Provide this to retrieve only the resources changed since the last request. |

### `search`

Provides a list of contacts in the authenticated user's other contacts that matches the search query. The query matches on a contact's `names`, `emailAddresses`, and `phoneNumbers` fields that are from the OTHER_CONTACT source. **IMPORTANT**: Before searching, clients should send a warmup request with an empty query to update the cache.

```bash
gws people otherContacts search
```

- Output: `{}`

| Param | Type | Req | Description |
|---|---|---|---|
| `pageSize` | integer |  | Optional. The number of results to return. |
| `query` | string |  | Required. The plain-text query for the request. |
| `readMask` | string |  | Required. A field mask to restrict which fields on each person are returned. |
