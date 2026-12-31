# `gcloud compute instance-groups managed`

Read and manipulate Compute Engine managed instance groups. Back to [instance-groups.managed](../instance-groups.managed.md).

### `stop-instances`  ⚠️ write

Stop instances owned by a managed instance group.

```bash
gcloud compute instance-groups managed stop-instances NAME --instances
gcloud compute instance-groups managed stop-instances example-managed-instance-group --zone=us-central1-a --instances=example-instance
```

- `--instances`: Comma-separated list of names or URIs of the VM instances to stop within the…
- `--region`: Region of the managed instance group to operate on. If not specified, you…
- `--zone`: Zone of the managed instance group to operate on. If not specified, you might…

Flags: `--force` (+1 more: `--help`)
