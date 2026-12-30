# `gcloud agent-registry skills`

Manage Skill resources. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding for a skill.

```bash
gcloud agent-registry skills add-iam-policy-binding SKILL --member --role
gcloud agent-registry skills add-iam-policy-binding my-skill --location=us-central1 --member='user:test-user@gmail.com' --role='roles/agentregistry.viewer'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--location`: The location id of the skill resource. To set the `location` attribute: *…

Flags: `--condition`, `--condition-from-file`

### `create`  ⚠️ write

Create skills.

```bash
gcloud agent-registry skills create SKILL
gcloud agent-registry skills create
```

- `--location`: For resources [skill, default-revision, publisher], provides fallback value…

Flags: `--async`, `--default-revision`, `--description`, `--display-name`, `--endpoint-mode`, `--gcs-source-generation`, `--gcs-source-uri`, `--initial-revision-name`, `--payload`, `--publisher`, `--request-id`, `--scanning-policy`, `--target-state`, `--type`

### `delete`  ⚠️ write

Delete skills.

```bash
gcloud agent-registry skills delete SKILL
gcloud agent-registry skills delete
```

- `--location`: The location id of the skill resource. To set the `location` attribute: *…

Flags: `--async`, `--endpoint-mode`, `--request-id`

### `describe`

Describe skills.

```bash
gcloud agent-registry skills describe SKILL
gcloud agent-registry skills describe
```

- `--location`: The location id of the skill resource. To set the `location` attribute: *…

Flags: `--endpoint-mode`

### `get-iam-policy`

Get the IAM policy for a skill.

```bash
gcloud agent-registry skills get-iam-policy SKILL
gcloud agent-registry skills get-iam-policy my-skill --location=us-central1
```

- `--location`: The location id of the skill resource. To set the `location` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List skills.

```bash
gcloud agent-registry skills list --location
gcloud agent-registry skills list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding from a skill.

```bash
gcloud agent-registry skills remove-iam-policy-binding SKILL --member --role
gcloud agent-registry skills remove-iam-policy-binding my-skill --location=us-central1 --member='user:test-user@gmail.com' --role='roles/agentregistry.viewer'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--location`: The location id of the skill resource. To set the `location` attribute: *…

Flags: `--all`, `--condition`, `--condition-from-file`

### `search`

search skills.

```bash
gcloud agent-registry skills search --location
gcloud agent-registry skills search
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--query`, `--search-type`, `--sort-by`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a skill.

```bash
gcloud agent-registry skills set-iam-policy SKILL POLICY_FILE
gcloud agent-registry skills set-iam-policy my-skill policy.json --location=us-central1
```

- `--location`: The location id of the skill resource. To set the `location` attribute: *…

### `update`  ⚠️ write

Update skills.

```bash
gcloud agent-registry skills update SKILL
gcloud agent-registry skills update
```

- `--location`: For resources [skill, default-revision, publisher], provides fallback value…

Flags: `--async`, `--default-revision`, `--description`, `--display-name`, `--endpoint-mode`, `--initial-revision-name`, `--publisher`, `--request-id`, `--scanning-policy`, `--target-state`, `--type` (+2 more: `--help`)
