# `gws gmail users messages batchModify`

Gmail API `v1`. Resource index: [users.messages](../users.messages.md) · syntax and flags: [shared](../../../shared.md).

### `batchModify`  ⚠️ write

Modifies the labels and the Classification Label values on the specified messages. For administrators modifying messages for users in their organization, requests require authorization with a service account that has domain-wide delegation authority to impersonate users with the `https://www.googleapis.com/auth/gmail.modify.restricted` scope.

```bash
gws gmail users messages batchModify --params '{"userId": "me"}' --json '{"removeClassificationLabelIds":["…"],"removeLabelIds":["…"],"addLabelIds":["…"],"ids":["…"]}'
```


| Param | Type | Req | Description |
|---|---|---|---|
| `userId` | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
