# `gcloud bms nfs-shares`

Manage NFS shares in Bare Metal Solution. Back to [index](index.md).

### `create`  ⚠️ write

Create a Bare Metal Solution NFS share.

```bash
gcloud bms nfs-shares create NFS_SHARE --allowed-client --size-gib --storage-type
gcloud bms nfs-shares create my-share  --region=us-central1 --size-gib=256 --storage-type=SSD --allowed-client=network=my-network,network-project-id=some-other-project,cidr=10.130.240.24/29,mount-permissions=READ_ONLY,allow-dev=yes,allow-suid=no,enable-root-squash=yes --allowed-client=network=my-network2,cidr=10.130.240.26/28,mount-permissions=READ_WRITE,allow-dev=yes,allow-suid=yes,enable-root-squash=no
```

- `--size-gib`: The requested size of the NFS share in GiB
- `--storage-type`: Specifies the storage type of the underlying volume which will be created for…
- `--allowed-client`: Adds an allowed client to the NFS share. This flag can be repeated to specify…
- `--region`: Region of the resource. To set the `region` attribute: * provide the argument…

Flags: `--async`, `--labels`

### `delete`  ⚠️ write

Delete a Bare Metal Solution NFS share.

```bash
gcloud bms nfs-shares delete NFS_SHARE
gcloud bms nfs-shares delete my-share  --region=us-central1
```

- `--region`: Region of the resource. To set the `region` attribute: * provide the argument…

Flags: `--async`

### `describe`

Describe a Bare Metal solution NFS share.

```bash
gcloud bms nfs-shares describe NFS_SHARE
gcloud bms nfs-shares describe my-nfs-share --project=my-project --region=us-central1
```

- `--region`: Region of the resource. To set the `region` attribute: * provide the argument…

### `list`

List Bare Metal Solution NFS shares in a project.

```bash
gcloud bms nfs-shares list
gcloud bms nfs-shares list --region=us-central1
gcloud bms nfs-shares list
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--filter`, `--limit`

### `rename`  ⚠️ write

Rename a Bare Metal Solution nfs-share.

```bash
gcloud bms nfs-shares rename NFS_SHARE --new-name
gcloud bms nfs-shares rename my-nfs-share --new-name=my-new-nfs-share-name --region=us-central1 --project=bms-example-project
```

- `--new-name`: New nfs-share name for renaming an already existing nfs-share.
- `--region`: Region of the resource. To set the `region` attribute: * provide the argument…

### `update`  ⚠️ write

Update a Bare Metal Solution NFS share.

```bash
gcloud bms nfs-shares update NFS_SHARE
gcloud bms nfs-shares update my-share  --region=us-central1 --update-labels=key1=value1
gcloud bms nfs-shares update my-share --region=us-central1 --clear-labels
```

- `--region`: Region of the resource. To set the `region` attribute: * provide the argument…
- `--update-labels`: List of label KEY=VALUE pairs to update. If a label exists, its value is…
- `--clear-labels`: Remove all labels. If `--update-labels` is also specified then…

Flags: `--async` (+4 more: `--help`)
