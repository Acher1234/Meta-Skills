# `gcloud database-migration connection-profiles`

Manage Database Migration Service connection profiles. Back to [index](index.md).

### `delete`  ⚠️ write

Delete a Database Migration Service connection profile.

```bash
gcloud database-migration connection-profiles delete CONNECTION_PROFILE
gcloud database-migration connection-profiles delete CONNECTION_PROFILE --region=us-central1
```

- `--region`: The name of the region. To set the `region` attribute: * provide the argument…

Flags: `--endpoint-mode`, `--force`

### `describe`

Show details about a Database Migration Service connection profile.

```bash
gcloud database-migration connection-profiles describe CONNECTION_PROFILE
gcloud database-migration connection-profiles describe my-connection-profile --region=us-central1
```

- `--region`: The name of the region. To set the `region` attribute: * provide the argument…

Flags: `--endpoint-mode`

### `fetch-static-ips`  ⚠️ write

List IPs used for static IP connectivity method.

```bash
gcloud database-migration connection-profiles fetch-static-ips REGION
gcloud database-migration connection-profiles fetch-static-ips my-location
```

Flags: `--endpoint-mode`, `--fetch-reserved-public-ips`

### `list`

List Database Migration Service connection profiles.

```bash
gcloud database-migration connection-profiles list
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `test`  ⚠️ write

Test a Database Migration Service connection profile.

```bash
gcloud database-migration connection-profiles test CONNECTION_PROFILE
gcloud database-migration connection-profiles test my-profile --region=us-central1
```

- `--region`: The Cloud region for the connection_profile. To set the `region` attribute: *…

Flags: `--endpoint-mode` (+1 more: `--help`)

### `update`  ⚠️ write

Update a Database Migration Service connection profile.

```bash
gcloud database-migration connection-profiles update CONNECTION_PROFILE
gcloud database-migration connection-profiles update my-profile --region=us-central1 --username=new-user
```

- `--region`: The Cloud region for the connection_profile. To set the `region` attribute: *…
- `--username`: Username that Database Migration Service uses to connect to the database.…

Flags: `--alloydb-cluster`, `--ca-certificate`, `--client-certificate`, `--cloudsql-instance`, `--cloudsql-project-id`, `--database`, `--database-service`, `--dbm-port`, `--disable-iam-authentication`, `--display-name`, `--enable-iam-authentication`, `--endpoint-mode`, `--forward-ssh-hostname`, `--forward-ssh-password`, `--forward-ssh-port`, `--forward-ssh-private-key`, `--forward-ssh-username`, `--gcs-bucket`, `--gcs-prefix`, `--host` (+12 more: `--help`)
