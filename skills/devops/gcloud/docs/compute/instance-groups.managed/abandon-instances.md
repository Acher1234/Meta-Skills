# `gcloud compute instance-groups managed`

Read and manipulate Compute Engine managed instance groups. Back to [instance-groups.managed](../instance-groups.managed.md).

### `abandon-instances`  ⚠️ write

Abandon instances owned by a managed instance group.

```bash
gcloud compute instance-groups managed abandon-instances NAME --instances
```

- `--instances`: Comma-separated list of instance names or URIs to abandon from the managed…
- `--region`: Region of the managed instance group to operate on. If not specified, you…
- `--zone`: Zone of the managed instance group to operate on. If not specified, you might…
