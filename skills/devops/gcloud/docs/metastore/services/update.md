# `gcloud metastore services`

Manage Dataproc Metastore services. Back to [services](../services.md).

### `update`  ⚠️ write

Update a Dataproc Metastore service.

```bash
gcloud metastore services update SERVICE
gcloud metastore services update my-metastore-service --port=8080 --update-labels=env=test,foo=bar
```

- `--location`: The location of the Dataproc Metastore service. If not specified, will use…
- `--port`: The TCP port on which the Metastore service will listen.
- `--update-labels`: List of label KEY=VALUE pairs to update. If a label exists, its value is…

Flags: `--async`, `--autoscaling-enabled`, `--data-catalog-sync`, `--deletion-protection`, `--enable-scheduled-backup`, `--endpoint-protocol`, `--instance-size`, `--kerberos-principal`, `--keytab`, `--krb5-config`, `--maintenance-window-day`, `--maintenance-window-hour`, `--max-scaling-factor`, `--min-scaling-factor`, `--scaling-factor`, `--scheduled-backup-configs-from-file`, `--scheduled-backup-cron`, `--scheduled-backup-location`, `--tier` (+9 more: `--help`)
