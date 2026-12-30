# `gcloud vmware datastores`

Manage VMware Engine datastores in Google Cloud VMware Engine. Back to [index](index.md).

### `create`  ⚠️ write

Create a datastore.

```bash
gcloud vmware datastores create DATASTORE (--filestore \| --netapp)
gcloud vmware datastores create my-datastore --location=us-west2-a --project=my-project --filestore=projects/my-project/locations/us-west2-a/instances/my-filestore-instance
gcloud vmware datastores create my-datastore --filestore=projects/my-project/locations/us-west2-a/instances/my-filestore-instance
```

- `--netapp`: Google NetApp volume to be used as datastore.
- `--filestore`: Google Filestore instance to be used as datastore.
- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…

Flags: `--async`, `--description`, `--third-party-nfs-file-share`, `--third-party-nfs-network`, `--third-party-nfs-servers`

### `delete`  ⚠️ write

Delete a datastore.

```bash
gcloud vmware datastores delete DATASTORE
gcloud vmware datastores delete my-datastore --location=us-west2-a --project=my-project
gcloud vmware datastores delete my-datastore
```

- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…

Flags: `--async`, `--etag`

### `describe`

Describe a datastore.

```bash
gcloud vmware datastores describe DATASTORE
gcloud vmware datastores describe my-datastore --location=us-west2-a --project=my-project
gcloud vmware datastores describe my-datastore
```

- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…

### `list`

List datastores.

```bash
gcloud vmware datastores list
gcloud vmware datastores list --location=us-west2-a --project=my-project
gcloud vmware datastores list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a datastore.

```bash
gcloud vmware datastores update DATASTORE
gcloud vmware datastores update my-datastore --location=us-west2-a --project=my-project --description="new description"
gcloud vmware datastores update my-datastore --description="new description"
```

- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…
- `--description`: New description for the datastore.

Flags: `--async`
