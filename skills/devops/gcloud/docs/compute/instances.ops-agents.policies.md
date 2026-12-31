# `gcloud compute instances ops-agents policies`

Manage Google Cloud Observability agents policies that install, update, and uninstall agents for Compute Engine VM instances. Back to [index](index.md).

### `create`  ⚠️ write

Create a Google Cloud Observability agents policy for the Ops Agent.

```bash
gcloud compute instances ops-agents policies create POLICY_ID --file --zone
gcloud compute instances ops-agents policies create agent-policy --project=PROJECT --zone=ZONE --file=config.yaml
```

- `--zone`: Zone in which to create the agents policy.
- `--file`: YAML file with agents policy to create. For information about the agents…

### `delete`  ⚠️ write

Delete a Google Cloud Observability agents policy for the Ops Agent.

```bash
gcloud compute instances ops-agents policies delete POLICY_ID --zone
gcloud compute instances ops-agents policies delete ops-agents-test-policy --zone=ZONE
```

- `--zone`: Zone of the agents policy you want to delete.

### `describe`

Describe a Google Cloud Observability agents policy for the Ops Agent.

```bash
gcloud compute instances ops-agents policies describe POLICY_ID --zone
gcloud compute instances ops-agents policies describe ops-agents-test-policy --zone=ZONE
```

- `--zone`: Zone of the agents policy.

### `list`

List a Google Cloud Observability agents policy for the Ops Agent.

```bash
gcloud compute instances ops-agents policies list --zone
gcloud compute instances ops-agents policies list --zone=ZONE
```

- `--zone`: Zone for which you want to list agent policies.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Google Cloud Observability agents policy for the Ops Agent.

```bash
gcloud compute instances ops-agents policies update POLICY_ID --file --zone
gcloud compute instances ops-agents policies update agent-policy --project=PROJECT --zone=ZONE --file=config.yaml
```

- `--zone`: Zone where the agents policy is located.
- `--file`: YAML file with a subset of agents policy fields you wish to update. For…
