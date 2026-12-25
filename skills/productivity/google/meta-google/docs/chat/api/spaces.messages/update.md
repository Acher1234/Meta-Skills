# `gws chat spaces messages update`

Google Chat API `v1`. Resource index: [spaces.messages](../spaces.messages.md) · syntax and flags: [shared](../../../shared.md).

### `update`  ⚠️ write

Updates a message. There's a difference between the `patch` and `update` methods. The `patch` method uses a `patch` request while the `update` method uses a `put` request. We recommend using the `patch` method. For an example, see Update a message.

```bash
gws chat spaces messages update --params '{"name": "spaces/SPACE_ID/messages/MESSAGE_ID"}' --json '{"name":"…","text":"…","attachment":[{"name":"…"}],"cards":[{"name":"…"}],"markupSyntax":"MARKUP_SYNTAX_CHAT"}'
```

- Output: `{"name":"…","text":"…","attachment":[{"name":"…","downloadUri":"…","contentName":"…"}],"threadReply":true,"cards":[{"name":"…"}]}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Identifier. Resource name of the message. |
| `allowMissing` | boolean |  | Optional. If `true` and the message isn't found, a new message is created and `updateMask` is ignored. |
| `updateMask` | string |  | Required. The field paths to update. |
