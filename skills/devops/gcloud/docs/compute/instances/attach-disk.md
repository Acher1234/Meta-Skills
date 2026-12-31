# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `attach-disk`  ⚠️ write

Attach a disk to an instance.

```bash
gcloud compute instances attach-disk INSTANCE_NAME --disk
gcloud compute instances attach-disk my-instance --disk=my-disk --boot
gcloud compute instances attach-disk my-instance --device-name=my-device --mode=ro
```

- `--disk`: The name of the disk to attach to the instance.
- `--zone`: Zone of the instance to operate on. If not specified, you might be prompted to…
- `--boot`: Attach the disk to the instance as a boot disk.
- `--device-name`: An optional name that indicates the disk name the guest operating system will…
- `--mode`: Specifies the mode of the disk. _MODE_ must be one of: *ro*::: Read-only.…

Flags: `--csek-key-file`, `--disk-scope`, `--force-attach`, `--interface`
