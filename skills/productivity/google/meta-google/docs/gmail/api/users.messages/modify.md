# `gws gmail users messages modify`

Gmail API `v1`. Resource index: [users.messages](../users.messages.md) · syntax and flags: [shared](../../../shared.md).

### `modify`  ⚠️ write

Modifies the labels and the Classification Label values on the specified message.

```bash
gws gmail users messages modify --params '{"userId": "me", "id": "MESSAGE_ID"}' --json '{…}'
```

- HTTP: `POST gmail/v1/users/{userId}/messages/{id}/modify`
- Body `--json`: `ModifyMessageRequest` — `addClassificationLabels`, `removeLabelIds`, `addLabelIds`, `removeClassificationLabelIds`
- Returns: `Message`
- Scopes: `https://mail.google.com/`, `gmail.messages`, `gmail.messages.delete`, `gmail.messages.modify` …

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `userId` | path | string | ✓ | The user's email address. The special value `me` can be used to indicate the authenticated user. Default `me`. |
| `id` | path | string | ✓ | The ID of the message to modify. |
