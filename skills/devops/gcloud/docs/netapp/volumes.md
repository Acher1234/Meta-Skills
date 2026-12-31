# `gcloud netapp volumes`

Create and manage Cloud NetApp Volumes. Back to [index](index.md).

### `create`  ⚠️ write

Create a Cloud NetApp Volume.

```bash
gcloud netapp volumes create VOLUME --capacity --protocols --storage-pool
gcloud netapp volumes create NAME --capacity=1024 --protocols=nfsv3,nfsv4 --share-name=share1 --storage-pool=sp1 --description="test description" --enable-kerberos=true --unix-permissions=0755 --async
gcloud netapp volumes create NAME --capacity=1024 --protocols=smb --share-name=share2 --storage-pool=sp2 --description="test smb" --security-style=ntfs --smb-settings=SHOW_SNAPSHOT,SHOW_PREVIOUS_VERSIONS,ACCESS_BASED_ENUMERATION --snap-reserve=0.1 --async
```

- `--capacity`: The desired capacity of the Volume in GiB or TiB units.If no capacity unit is…
- `--protocols`: Type of File System protocols for the Cloud NetApp Volume. Valid component…
- `--storage-pool`: ID of the storage_pool or fully qualified identifier for the storage_pool. To…
- `--location`: The location of the volume. To set the `location` attribute: * provide the…
- `--share-name`: Share name of the Mount path clients will use.

Flags: `--async`, `--backup-config`, `--backup-vault`, `--block-devices`, `--cache-parameters`, `--cache-pre-populate`, `--description`, `--enable-kerberos`, `--export-policy`, `--hybrid-replication-parameters`, `--labels`, `--large-capacity`, `--large-capacity-config`, `--multiple-endpoints`, `--restricted-actions`, `--security-style`, `--smb-settings`, `--snap-reserve`, `--snapshot-daily`, `--snapshot-directory` (+8 more: `--help`)

### `delete`  ⚠️ write

Delete a Cloud NetApp Volume.

```bash
gcloud netapp volumes delete VOLUME
gcloud netapp volumes delete NAME --location=us-central1
gcloud netapp volumes delete NAME --location=us-central1 --async
```

- `--location`: The location of the volume. To set the `location` attribute: * provide the…
- `--async`: Return immediately, without waiting for the operation in progress to complete.

Flags: `--force`

### `describe`

Show metadata for a Cloud NetApp Volume.

```bash
gcloud netapp volumes describe VOLUME
gcloud netapp volumes describe NAME --location=us-central1
```

- `--location`: The location of the volume. To set the `location` attribute: * provide the…

### `establish-peering`  ⚠️ write

Establish peering for Cache Volumes.

```bash
gcloud netapp volumes establish-peering VOLUME --peer-cluster-name --peer-svm-name --peer-volume-name
gcloud netapp volumes establish-peering NAME --location=us-central1 --peer-cluster-name=peer-cluster-name1 --peer-svm-name=peer-svm-name1 --peer-volume-name=peer-volume-name1 --peer-ip-addresses=1.1.1.1,2.2.2.2
```

- `--peer-cluster-name`: Name of the destination cluster to be peered with the source cluster.
- `--peer-svm-name`: Name of the local source vserver svm to be peered with the destination cluster.
- `--peer-volume-name`: Name of the source volume to be peered with the destination volume.
- `--location`: The location of the volume. To set the `location` attribute: * provide the…
- `--peer-ip-addresses`: List of ip addresses to be used for peering. This is required for cluster…

Flags: `--async`

### `get-split-status`

Retrieves the split status of a Cloud NetApp clone volume.

```bash
gcloud netapp volumes get-split-status VOLUME
gcloud netapp volumes get-split-status `my-clone` --location=`us-central1`
```

- `--location`: The location of the volume. To set the `location` attribute: * provide the…

### `list`

List Cloud NetApp Volumes.

```bash
gcloud netapp volumes list
gcloud netapp volumes list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `restore-backup-files`  ⚠️ write

Restore specific files from a backup to a Volume.

```bash
gcloud netapp volumes restore-backup-files VOLUME --backup --file-list
gcloud netapp volumes restore-backup-files NAME --location=us-central1 --backup=backup-1 --file-list=file1.txt,file2.txt --restore-destination-path=/path/to/destination/directory
```

- `--backup`: ID of the backup or fully qualified identifier for the backup. To set the…
- `--file-list`: List of files to be restored in the form of their absolute path as in source…
- `--location`: The location of the volume. To set the `location` attribute: * provide the…
- `--restore-destination-path`: Name of the absolute directory path in the destination volume..

Flags: `--async`, `--backup-vault`

### `revert`  ⚠️ write

Revert a Cloud NetApp Volume back to a specified Snapshot.

```bash
gcloud netapp volumes revert VOLUME --snapshot
gcloud netapp volumes revert NAME --location=us-central1 --snapshot="snapshot1"
```

- `--snapshot`: ID of the snapshot or fully qualified identifier for the snapshot. To set the…
- `--location`: The location of the volume. To set the `location` attribute: * provide the…

Flags: `--async`

### `start-split`  ⚠️ write

Starts splitting a Cloud NetApp clone volume from its source volume.

```bash
gcloud netapp volumes start-split VOLUME
gcloud netapp volumes start-split `my-clone` --location=`us-central1`
```

- `--location`: The location of the volume. To set the `location` attribute: * provide the…

Flags: `--async`

### `update`  ⚠️ write

Update a Cloud NetApp Volume.

```bash
gcloud netapp volumes update VOLUME
gcloud netapp volumes update NAME --location=us-central1 --capacity=4096 --description="new description" --enable-kerberos=false --storage-pool=sp3 --unix-permissions=0777
```

- `--location`: The location of the volume. To set the `location` attribute: * provide the…
- `--capacity`: The desired capacity of the Volume in GiB or TiB units.If no capacity unit is…
- `--description`: A description of the Cloud NetApp Volume
- `--enable-kerberos`: Boolean flag indicating whether Volume is a kerberos Volume or not
- `--storage-pool`: ID of the storage_pool or fully qualified identifier for the storage_pool. To…

Flags: `--async`, `--backup-config`, `--backup-vault`, `--block-devices`, `--cache-parameters`, `--cache-pre-populate`, `--export-policy`, `--protocols`, `--restricted-actions`, `--security-style`, `--share-name`, `--smb-settings`, `--snap-reserve`, `--snapshot-daily`, `--snapshot-directory`, `--snapshot-hourly`, `--snapshot-monthly`, `--snapshot-weekly`, `--source-backup`, `--source-snapshot` (+6 more: `--help`)
