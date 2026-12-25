# `gws gmail users messages batchModify`

Gmail API `v1`. Resource index: [users.messages](../users.messages.md) · syntax and flags: [shared](../../../shared.md).

### `batchModify`  ⚠️ write

Modifies the labels and the Classification Label values on the specified messages.

```bash
gws gmail users messages batchModify --params '{"userId": "me"}' --json '{…}'
```

- HTTP: `POST gmail/v1/users/{userId}/messages/batchModify`
- Body `--json`: `BatchModifyMessagesRequest` — `removeClassificationLabelIds`, `removeLabelIds`, `addLabelIds`, `addClassificationLabels`, `ids`
- Scopes: `https://mail.google.com/`, `gmail.messages`, `gmail.messages.delete`, `gmail.messages.modify` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
