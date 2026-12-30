# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `set-disk-auto-delete`  ⚠️ write

Set auto-delete behavior for disks.

```bash
gcloud compute instances set-disk-auto-delete INSTANCE_NAME (--device-name \| --disk)
gcloud compute instances set-disk-auto-delete my-instance --auto-delete --disk=my-disk
gcloud compute instances set-disk-auto-delete my-instance --auto-delete --device-name=my-device
```

- `--disk`: Specifies a disk to set auto-delete for by its resource name. If you specify a…
- `--device-name`: Specifies a disk to set auto-delete for by its device name, which is the name…
- `--zone`: Zone of the instance to operate on. If not specified, you might be prompted to…
- `--auto-delete`: Enables auto-delete for the given disk. Enabled by default, use…
