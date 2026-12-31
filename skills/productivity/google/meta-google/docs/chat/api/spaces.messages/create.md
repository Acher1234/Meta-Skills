# `gws chat spaces messages create`

Google Chat API `v1`. Resource index: [spaces.messages](../spaces.messages.md) · syntax and flags: [shared](../../../shared.md).

### `create`  ⚠️ write

Creates a message in a Google Chat space. For an example, see Send a message.

```bash
gws chat spaces messages create --params '{"parent": "spaces/SPACE_ID"}' --json '{"name":"…","text":"…","attachment":[{"name":"…"}],"cards":[{"name":"…"}],"markupSyntax":"MARKUP_SYNTAX_CHAT"}'
```

- Output: `{"name":"…","text":"…","attachment":[{"name":"…","downloadUri":"…","contentName":"…"}],"threadReply":true,"cards":[{"name":"…"}]}`

| Param | Type | Req | Description |
|---|---|---|---|
| `parent` | string | ✓ | Required. The resource name of the space in which to create a message. |
| `createMessageNotificationOptions.notificationType` | string |  | The notification type for the message. One of: `NOTIFICATION_TYPE_NONE`, `NOTIFICATION_TYPE_FORCE_NOTIFY`, `NOTIFICATION_TYPE_SILENT`. |
| `messageId` | string |  | Optional. A custom ID for a message. |
| `messageReplyOption` | string |  | Optional. Specifies whether a message starts a thread or replies to one. One of: `MESSAGE_REPLY_OPTION_UNSPECIFIED`, `REPLY_MESSAGE_FALLBACK_TO_NEW_THREAD`, `REPLY_MESSAGE_OR_FAIL`. |
| `requestId` | string |  | Optional. A unique ID for this request. |
| `threadKey` | string |  | Optional. Deprecated: Use thread.thread_key instead. |
