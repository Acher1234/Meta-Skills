# Gmail — `gws gmail`

API `gmail` `v1` · 79 methods in 15 resources · 7 helpers · Discovery revision `20261210`

Read, search, send and organize email: messages, threads, drafts, labels, filters, settings (vacation, forwarding, send-as, delegates). `userId` is almost always `me`.

Syntax, flags, auth and safety rules: [shared](../shared.md).

## Common tasks

Unread inbox summary:

```bash
gws gmail +triage --max 10
```

Search messages (ids only):

```bash
gws gmail users messages list --params '{"userId": "me", "q": "from:boss is:unread", "maxResults": 10}'
```

Read one message as text:

```bash
gws gmail +read --id MESSAGE_ID --headers
```

Send an email:

```bash
gws gmail +send --to alice@example.com --subject 'Hello' --body 'Hi there'
```

Reply in thread:

```bash
gws gmail +reply --message-id MESSAGE_ID --body 'Thanks!'
```

List labels:

```bash
gws gmail users labels list --params '{"userId": "me"}'
```

Add / remove labels:

```bash
gws gmail users messages modify --params '{"userId": "me", "id": "MESSAGE_ID"}' --json '{"addLabelIds": ["STARRED"], "removeLabelIds": ["UNREAD"]}'
```

## Good to know

- Search syntax for `q`: same operators as the Gmail search box (`from:`, `has:attachment`, `newer_than:7d`, …).
- `users messages list` returns only ids — use `+read` or `users messages get` for content.

## Helpers (`+` commands)

Hand-written shortcuts, prefixed with `+`.

| Command | Write | What it does | Doc |
|---|---|---|---|
| `gws gmail +forward` | ⚠️ | Forward a message to new recipients. | [helpers/forward.md](helpers/forward.md) |
| `gws gmail +read` |  | Read a message and extract its body or headers. | [helpers/read.md](helpers/read.md) |
| `gws gmail +reply` | ⚠️ | Reply to a message (handles threading automatically). | [helpers/reply.md](helpers/reply.md) |
| `gws gmail +reply-all` | ⚠️ | Reply-all to a message (handles threading automatically). | [helpers/reply-all.md](helpers/reply-all.md) |
| `gws gmail +send` | ⚠️ | Send an email. | [helpers/send.md](helpers/send.md) |
| `gws gmail +triage` |  | Show unread inbox summary (sender, subject, date). | [helpers/triage.md](helpers/triage.md) |
| `gws gmail +watch` | ⚠️ | Watch for new emails and stream them as NDJSON. | [helpers/watch.md](helpers/watch.md) |

## API resources

Every method of the API, one file per resource (params, body, scopes, example).

| Command prefix | Methods | Doc |
|---|---|---|
| `gws gmail users` | `getProfile`, `stop`, `watch` | [api/users.md](api/users.md) |
| `gws gmail users drafts` | `create`, `delete`, `get`, `list`, `send`, `update` | [api/users.drafts.md](api/users.drafts.md) |
| `gws gmail users history` | `list` | [api/users.history.md](api/users.history.md) |
| `gws gmail users labels` | `create`, `delete`, `get`, `list`, `patch`, `update` | [api/users.labels.md](api/users.labels.md) |
| `gws gmail users messages` | `batchDelete`, `batchModify`, `delete`, `get`, `import`, `insert`, `list`, `modify`, `send`, `trash`, `untrash` | [api/users.messages.md](api/users.messages.md) |
| `gws gmail users messages attachments` | `get` | [api/users.messages.attachments.md](api/users.messages.attachments.md) |
| `gws gmail users settings` | `getAutoForwarding`, `getImap`, `getLanguage`, `getPop`, `getVacation`, `updateAutoForwarding`, `updateImap`, `updateLanguage`, `updatePop`, `updateVacation` | [api/users.settings.md](api/users.settings.md) |
| `gws gmail users settings cse identities` | `create`, `delete`, `get`, `list`, `patch` | [api/users.settings.cse.identities.md](api/users.settings.cse.identities.md) |
| `gws gmail users settings cse keypairs` | `create`, `disable`, `enable`, `get`, `list`, `obliterate` | [api/users.settings.cse.keypairs.md](api/users.settings.cse.keypairs.md) |
| `gws gmail users settings delegates` | `create`, `delete`, `get`, `list` | [api/users.settings.delegates.md](api/users.settings.delegates.md) |
| `gws gmail users settings filters` | `create`, `delete`, `get`, `list` | [api/users.settings.filters.md](api/users.settings.filters.md) |
| `gws gmail users settings forwardingAddresses` | `create`, `delete`, `get`, `list` | [api/users.settings.forwardingAddresses.md](api/users.settings.forwardingAddresses.md) |
| `gws gmail users settings sendAs` | `create`, `delete`, `get`, `list`, `patch`, `update`, `verify` | [api/users.settings.sendAs.md](api/users.settings.sendAs.md) |
| `gws gmail users settings sendAs smimeInfo` | `delete`, `get`, `insert`, `list`, `setDefault` | [api/users.settings.sendAs.smimeInfo.md](api/users.settings.sendAs.smimeInfo.md) |
| `gws gmail users threads` | `delete`, `get`, `list`, `modify`, `trash`, `untrash` | [api/users.threads.md](api/users.threads.md) |

## Inspect from the CLI

```bash
gws gmail --help                 # resources + helpers
gws gmail <resource> --help      # methods of a resource
gws schema gmail.users.getProfile   # params + body schema of one method
```
