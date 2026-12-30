# `gcloud compute instance-groups managed instance-configs`

Manage instance-specific settings in a managed instance group. Back to [index](index.md).

### `create`  ⚠️ write

Create a per-instance config for an instance in a managed instance group.

```bash
gcloud compute instance-groups managed instance-configs create NAME --instance
gcloud compute instance-groups managed instance-configs create my-group --region=europe-west4 --instance=my-instance --stateful-disk=device-name=my-disk,source=projects/my-project/zones/us-central1-a/disks/my-disk-3 --stateful-metadata="my-key=my-value"
gcloud compute instance-groups managed instance-configs create my-group --region=europe-west4 --instance=my-instance --stateful-internal-ip=address=192.168.0.10,interface-name=nic0 --stateful-external-ip=address=/projects/example-project/regions/europe-west4/addresses/my-address,interface-name=nic0
```

- `--instance`: URI/name of an existing instance in the managed instance group.
- `--zone`: Zone of the managed instance group to create a per-instance config for. If not…
- `--region`: Region of the managed instance group to create a per-instance config for. If…
- `--stateful-disk`: Disks considered stateful by the instance group. Managed instance groups…
- `--stateful-metadata`: Additional metadata to be made available to the guest operating system in…

Flags: `--instance-update-minimal-action`, `--stateful-external-ip`, `--stateful-internal-ip` (+1 more: `--help`)

### `delete`  ⚠️ write

Delete per-instance configs from a managed instance group.

```bash
gcloud compute instance-groups managed instance-configs delete NAME --instances
gcloud compute instance-groups managed instance-configs delete my-group --region=europe-west4 --instances=my-instance
```

- `--instances`: Comma-separated list of instance names or URIs whose per-instance…
- `--zone`: Zone of the managed instance group to delete. If not specified, you might be…
- `--region`: Region of the managed instance group to delete. If not specified, you might be…

Flags: `--instance-update-minimal-action` (+1 more: `--help`)

### `list`

List per-instance configs of a managed instance group.

```bash
gcloud compute instance-groups managed instance-configs list NAME
gcloud compute instance-groups managed instance-configs list my-group --region=europe-west4
```

- `--zone`: Zone of the managed instance group to list instance configs for. If not…
- `--region`: Region of the managed instance group to list instance configs for. If not…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `update`  ⚠️ write

Update per-instance config of a managed instance group.

```bash
gcloud compute instance-groups managed instance-configs update NAME --instance
gcloud compute instance-groups managed instance-configs update my-group --region=europe-west4 --instance=my-instance --stateful-disk=device-name=my-disk-3,source=projects/my-project/zones/us-central1-a/disks/my-disk-3 --remove-stateful-disks=my-disk-1,my-disk-2 --stateful-metadata='my-key=my-value'
gcloud compute instance-groups managed instance-configs update my-group --region=europe-west4 --instance=my-instance --stateful-internal-ip=address=192.168.0.10,interface-name=nic0
```

- `--instance`: URI/name of an existing instance in the managed instance group.
- `--zone`: Zone of the managed instance group to update per-instance config for. If not…
- `--region`: Region of the managed instance group to update per-instance config for. If not…
- `--stateful-disk`: Disks considered stateful by the instance group. Managed instance groups…
- `--remove-stateful-disks`: Remove stateful configuration for the specified disks from the instance's…

Flags: `--instance-update-minimal-action`, `--stateful-external-ip`, `--stateful-internal-ip`, `--stateful-metadata` (+4 more: `--help`)
