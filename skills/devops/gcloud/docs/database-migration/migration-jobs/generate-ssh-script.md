# `gcloud database-migration migration-jobs`

Manage Database Migration Service migration jobs. Back to [migration-jobs](../migration-jobs.md).

### `generate-ssh-script`  ⚠️ write

Generate a SSH script for a Database Migration Service migration job.

```bash
gcloud database-migration migration-jobs generate-ssh-script MIGRATION_JOB (--vm-zone) --vm
gcloud database-migration migration-jobs generate-ssh-script my-migration-job --vm=vm1 --vm-port=1111 --vm-machine-type=n1-standard-1
gcloud database-migration migration-jobs generate-ssh-script my-migration-job --vm=vm1 --vm-port=1111 --vm-zone=us-central1-a
```

- `--vm`: Bastion Compute Engine VM instance name to use or to create.
- `--vm-zone`: Zone the existing bastion VM instance is located in.
- `--region`: The name of the region. To set the `region` attribute: * provide the argument…
- `--vm-port`: Port that will be open on the bastion host.
- `--vm-machine-type`: Machine type for a new VM instance. To get a list of available machine types,…

Flags: `--endpoint-mode`, `--subnet`, `--vm-zone-create`
