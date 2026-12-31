# `gcloud compute instance-groups managed`

Read and manipulate Compute Engine managed instance groups. Back to [instance-groups.managed](../instance-groups.managed.md).

### `list-instances`

List instances present in the managed instance group.

```bash
gcloud compute instance-groups managed list-instances NAME
gcloud compute instance-groups managed list-instances my-group --format=yaml
```

- `--region`: Region of the managed instance group to operate on. If not specified, you…
- `--zone`: Zone of the managed instance group to operate on. If not specified, you might…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri` (+1 more: `--help`)
