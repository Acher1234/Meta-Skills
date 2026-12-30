# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `delete`  ⚠️ write

Delete Compute Engine virtual machine instances.

```bash
gcloud compute instances delete INSTANCE_NAMES …
gcloud compute instances delete instance-1 --zone=us-central2-a
```

- `--zone`: Zone of the instances to delete. If not specified, you might be prompted to…

Flags: `--delete-disks`, `--keep-disks` (+1 more: `--help`)
