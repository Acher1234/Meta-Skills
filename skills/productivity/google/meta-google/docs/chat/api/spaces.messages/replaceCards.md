# `gws chat spaces messages replaceCards`

Google Chat API `v1`. Resource index: [spaces.messages](../spaces.messages.md) · syntax and flags: [shared](../../../shared.md).

### `replaceCards`  ⚠️ write

Replaces the cards included in a message.

```bash
gws chat spaces messages replaceCards --params '{"name": "spaces/SPACE_ID/messages/MESSAGE_ID"}' --json '{…}'
```

- HTTP: `POST v1/spaces/{spacesId}/messages/{messagesId}:replaceCards`
- Body `--json`: `ReplaceMessageCardsRequest` — `cardsV2`
- Returns: `ReplaceMessageCardsResponse`
- Scopes: `chat.bot`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `name` | path | string | ✓ | Required. The resource name of the message. Format: `spaces/{space}/messages/{message}` |
