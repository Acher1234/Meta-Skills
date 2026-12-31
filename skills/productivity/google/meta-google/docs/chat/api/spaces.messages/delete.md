# `gws chat spaces messages delete`

Google Chat API `v1`. Resource index: [spaces.messages](../spaces.messages.md) · syntax and flags: [shared](../../../shared.md).

### `delete`  ⚠️ write

Deletes a message. For an example, see Delete a message.

```bash
gws chat spaces messages delete --params '{"name": "spaces/SPACE_ID/messages/MESSAGE_ID"}'
```

- Output: `{}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Required. Resource name of the message. |
| `force` | boolean |  | Optional. When `true`, deleting a message also deletes its threaded replies. |
