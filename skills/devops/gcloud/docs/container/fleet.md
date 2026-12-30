# `gcloud container fleet`

Centrally manage features and services on all your Kubernetes clusters with fleet. Back to [index](index.md).

### `create`  ⚠️ write

Create a fleet.

```bash
gcloud container fleet create
```

Flags: `--async`, `--binauthz-evaluation-mode`, `--binauthz-policy-bindings`, `--display-name`, `--labels`, `--security-posture`, `--workload-vulnerability-scanning`

### `delete`  ⚠️ write

Delete a fleet.

```bash
gcloud container fleet delete
```

Flags: `--async`

### `describe`

Show fleet info.

```bash
gcloud container fleet describe
```

### `list`

List fleets visible to the user in an organization.

```bash
gcloud container fleet list
```

Flags: `--filter`, `--limit`, `--organization`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a fleet.

```bash
gcloud container fleet update
```

Flags: `--async`, `--binauthz-evaluation-mode`, `--binauthz-policy-bindings`, `--display-name`, `--security-posture`, `--workload-vulnerability-scanning` (+3 more: `--help`)
