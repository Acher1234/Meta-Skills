# `gcloud metastore services`

Manage Dataproc Metastore services. Back to [services](../services.md).

### `create`  ⚠️ write

Create a Dataproc Metastore service.

```bash
gcloud metastore services create SERVICE
gcloud metastore services create my-metastore-service --location=us-central1 --port=9090
gcloud metastore services create my-metastore-service --location=us-central1 --network=foo
```

- `--location`: The location of the Dataproc Metastore service. If not specified, will use…
- `--port`: The TCP port on which the Metastore service will listen. If unspecified, the…
- `--network`: The name of the network on which the service can be accessed. This can be the…

Flags: `--async`, `--autoscaling-enabled`, `--auxiliary-versions`, `--auxiliary-versions-from-file`, `--consumer-subnetworks`, `--data-catalog-sync`, `--database-type`, `--deletion-protection`, `--enable-scheduled-backup`, `--encryption-kms-key`, `--endpoint-protocol`, `--hive-metastore-configs`, `--hive-metastore-configs-from-file`, `--hive-metastore-version`, `--instance-size`, `--kerberos-principal`, `--keytab`, `--krb5-config`, `--labels`, `--maintenance-window-day` (+11 more: `--help`)
