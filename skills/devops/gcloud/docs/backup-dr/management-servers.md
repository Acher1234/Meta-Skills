# `gcloud backup-dr management-servers`

Manage Backup and DR management server. Back to [index](index.md).

### `create`  ⚠️ write

Create a new management server in the project.

```bash
gcloud backup-dr management-servers create MANAGEMENT_SERVER
gcloud backup-dr management-servers create sample-ms --project=sample-project --location=us-central1
```

- `--location`: The location of the Management Server. To set the `location` attribute: *…

Flags: `--async`, `--network`

### `delete`  ⚠️ write

Delete the specified Management Server.

```bash
gcloud backup-dr management-servers delete MANAGEMENT_SERVER
gcloud backup-dr management-servers delete sample-ms --project=sample-project --location=us-central1
```

- `--location`: The location of the Management Server. To set the `location` attribute: *…

Flags: `--async`

### `describe`

Show details of the management server.

```bash
gcloud backup-dr management-servers describe MANAGEMENT_SERVER
gcloud backup-dr management-servers describe MANAGEMENT_SERVER
```

- `--location`: Location ID of the resource. To set the `location` attribute: * provide the…

### `list`

List management servers in the project.

```bash
gcloud backup-dr management-servers list
gcloud backup-dr management-servers list
gcloud backup-dr management-servers list --location=my-location
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
