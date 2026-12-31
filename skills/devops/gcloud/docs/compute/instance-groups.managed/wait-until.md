# `gcloud compute instance-groups managed`

Read and manipulate Compute Engine managed instance groups. Back to [instance-groups.managed](../instance-groups.managed.md).

### `wait-until`  ⚠️ write

Wait until the managed instance group reaches the desired state.

```bash
gcloud compute instance-groups managed wait-until NAME (--stable \| --version-target-reached)
gcloud compute instance-groups managed wait-until --stable instance-group-1
```

- `--version-target-reached`: Wait until all VM instances in the managed instance group have transitioned to…
- `--stable`: Wait until the managed instance group reaches a stable state with no ongoing…
- `--region`: Region of the managed instance group to operate on. If not specified, you…
- `--zone`: Zone of the managed instance group to operate on. If not specified, you might…

Flags: `--timeout`
