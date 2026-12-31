# `gcloud netapp host-groups`

Create and manage Cloud NetApp Host Groups. Back to [index](index.md).

### `create`  ⚠️ write

Create a Cloud NetApp Host Group.

```bash
gcloud netapp host-groups create HOST_GROUP --hosts --os-type --type
gcloud netapp host-groups create NAME --location=us-central1 --type=ISCSI_INITIATOR --hosts=host1,host2 --os-type=LINUX
```

- `--type`: String indicating the type of host group. The supported values are:…
- `--hosts`: List of hosts in the host group.
- `--os-type`: String indicating the OS type of the hosts in the host group. The supported…
- `--location`: The location of the host_group. To set the `location` attribute: * provide the…

Flags: `--async`, `--description`, `--labels`

### `delete`  ⚠️ write

Delete a Cloud NetApp Host Group.

```bash
gcloud netapp host-groups delete HOST_GROUP
gcloud netapp host-groups delete NAME --location=us-central1
gcloud netapp host-groups delete NAME --location=us-central1 --async
```

- `--location`: The location of the host_group. To set the `location` attribute: * provide the…
- `--async`: Return immediately, without waiting for the operation in progress to complete.

### `describe`

Describe a Cloud NetApp Host Group.

```bash
gcloud netapp host-groups describe HOST_GROUP
gcloud netapp host-groups describe NAME --location=us-central1
```

- `--location`: The location of the host_group. To set the `location` attribute: * provide the…

### `list`

List Cloud NetApp Host Groups.

```bash
gcloud netapp host-groups list
gcloud netapp host-groups list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Cloud NetApp Host Group.

```bash
gcloud netapp host-groups update HOST_GROUP
gcloud netapp host-groups update NAME --location=us-central1 --description="new description" --hosts="host3,host4" --update-labels=key2=val2
```

- `--location`: The location of the host_group. To set the `location` attribute: * provide the…
- `--description`: A description of the Cloud NetApp Host Group
- `--hosts`: List of hosts in the host group.
- `--update-labels`: List of label KEY=VALUE pairs to update. If a label exists, its value is…

Flags: `--async` (+2 more: `--help`)
