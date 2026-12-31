# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `detach-disk`  ⚠️ write

Detach disks from Compute Engine virtual machine instances.

```bash
gcloud compute instances detach-disk INSTANCE_NAME (--device-name \| --disk)
gcloud compute instances detach-disk my-instance --disk=my-disk
gcloud compute instances detach-disk my-instance --device-name=my-device
```

- `--disk`: Specifies a disk to detach by its resource name. If you specify a disk to…
- `--device-name`: Specifies a disk to detach by its device name, which is the name that the…
- `--zone`: Zone of the instance to operate on. If not specified, you might be prompted to…

Flags: `--disk-scope`
