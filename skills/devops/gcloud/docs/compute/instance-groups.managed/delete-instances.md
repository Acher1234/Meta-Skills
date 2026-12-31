# `gcloud compute instance-groups managed`

Read and manipulate Compute Engine managed instance groups. Back to [instance-groups.managed](../instance-groups.managed.md).

### `delete-instances`  ⚠️ write

Delete instances that are managed by a managed instance group.

```bash
gcloud compute instance-groups managed delete-instances NAME --instances
```

- `--instances`: Comma-separated list of VM instance names or fully-qualified URIs to…
- `--region`: Region of the managed instance group to operate on. If not specified, you…
- `--zone`: Zone of the managed instance group to operate on. If not specified, you might…

Flags: `--skip-instances-on-validation-error` (+1 more: `--help`)
