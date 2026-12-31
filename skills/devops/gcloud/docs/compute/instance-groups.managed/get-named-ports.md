# `gcloud compute instance-groups managed`

Read and manipulate Compute Engine managed instance groups. Back to [instance-groups.managed](../instance-groups.managed.md).

### `get-named-ports`

Lists the named ports for an instance group resource.

```bash
gcloud compute instance-groups managed get-named-ports NAME
gcloud compute instance-groups managed get-named-ports example-instance-group --zone=us-central1-a
```

- `--region`: Region of the instance group to operate on. If not specified, you might be…
- `--zone`: Zone of the instance group to operate on. If not specified, you might be…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
