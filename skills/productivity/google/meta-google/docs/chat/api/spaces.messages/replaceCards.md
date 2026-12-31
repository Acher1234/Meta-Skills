# `gws chat spaces messages replaceCards`

Google Chat API `v1`. Resource index: [spaces.messages](../spaces.messages.md) · syntax and flags: [shared](../../../shared.md).

### `replaceCards`  ⚠️ write

Replaces the cards included in a message. A Chat app can only replace cards on a human-created message if the message already contains cards, and the cards were created by the app. If the app replaces the cards with an empty list, the cards are removed. After removing the cards, the app cannot add cards back to the message.

```bash
gws chat spaces messages replaceCards --params '{"name": "spaces/SPACE_ID/messages/MESSAGE_ID"}' --json '{}'
```

- Output: `{}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Required. The resource name of the message. |
