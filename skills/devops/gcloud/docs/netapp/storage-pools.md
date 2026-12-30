# `gcloud netapp storage-pools`

Create and manage Cloud NetApp Storage Pools. Back to [index](index.md).

### `create`  ⚠️ write

Create a Cloud NetApp Storage Pool.

```bash
gcloud netapp storage-pools create STORAGE_POOL --capacity --network --service-level
gcloud netapp storage-pools create NAME --location=us-central1 --service-level=standard --capacity=2048 --network=name=default --active-directory=ad1 --kms-config=kms-config1 --enable-ldap=true --description="example description"
gcloud netapp storage-pools create NAME --location=us-central1 --service-level=standard --capacity=2048 --network=name=projects/VPC_PROJECT/locations/us-central1/networks/default --active-directory=ad1 --kms-config=kms-config1 --enable-ldap=true --description="example description"
```

- `--service-level`: The service level for the Cloud NetApp Storage Pool. For more details, see:…
- `--capacity`: The desired capacity of the Storage Pool in GiB or TiB units.If no capacity…
- `--network`: Network configuration for a Cloud NetApp Files Storage Pool. Specifying…
- `--zone`: String indicating active zone of the Storage Pool
- `--location`: The location of the storage_pool. To set the `location` attribute: * provide…

Flags: `--active-directory`, `--allow-auto-tiering`, `--async`, `--custom-performance-enabled`, `--description`, `--enable-ldap`, `--kms-config`, `--labels`, `--mode`, `--qos-type`, `--replica-zone`, `--scale-type`, `--total-iops`, `--total-throughput`, `--type`

### `delete`  ⚠️ write

Delete a Cloud NetApp Storage Pool.

```bash
gcloud netapp storage-pools delete STORAGE_POOL
gcloud netapp storage-pools delete NAME --location=us-central1
gcloud netapp storage-pools delete NAME --location=us-central1 --async
```

- `--location`: The location of the storage_pool. To set the `location` attribute: * provide…
- `--async`: Return immediately, without waiting for the operation in progress to complete.

### `describe`

Show metadata for a Cloud NetApp Storage Pool.

```bash
gcloud netapp storage-pools describe STORAGE_POOL
gcloud netapp storage-pools describe NAME --location=us-central1
```

- `--location`: The location of the storage_pool. To set the `location` attribute: * provide…

### `execute`  ⚠️ write

Execute an ONTAP CLI command.

```bash
gcloud netapp storage-pools execute STORAGE_POOL ONTAP_COMMAND
```

- `--location`: The location of the storage_pool. To set the `location` attribute: * provide…

### `list`

List Cloud NetApp Storage Pools.

```bash
gcloud netapp storage-pools list
gcloud netapp storage-pools list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `list-backup-configs`

List backup configurations for all volumes in an ONTAP-mode Storage Pool.

```bash
gcloud netapp storage-pools list-backup-configs STORAGE_POOL
gcloud netapp storage-pools list-backup-configs NAME --location=us-central1
```

- `--location`: The location of the storage_pool. To set the `location` attribute: * provide…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `restore-volume`  ⚠️ write

Restore a backup to a volume in a specified ONTAP-mode Storage Pool.

```bash
gcloud netapp storage-pools restore-volume STORAGE_POOL --backup --volume-uuid
gcloud netapp storage-pools restore-volume NAME --location=us-central1 --backup=projects/my-project/locations/us-central1/backupVaults/my-vault/backups/backup-1 --volume-uuid=5dc61a44-3d99-11f1-b8ff-39021cc41d7a
gcloud netapp storage-pools restore-volume NAME --location=us-central1 --backup=projects/my-project/locations/us-central1/backupVaults/my-vault/dataSources/my-ds/backups/backup-1 --volume-uuid=5dc61a44-3d99-11f1-b8ff-39021cc41d7a
```

- `--backup`: ID of the backup or fully qualified identifier for the backup. To set the…
- `--volume-uuid`: The UUID of the ONTAP-mode volume to restore to.
- `--location`: The location of the storage_pool. To set the `location` attribute: * provide…

Flags: `--async`, `--backup-vault`, `--file-list`, `--restore-destination-path`

### `switch`  ⚠️ write

Switch a Regional Cloud NetApp Flex Storage Pool zone.

```bash
gcloud netapp storage-pools switch STORAGE_POOL
gcloud netapp storage-pools switch NAME --location=us-central1
gcloud netapp storage-pools switch NAME --location=us-central1 --async
```

- `--location`: The location of the storage_pool. To set the `location` attribute: * provide…
- `--async`: Return immediately, without waiting for the operation in progress to complete.

### `update`  ⚠️ write

Update a Cloud NetApp Storage Pool.

```bash
gcloud netapp storage-pools update STORAGE_POOL
gcloud netapp storage-pools update NAME --location=us-central1 --capacity=4096 --active-directory=ad-2 --description="new description" --update-labels=key1=val1
```

- `--zone`: String indicating active zone of the Storage Pool
- `--location`: The location of the storage_pool. To set the `location` attribute: * provide…
- `--capacity`: The desired capacity of the Storage Pool in GiB or TiB units.If no capacity…
- `--active-directory`: ID of the active_directory or fully qualified identifier for the…
- `--description`: A description of the Cloud NetApp Storage Pool

Flags: `--allow-auto-tiering`, `--async`, `--qos-type`, `--replica-zone`, `--total-iops`, `--total-throughput` (+3 more: `--help`)

### `update-backup-config`  ⚠️ write

Update backup config of a volume in an ONTAP-mode Storage Pool.

```bash
gcloud netapp storage-pools update-backup-config STORAGE_POOL --backup-config --volume-uuid
gcloud netapp storage-pools update-backup-config NAME --location=us-central1 --volume-uuid=5dc61a44-3d99-11f1-b8ff-39021cc41d7a --backup-config=backup-vault=my-vault,enable-scheduled-backups=true
```

- `--volume-uuid`: The UUID of the volume to update backup config for.
- `--backup-config`: Backup Config contains backup related config on a volume in ONTAP-mode Storage…
- `--location`: The location of the storage_pool. To set the `location` attribute: * provide…

Flags: `--async`

### `validate-directory-service`  ⚠️ write

Validate directory service for a Cloud Netapp storage pool.

```bash
gcloud netapp storage-pools validate-directory-service STORAGE_POOL
gcloud netapp storage-pools validate-directory-service NAME --location=us-central1 --directory-service-type=ACTIVE_DIRECTORY
```

- `--location`: The location of the storage_pool. To set the `location` attribute: * provide…
- `--directory-service-type`: String indicating directory service type for the Storage Pool

Flags: `--async`
