# `gws chat spaces messages create`

Google Chat API `v1`. Resource index: [spaces.messages](../spaces.messages.md) · syntax and flags: [shared](../../../shared.md).

### `create`  ⚠️ write

Creates a message in a Google Chat space.

```bash
gws chat spaces messages create --params '{"parent": "spaces/SPACE_ID"}' --json '{…}'
```

- HTTP: `POST v1/spaces/{spacesId}/messages`
- Body `--json`: `Message` — `annotations`, `formattedText`, `attachedGifs`, `text`, `attachment`, `fallbackText`, `cardsV2`, `silent`, …
- Returns: `Message`
- Scopes: `chat.bot`, `chat.import`, `chat.messages`, `chat.messages.create`

| Param | In | Type | Req | Description |
|---|---|---|---|---|
| `parent` | path | string | ✓ | Required. The resource name of the space in which to create a message. Format: `spaces/{space}` |
| `createMessageNotificationOptions.notificationType` | query | string |  | The notification type for the message. One of: `NOTIFICATION_TYPE_NONE`, `NOTIFICATION_TYPE_FORCE_NOTIFY`, `NOTIFICATION_TYPE_SILENT`. |
| `messageId` | query | string |  | Optional. A custom ID for a message. Lets Chat apps get, update, or delete a message without needing to store the system-assigned ID in the message's resource name (represented in the message `name` field). The value fo… |
| `messageReplyOption` | query | string |  | Optional. Specifies whether a message starts a thread or replies to one. Only supported in named spaces. When responding to user interactions, this field is ignored. For interactions within a thread, the reply is create… One of: `MESSAGE_REPLY_OPTION_UNSPECIFIED`, `REPLY_MESSAGE_FALLBACK_TO_NEW_THREAD`, `REPLY_MESSAGE_OR_FAIL`. |
| `requestId` | query | string |  | Optional. A unique ID for this request. A random UUID is recommended. Specifying a request ID makes the request idempotent, which ensures that multiple identical requests with the same request ID result in only a single… |
| `threadKey` | query | string |  | Optional. Deprecated: Use thread.thread_key instead. ID for the thread. Supports up to 4000 characters. To start or add to a thread, create a message and specify a `threadKey` or the thread.name. For example usage, see… |
