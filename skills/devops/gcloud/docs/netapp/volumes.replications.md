# `gcloud netapp volumes replications`

Create and manage Cloud NetApp Volume Replications. Back to [index](index.md).

### `create`  ⚠️ write

Create a Cloud NetApp Volume Replication.

```bash
gcloud netapp volumes replications create REPLICATION --destination-volume-parameters --replication-schedule
gcloud netapp volumes replications create NAME --location=us-central1 --volume=vol1 --replication-schedule=EVERY_10_MINUTES --destination-volume-parameters=storage_pool=sp1,volume_id=vol2,share_name=share2
```

- `--replication-schedule`: The schedule for the Replication.
- `--destination-volume-parameters`: Required, sets `destination_volume_parameters` value. *description*::: Sets…
- `--location`: The location of the replication. To set the `location` attribute: * provide…
- `--volume`: ID of the volume or fully qualified identifier for the volume. To set the…

Flags: `--async`, `--cluster-location`, `--description`, `--labels`

### `delete`  ⚠️ write

Delete a Cloud NetApp Volume Replication.

```bash
gcloud netapp volumes replications delete REPLICATION
gcloud netapp volumes replications delete NAME --location=us-central1 --volume=vol1
gcloud netapp volumes replications delete NAME --location=us-central1 --volume=vol1 --async
```

- `--location`: The location of the replication. To set the `location` attribute: * provide…
- `--volume`: ID of the volume or fully qualified identifier for the volume. To set the…
- `--async`: Return immediately, without waiting for the operation in progress to complete.

### `describe`

Describe a Cloud NetApp Volume Replication.

```bash
gcloud netapp volumes replications describe REPLICATION
gcloud netapp volumes replications describe NAME --location=us-central1 --volume=vol1
```

- `--location`: The location of the replication. To set the `location` attribute: * provide…
- `--volume`: ID of the volume or fully qualified identifier for the volume. To set the…

### `establish-peering`  ⚠️ write

Establish peering for Hybrid replication.

```bash
gcloud netapp volumes replications establish-peering REPLICATION --peer-cluster-name --peer-svm-name --peer-volume-name
gcloud netapp volumes replications establish-peering NAME --volume=volume1 --peer-cluster-name=peer-cluster-name1 --peer-svm-name=peer-svm-name1 --peer-volume-name=peer-volume-name1 --peer-ip-addresses=1.1.1.1,2.2.2.2
```

- `--peer-cluster-name`: Name of the destination cluster to be peered with the source cluster.
- `--peer-svm-name`: Name of the local source vserver svm to be peered with the destination cluster.
- `--peer-volume-name`: Name of the source volume to be peered with the destination volume.
- `--location`: The location of the replication. To set the `location` attribute: * provide…
- `--volume`: ID of the volume or fully qualified identifier for the volume. To set the…

Flags: `--async`, `--peer-ip-addresses`

### `list`

List Cloud NetApp Volume Replications.

```bash
gcloud netapp volumes replications list
gcloud netapp volumes replications list --location=us-central1 --volume=vol1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--volume`: ID of the volume or fully qualified identifier for the volume. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `resume`  ⚠️ write

Resume a Cloud NetApp Volume Replication.

```bash
gcloud netapp volumes replications resume REPLICATION
gcloud netapp volumes replications resume NAME --location=us-central1 --volume=vol1
gcloud netapp volumes replications resume NAME --location=us-central1 --volume=vol1 --async
```

- `--location`: The location of the replication. To set the `location` attribute: * provide…
- `--volume`: ID of the volume or fully qualified identifier for the volume. To set the…
- `--async`: Return immediately, without waiting for the operation in progress to complete.

### `reverse`  ⚠️ write

Reverse a Cloud NetApp Volume Replication's direction.

```bash
gcloud netapp volumes replications reverse REPLICATION
gcloud netapp volumes replications reverse NAME --location=us-central1 --volume=vol1
gcloud netapp volumes replications reverse NAME --location=us-central1 --volume=vol1 --async
```

- `--location`: The location of the replication. To set the `location` attribute: * provide…
- `--volume`: ID of the volume or fully qualified identifier for the volume. To set the…
- `--async`: Return immediately, without waiting for the operation in progress to complete.

### `stop`  ⚠️ write

Stop a Cloud NetApp Volume Replication.

```bash
gcloud netapp volumes replications stop REPLICATION
gcloud netapp volumes replications stop NAME --location=us-central1 --volume=vol1
gcloud netapp volumes replications stop NAME --location=us-central1 --volume=vol1 --async
```

- `--location`: The location of the replication. To set the `location` attribute: * provide…
- `--volume`: ID of the volume or fully qualified identifier for the volume. To set the…
- `--async`: Return immediately, without waiting for the operation in progress to complete.

Flags: `--force`

### `sync`  ⚠️ write

Sync a Cloud NetApp Volume Replication.

```bash
gcloud netapp volumes replications sync REPLICATION
gcloud netapp volumes replications sync NAME --location=us-central1 --volume=vol1
gcloud netapp volumes replications sync NAME --location=us-central1 --volume=vol1 --async
```

- `--location`: The location of the replication. To set the `location` attribute: * provide…
- `--volume`: ID of the volume or fully qualified identifier for the volume. To set the…
- `--async`: Return immediately, without waiting for the operation in progress to complete.

### `update`  ⚠️ write

Update a Cloud NetApp Volume Replication.

```bash
gcloud netapp volumes replications update REPLICATION
gcloud netapp volumes replications update NAME --location=us-central1 --volume=vol1 --replication-schedule=EVERY_5_MINUTES --description="new description" --cluster-location= us-central1
```

- `--location`: The location of the replication. To set the `location` attribute: * provide…
- `--volume`: ID of the volume or fully qualified identifier for the volume. To set the…
- `--replication-schedule`: The schedule for the Replication.
- `--description`: A description of the Cloud NetApp Replication
- `--cluster-location`: Location of the user cluster.

Flags: `--async` (+3 more: `--help`)
