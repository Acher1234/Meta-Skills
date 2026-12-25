# `gws gmail users messages modify`

Gmail API `v1`. Resource index: [users.messages](../users.messages.md) · syntax and flags: [shared](../../../shared.md).

### `modify`  ⚠️ write

Modifies the labels and the Classification Label values on the specified message. For administrators modifying message for users in their organization, requests require authorization with a service account that has domain-wide delegation authority to impersonate users with the `https://www.googleapis.com/auth/gmail.modify.restricted` scope.

```bash
gws gmail users messages modify --params '{"userId": "me", "id": "MESSAGE_ID"}' --json '{"removeLabelIds":["…"],"addLabelIds":["…"],"removeClassificationLabelIds":["…"]}'
```

- Output: `{"id":"…","raw":"…","sizeEstimate":1,"labelIds":["…"],"historyId":"1"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `id` | string | ✓ | The ID of the message to modify. |
