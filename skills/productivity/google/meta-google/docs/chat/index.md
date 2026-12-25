# Google Chat — `gws chat`

API `chat` `v1` · 64 methods in 17 resources · 1 helpers · Discovery revision `20261217`

Spaces (rooms, group chats, DMs), messages, members, reactions, attachments. Names are full resource paths: `spaces/AAAA`, `spaces/AAAA/messages/BBBB`. Requires the Google Chat API enabled in the Cloud project.

Syntax, flags, auth and safety rules: [shared](../shared.md).

## Common tasks

List spaces:

```bash
gws chat spaces list --params '{"pageSize": 50}'
```

Only named spaces (teams):

```bash
gws chat spaces list --params '{"filter": "spaceType = \"SPACE\""}'
```

Recent messages in a space:

```bash
gws chat spaces messages list --params '{"parent": "spaces/SPACE_ID", "pageSize": 20, "orderBy": "createTime desc"}'
```

Send a message:

```bash
gws chat +send --space spaces/SPACE_ID --text 'Deploy complete'
```

Reply in a thread:

```bash
gws chat spaces messages create --params '{"parent": "spaces/SPACE_ID", "messageReplyOption": "REPLY_MESSAGE_FALLBACK_TO_NEW_THREAD"}' --json '{"text": "On it", "thread": {"name": "spaces/SPACE_ID/threads/THREAD_ID"}}'
```

List members:

```bash
gws chat spaces members list --params '{"parent": "spaces/SPACE_ID"}'
```

## Helpers (`+` commands)

Hand-written shortcuts, prefixed with `+`.

| Command | Write | What it does | Doc |
|---|---|---|---|
| `gws chat +send` | ⚠️ | Send a message to a space. | [helpers/send.md](helpers/send.md) |

## API resources

Every method of the API, one file per resource (params, body, scopes, example).

| Command prefix | Methods | Doc |
|---|---|---|
| `gws chat customEmojis` | `create`, `delete`, `get`, `list` | [api/customEmojis.md](api/customEmojis.md) |
| `gws chat media` | `download`, `upload` | [api/media.md](api/media.md) |
| `gws chat spaces` | `completeImport`, `create`, `delete`, `findDirectMessage`, `findGroupChats`, `get`, `list`, `patch`, `search`, `setup` | [api/spaces.md](api/spaces.md) |
| `gws chat spaces members` | `create`, `delete`, `get`, `list`, `patch` | [api/spaces.members.md](api/spaces.members.md) |
| `gws chat spaces messagePins` | `create`, `delete`, `list` | [api/spaces.messagePins.md](api/spaces.messagePins.md) |
| `gws chat spaces messages` | `create`, `delete`, `get`, `list`, `patch`, `replaceCards`, `search`, `update` | [api/spaces.messages.md](api/spaces.messages.md) |
| `gws chat spaces messages attachments` | `get` | [api/spaces.messages.attachments.md](api/spaces.messages.attachments.md) |
| `gws chat spaces messages reactions` | `create`, `delete`, `list` | [api/spaces.messages.reactions.md](api/spaces.messages.reactions.md) |
| `gws chat spaces spaceEvents` | `get`, `list` | [api/spaces.spaceEvents.md](api/spaces.spaceEvents.md) |
| `gws chat spaces streamMessages` | `appendStreamMessageContent`, `commit`, `create`, `delete`, `patch` | [api/spaces.streamMessages.md](api/spaces.streamMessages.md) |
| `gws chat spaces threads` | `get`, `list`, `patch` | [api/spaces.threads.md](api/spaces.threads.md) |
| `gws chat users availability` | `get`, `markAsActive`, `markAsAway`, `markAsDoNotDisturb`, `patch` | [api/users.availability.md](api/users.availability.md) |
| `gws chat users sections` | `create`, `delete`, `list`, `patch`, `position` | [api/users.sections.md](api/users.sections.md) |
| `gws chat users sections items` | `list`, `move` | [api/users.sections.items.md](api/users.sections.items.md) |
| `gws chat users spaces` | `getSpaceReadState`, `updateSpaceReadState` | [api/users.spaces.md](api/users.spaces.md) |
| `gws chat users spaces spaceNotificationSetting` | `get`, `patch` | [api/users.spaces.spaceNotificationSetting.md](api/users.spaces.spaceNotificationSetting.md) |
| `gws chat users spaces threads` | `getThreadReadState`, `updateThreadReadState` | [api/users.spaces.threads.md](api/users.spaces.threads.md) |

## Inspect from the CLI

```bash
gws chat --help                 # resources + helpers
gws chat <resource> --help      # methods of a resource
gws schema chat.customEmojis.create   # params + body schema of one method
```
