# `gcloud compute disks`

Read and manipulate Compute Engine disks. Back to [disks](../disks.md).

### `remove-resource-policies`  ⚠️ write

Remove resource policies from a Compute Engine disk.

```bash
gcloud compute disks remove-resource-policies DISK_NAME --resource-policies
gcloud compute disks remove-resource-policies my-disk --zone=ZONE --resource-policies=POLICY
```

- `--resource-policies`: A list of resource policy names to be removed from the disk. The policies must…
- `--region`: Region of the disk to remove resource policies from. If not specified, you…
- `--zone`: Zone of the disk to remove resource policies from. If not specified and the…
