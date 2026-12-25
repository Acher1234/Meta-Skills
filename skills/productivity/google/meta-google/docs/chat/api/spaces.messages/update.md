# `gws chat spaces messages update`

Google Chat API `v1`. Resource index: [spaces.messages](../spaces.messages.md) · syntax and flags: [shared](../../../shared.md).

### `update`  ⚠️ write

Updates a message. There's a difference between the `patch` and `update` methods. The `patch` method uses a `patch` request while the `update` method uses a `put` request. We recommend using the `patch` method. For an example, see Update a message. Supports the following types of authentication: - App authentication with the authorization scope: - `https://www.googleapis.com/auth/chat.bot` - User…

```bash
gws chat spaces messages update --params '{"name": "spaces/SPACE_ID/messages/MESSAGE_ID"}' --json '{…}'
```

- HTTP: `PUT v1/spaces/{spacesId}/messages/{messagesId}`
- Body `--json`: `Message` — `annotations`, `formattedText`, `attachedGifs`, `text`, `attachment`, `fallbackText`, `cardsV2`, `silent`, …
- Returns: `Message`
- Scopes: `chat.bot`, `chat.import`, `chat.messages`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Identifier. Resource name of the message. Format: `spaces/{space}/messages/{message}` Where `{space}` is the ID of the space where the message is posted and `{message}` is a system-assigned ID for the message. For examp… |
| `allowMissing` | query | boolean |  | Optional. If `true` and the message isn't found, a new message is created and `updateMask` is ignored. The specified message ID must be client-assigned or the request fails. |
| `updateMask` | query | string |  | Required. The field paths to update. Separate multiple values with commas or use `*` to update all field paths. Currently supported field paths: - `text` - `attachment` - `cards` (Requires app authentication.) - `cards_… |
