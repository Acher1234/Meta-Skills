# `gcloud compute instance-groups managed`

Read and manipulate Compute Engine managed instance groups. Back to [instance-groups.managed](../instance-groups.managed.md).

### `resize`  ⚠️ write

Set managed instance group size.

```bash
gcloud compute instance-groups managed resize NAME --size
```

- `--size`: Target number of running instances in managed instance group.
- `--region`: Region of the managed instance group to operate on. If not specified, you…
- `--zone`: Zone of the managed instance group to operate on. If not specified, you might…
