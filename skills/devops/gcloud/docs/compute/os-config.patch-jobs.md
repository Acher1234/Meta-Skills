# `gcloud compute os-config patch-jobs`

Manage OS patches for Compute Engine VMs. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel a specific OS patch job which must currently be active.

```bash
gcloud compute os-config patch-jobs cancel PATCH_JOB
```

### `describe`

Describe a specified OS patch job.

```bash
gcloud compute os-config patch-jobs describe PATCH_JOB
```

### `execute`  ⚠️ write

Execute an OS patch on the specified VM instances.

```bash
gcloud compute os-config patch-jobs execute (--instance-filter-all)
gcloud compute os-config patch-jobs execute --display-name="my patch job" --instance-filter-all
gcloud compute os-config patch-jobs execute --instance-filter-names="zones/us-east1-b/instances/instance-1"
```

- `--instance-filter-all`: A filter that targets all instances in the project.
- `--display-name`: Display name for this patch job. This does not have to be unique.
- `--instance-filter-names`: A filter that targets instances of any of the specified names. Instances are…

Flags: `--apt-dist`, `--apt-excludes`, `--apt-exclusive-packages`, `--async`, `--description`, `--dry-run`, `--duration`, `--instance-filter-group-labels`, `--instance-filter-name-prefixes`, `--instance-filter-zones`, `--mig-instances-allowed`, `--post-patch-linux-executable`, `--post-patch-linux-success-codes`, `--post-patch-windows-executable`, `--post-patch-windows-success-codes`, `--pre-patch-linux-executable`, `--pre-patch-linux-success-codes`, `--pre-patch-windows-executable`, `--pre-patch-windows-success-codes`, `--reboot-config` (+17 more: `--help`)

### `list`

List ongoing and completed patch jobs.

```bash
gcloud compute os-config patch-jobs list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `list-instance-details`

List the instance details for an OS patch job.

```bash
gcloud compute os-config patch-jobs list-instance-details PATCH_JOB
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`
