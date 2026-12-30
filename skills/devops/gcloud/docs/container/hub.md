# `gcloud container hub`

Centrally manage features and services on all your Kubernetes clusters with fleet. Back to [index](index.md).

### `create`  ⚠️ write

Create a fleet.

```bash
gcloud container hub create
```

Flags: `--async`, `--binauthz-evaluation-mode`, `--binauthz-policy-bindings`, `--display-name`, `--labels`, `--security-posture`, `--workload-vulnerability-scanning`

### `delete`  ⚠️ write

Delete a fleet.

```bash
gcloud container hub delete
```

Flags: `--async`

### `describe`

Show fleet info.

```bash
gcloud container hub describe
```

### `list`

List fleets visible to the user in an organization.

```bash
gcloud container hub list
```

Flags: `--filter`, `--limit`, `--organization`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a fleet.

```bash
gcloud container hub update
```

Flags: `--async`, `--binauthz-evaluation-mode`, `--binauthz-policy-bindings`, `--display-name`, `--security-posture`, `--workload-vulnerability-scanning` (+3 more: `--help`)
