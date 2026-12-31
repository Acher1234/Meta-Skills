# `gws chat spaces streamMessages`

Google Chat API `v1` — resource `spaces.streamMessages`. Back to [chat](../index.md) · syntax and flags: [shared](../../shared.md).

Placeholders in UPPER_CASE (`FILE_ID`, `SPACE_ID`…) are values to replace; `…` / `1` in JSON examples = any value. Output = shape of what gws prints (first fields only). Full request/response schema: `gws schema chat.spaces.streamMessages.<method>`.

| Method | Write | Summary |
|---|---|---|
| [`appendStreamMessageContent`](#appendstreammessagecontent) | ⚠️ | Appends content chunks to an existing stream message in a Google Chat space. |
| [`commit`](#commit) | ⚠️ | Commits an active stream message into a finalized message in a Google Chat space. |
| [`create`](#create) | ⚠️ | Initiates a new stream message in a Google Chat space. |
| [`delete`](#delete) | ⚠️ | Deletes an active stream message in a Google Chat space. |
| [`patch`](#patch) | ⚠️ | Updates fields in an active stream message in a Google Chat space. |

### `appendStreamMessageContent`  ⚠️ write

Appends content chunks to an existing stream message in a Google Chat space. Requires app authentication with the authorization scope: - `https://www.googleapis.com/auth/chat.bot`

```bash
gws chat spaces streamMessages appendStreamMessageContent --params '{"name": "spaces/SPACE_ID/streamMessages/STREAM_MESSAGE_ID"}' --json '{"chunkToken":"…","progressText":"…","streamContentChunks":[{"text":"…"}]}'
```

- Output: `{"name":"…","streamContentChunks":[{"text":"…"}],"referencedMessage":"…","markupSyntax":"MARKUP_SYNTAX_CHAT","progressText":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Required. The resource name of the stream message to append content to. |

### `commit`  ⚠️ write

Commits an active stream message into a finalized message in a Google Chat space. Requires app authentication with the authorization scope: - `https://www.googleapis.com/auth/chat.bot`

```bash
gws chat spaces streamMessages commit --params '{"name": "spaces/SPACE_ID/streamMessages/STREAM_MESSAGE_ID"}' --json '{"chunkToken":"…","streamContentChunks":[{"text":"…"}]}'
```

- Output: `{"message":{"name":"…","text":"…","threadReply":true}}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Required. The resource name of the stream message to commit. |

### `create`  ⚠️ write

Initiates a new stream message in a Google Chat space. Requires app authentication with the authorization scope: - `https://www.googleapis.com/auth/chat.bot`

```bash
gws chat spaces streamMessages create --params '{"parent": "spaces/SPACE_ID"}' --json '{"name":"…","streamContentChunks":[{"text":"…"}],"referencedMessage":"…","markupSyntax":"MARKUP_SYNTAX_CHAT","progressText":"…"}'
```

- Output: `{"name":"…","streamContentChunks":[{"text":"…"}],"referencedMessage":"…","markupSyntax":"MARKUP_SYNTAX_CHAT","progressText":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `parent` | string | ✓ | Required. The resource name of the space where the stream message will be created. |

### `delete`  ⚠️ write

Deletes an active stream message in a Google Chat space. Requires app authentication with the authorization scope: - `https://www.googleapis.com/auth/chat.bot`

```bash
gws chat spaces streamMessages delete --params '{"name": "spaces/SPACE_ID/streamMessages/STREAM_MESSAGE_ID"}'
```

- Output: `{}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Required. The resource name of the stream message to delete. |

### `patch`  ⚠️ write

Updates fields in an active stream message in a Google Chat space. Requires app authentication with the authorization scope: - `https://www.googleapis.com/auth/chat.bot`

```bash
gws chat spaces streamMessages patch --params '{"name": "spaces/SPACE_ID/streamMessages/STREAM_MESSAGE_ID"}' --json '{"name":"…","streamContentChunks":[{"text":"…"}],"referencedMessage":"…","markupSyntax":"MARKUP_SYNTAX_CHAT","progressText":"…"}'
```

- Output: `{"name":"…","streamContentChunks":[{"text":"…"}],"referencedMessage":"…","markupSyntax":"MARKUP_SYNTAX_CHAT","progressText":"…"}`

| Param | Type | Req | Description |
|---|---|---|---|
| `name` | string | ✓ | Identifier. Resource name of the stream message. |
| `updateMask` | string |  | Required. The field paths to update. |
