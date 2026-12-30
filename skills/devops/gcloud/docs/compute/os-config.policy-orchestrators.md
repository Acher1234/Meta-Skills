# `gcloud compute os-config policy-orchestrators`

Manage VM Manager policy orchestrators. Back to [index](index.md).

### `create`  ⚠️ write

Create a policy orchestrator.

```bash
gcloud compute os-config policy-orchestrators create POLICY_ORCHESTRATOR --policy-type
```

- `--policy-type`: Type of policy to use for the policy orchestrator, specified as a string enum.…

Flags: `--action`, `--async`, `--description`, `--folder`, `--include-folders`, `--include-locations`, `--include-projects`, `--organization`, `--policy-file`, `--policy-id`, `--state`

### `delete`  ⚠️ write

Delete a policy orchestrator.

```bash
gcloud compute os-config policy-orchestrators delete POLICY_ORCHESTRATOR
```

Flags: `--async`, `--folder`, `--organization`

### `describe`

Describe a policy orchestrator.

```bash
gcloud compute os-config policy-orchestrators describe POLICY_ORCHESTRATOR
```

Flags: `--folder`, `--organization`

### `list`

List policy orchestrators.

```bash
gcloud compute os-config policy-orchestrators list
```

Flags: `--filter`, `--folder`, `--limit`, `--organization`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a policy orchestrator.

```bash
gcloud compute os-config policy-orchestrators update POLICY_ORCHESTRATOR
```

Flags: `--action`, `--async`, `--description`, `--folder`, `--include-folders`, `--include-locations`, `--include-projects`, `--organization`, `--policy-file`, `--policy-id`, `--state` (+3 more: `--help`)
