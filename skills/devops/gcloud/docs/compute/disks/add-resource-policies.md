# `gcloud compute disks`

Read and manipulate Compute Engine disks. Back to [disks](../disks.md).

### `add-resource-policies`  ⚠️ write

Add resource policies to a Compute Engine disk.

```bash
gcloud compute disks add-resource-policies DISK_NAME --resource-policies
gcloud compute disks add-resource-policies my-disk --zone=ZONE --resource-policies=policy-1,policy-2
```

- `--resource-policies`: A list of resource policy names to be added to the disk. The policies must…
- `--region`: Region of the disk to add resource policies to. If not specified, you might be…
- `--zone`: Zone of the disk to add resource policies to. If not specified and the…
