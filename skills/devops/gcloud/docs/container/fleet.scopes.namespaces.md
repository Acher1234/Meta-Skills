# `gcloud container fleet scopes namespaces`

Fleet namespaces are the fleet equivalent of k8s cluster namespaces. Back to [index](index.md).

### `create`  ⚠️ write

Create a fleet namespace.

```bash
gcloud container fleet scopes namespaces create NAMESPACE
```

Flags: `--labels`, `--namespace-labels`, `--scope`

### `delete`  ⚠️ write

Delete a fleet namespace.

```bash
gcloud container fleet scopes namespaces delete NAMESPACE
```

Flags: `--scope`

### `describe`

Show fleet namespace info.

```bash
gcloud container fleet scopes namespaces describe NAMESPACE
```

Flags: `--scope`

### `get-credentials`

Fetch credentials for a membership with a particular namespace.

```bash
gcloud container fleet scopes namespaces get-credentials NAMESPACE
```

Flags: `--membership`, `--membership-location`, `--set-namespace-in-config`

### `list`

List fleet namespaces in a project.

```bash
gcloud container fleet scopes namespaces list --scope
```

- `--scope`: ID of the scope or fully qualified identifier for the scope. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a fleet namespace.

```bash
gcloud container fleet scopes namespaces update NAMESPACE
```

Flags: `--scope` (+6 more: `--help`)
