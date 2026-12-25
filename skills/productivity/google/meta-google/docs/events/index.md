# Workspace Events — `gws events`

API `workspaceevents` `v1` · 7 methods in 2 resources · 2 helpers · Discovery revision `20261221`

Subscribe to changes in Chat, Meet or Drive resources and receive them through Pub/Sub. `+subscribe` streams events as NDJSON; `+renew` keeps subscriptions alive.

Syntax, flags, auth and safety rules: [shared](../shared.md).

## Common tasks

List subscriptions:

```bash
gws events subscriptions list --params '{"filter": "event_types:\"google.workspace.chat.message.v1.created\""}'
```

Subscribe and stream (once):

```bash
gws events +subscribe --target //chat.googleapis.com/spaces/SPACE_ID --event-types google.workspace.chat.message.v1.created --project PROJECT_ID --once
```

Renew subscriptions expiring soon:

```bash
gws events +renew --all --within 2d
```

## Good to know

- Needs a Google Cloud Pub/Sub topic and the `GOOGLE_WORKSPACE_PROJECT_ID` project.

## Helpers (`+` commands)

Hand-written shortcuts, prefixed with `+`.

| Command | Write | What it does | Doc |
|---|---|---|---|
| `gws events +renew` | ⚠️ | Renew/reactivate Workspace Events subscriptions. | [helpers/renew.md](helpers/renew.md) |
| `gws events +subscribe` | ⚠️ | Subscribe to Workspace events and stream them as NDJSON. | [helpers/subscribe.md](helpers/subscribe.md) |

## API resources

Every method of the API, one file per resource (params, body, scopes, example).

| Command prefix | Methods | Doc |
|---|---|---|
| `gws events operations` | `get` | [api/operations.md](api/operations.md) |
| `gws events subscriptions` | `create`, `delete`, `get`, `list`, `patch`, `reactivate` | [api/subscriptions.md](api/subscriptions.md) |

## Inspect from the CLI

```bash
gws events --help                 # resources + helpers
gws events <resource> --help      # methods of a resource
gws schema events.operations.get   # params + body schema of one method
```
