# `gws people contactGroups members`

People (Contacts) API `v1` — resource `contactGroups.members`. Back to [people](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema people.contactGroups.members.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`modify`](#modify) | ⚠️ | Modify the members of a contact group owned by the authenticated user. |

### `modify`  ⚠️ write

Modify the members of a contact group owned by the authenticated user. The only system contact groups that can have members added are `contactGroups/myContacts` and `contactGroups/starred`. Other system contact groups are deprecated and can only have contacts removed.

```bash
gws people contactGroups members modify --params '{"resourceName": "contactGroups/CONTACT_GROUP_ID"}' --json '{"resourceNamesToAdd":["…"],"resourceNamesToRemove":["…"]}'
```

- Output: `{"notFoundResourceNames":["…"],"canNotRemoveLastContactGroupResourceNames":["…"]}`

| Param | Type | Req | Description |
|---|---|---|---|
| `resourceName` | string | ✓ | Required. The resource name of the contact group to modify. |
