# `gws chat spaces messages update`

Google Chat API `v1`. Resource index: [spaces.messages](../spaces.messages.md) · syntax and flags: [shared](../../../shared.md).

### `update`  ⚠️ write

Updates a message. There's a difference between the `patch` and `update` methods. The `patch` method uses a `patch` request while the `update` method uses a `put` request. We recommend using the `patch` method. For an example, see Update a message.

```bash
gws chat spaces messages update --params '{"name": "spaces/SPACE_ID/messages/MESSAGE_ID"}' --json '{…}'
```

- HTTP: `PUT v1/spaces/{spacesId}/messages/{messagesId}`
- Body `--json`: `Message` — `attachment`, `threadReply`, `cards`, `markupSyntax`, `createTime`, `cardsV2`, `name`, `attachedGifs`, …
- Returns: `Message`
- Scopes: `chat.bot`, `chat.import`, `chat.messages`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Identifier. Resource name of the message. |
| `allowMissing` | query | boolean |  | Optional. If `true` and the message isn't found, a new message is created and `updateMask` is ignored. |
| `updateMask` | query | string |  | Required. The field paths to update. |
