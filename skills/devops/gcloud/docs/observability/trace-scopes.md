# `gcloud observability trace-scopes`

Commands to create, read, update, and delete TraceScopes. Back to [index](index.md).

### `create`  ⚠️ write

Create traceScopes.

```bash
gcloud observability trace-scopes create TRACE_SCOPE --resource-names
gcloud observability trace-scopes create
```

- `--resource-names`: Names of the projects that are included in this trace scope. *…
- `--location`: The location id of the traceScope resource. To set the `location` attribute: *…

Flags: `--description`

### `delete`  ⚠️ write

Delete traceScopes.

```bash
gcloud observability trace-scopes delete TRACE_SCOPE
gcloud observability trace-scopes delete
```

- `--location`: The location id of the traceScope resource. To set the `location` attribute: *…

### `describe`

Describe traceScopes.

```bash
gcloud observability trace-scopes describe TRACE_SCOPE
gcloud observability trace-scopes describe
```

- `--location`: The location id of the traceScope resource. To set the `location` attribute: *…

### `list`

List traceScopes.

```bash
gcloud observability trace-scopes list --location
gcloud observability trace-scopes list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update traceScopes.

```bash
gcloud observability trace-scopes update TRACE_SCOPE
gcloud observability trace-scopes update
```

- `--location`: The location id of the traceScope resource. To set the `location` attribute: *…

Flags: `--description`, `--resource-names`
