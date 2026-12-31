# `gcloud compute instance-groups managed`

Read and manipulate Compute Engine managed instance groups. Back to [instance-groups.managed](../instance-groups.managed.md).

### `create-instance`  ⚠️ write

Create a new virtual machine instance in a managed instance group with a defined name and optionally its stateful configuration.

```bash
gcloud compute instance-groups managed create-instance NAME --instance
gcloud compute instance-groups managed create-instance my-group --region=europe-west4 --instance=instance-1 --stateful-disk='device-name=foo,source=https://compute.googleapis.com/compute/alpha/projects/my-project/zones/europe-west4/disks/disk-1,mode=rw,auto-delete=on-permanent-instance-deletion' --stateful-metadata='my-key=my-value' --stateful-internal-ip=address=192.168.0.10,auto-delete=on-permanent-instance-deletion --stateful-external-ip=address=/projects/example-project/regions/europe-west4/addresses/my-address,interface-name=nic1
gcloud compute instance-groups managed create-instance my-group --region=europe-west4 --instance=zones/europe-west4-b/instances/instance-1
```

- `--instance`: Unique short name or partial URI of the new Compute Engine instance to create…
- `--zone`: Zone of the managed instance group. This flag is only applicable for zonal…
- `--region`: Region of the managed instance group to create instance in. If not specified,…
- `--stateful-disk`: Disks considered stateful by the instance group. Managed instance groups…
- `--stateful-metadata`: Additional metadata to be made available to the guest operating system in…

Flags: `--stateful-external-ip`, `--stateful-internal-ip`
