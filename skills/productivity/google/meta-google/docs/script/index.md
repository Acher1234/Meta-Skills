# Apps Script — `gws script`

API `script` `v1` · 16 methods in 5 resources · 1 helpers · Discovery revision `20261214`

Apps Script projects: create, read/update source files, versions, deployments, run functions, list executions. `+push` uploads local files to a project.

Syntax, flags, auth and safety rules: [shared](../shared.md).

## Common tasks

Create a project:

```bash
gws script projects create --json '{"title": "My automation"}'
```

Read the source:

```bash
gws script projects getContent --params '{"scriptId": "SCRIPT_ID"}'
```

Push local files:

```bash
gws script +push --script SCRIPT_ID
```

Run a function:

```bash
gws script scripts run --params '{"scriptId": "SCRIPT_ID"}' --json '{"function": "main"}'
```

## Good to know

- `scripts run` needs the script deployed as an API executable and the same Cloud project as the OAuth client.

## Helpers (`+` commands)

Hand-written shortcuts, prefixed with `+`.

| Command | Write | What it does | Doc |
|---|---|---|---|
| `gws script +push` | ⚠️ | Upload local files to an Apps Script project. | [helpers/push.md](helpers/push.md) |

## API resources

Every method of the API, one file per resource (params, body, scopes, example).

| Command prefix | Methods | Doc |
|---|---|---|
| `gws script processes` | `list`, `listScriptProcesses` | [api/processes.md](api/processes.md) |
| `gws script projects` | `create`, `get`, `getContent`, `getMetrics`, `updateContent` | [api/projects.md](api/projects.md) |
| `gws script projects deployments` | `create`, `delete`, `get`, `list`, `update` | [api/projects.deployments.md](api/projects.deployments.md) |
| `gws script projects versions` | `create`, `get`, `list` | [api/projects.versions.md](api/projects.versions.md) |
| `gws script scripts` | `run` | [api/scripts.md](api/scripts.md) |

## Inspect from the CLI

```bash
gws script --help                 # resources + helpers
gws script <resource> --help      # methods of a resource
gws schema script.processes.list   # params + body schema of one method
```
