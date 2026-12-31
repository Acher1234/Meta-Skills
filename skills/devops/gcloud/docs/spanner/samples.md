# `gcloud spanner samples`

Cloud Spanner sample apps. Back to [index](index.md).

### `backend`  ⚠️ write

Run the backend gRPC service for the given Cloud Spanner sample app.

```bash
gcloud spanner samples backend APPNAME --instance-id
gcloud spanner samples backend finance --instance-id=my-instance
```

- `--instance-id`: The Cloud Spanner instance ID for the sample app.

Flags: `--database-id`, `--duration`, `--port`

### `init`  ⚠️ write

Initialize a Cloud Spanner sample app.

```bash
gcloud spanner samples init APPNAME --instance-id
gcloud spanner samples init finance --instance-id=my-instance
gcloud spanner samples init finance-graph --instance-id=my-instance
```

- `--instance-id`: The Cloud Spanner instance ID for the sample app.

Flags: `--database-id`

### `list`

List available sample applications.

```bash
gcloud spanner samples list
gcloud spanner samples list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `run`  ⚠️ write

Run the given Cloud Spanner sample app.

```bash
gcloud spanner samples run APPNAME --instance-id
gcloud spanner samples run finance --instance-id=my-instance
```

- `--instance-id`: The Cloud Spanner instance ID for the sample app.

Flags: `--cleanup`, `--database-id`, `--duration`, `--skip-init`

### `workload`  ⚠️ write

Generate gRPC traffic for a given sample app's backend service.

```bash
gcloud spanner samples workload APPNAME
gcloud spanner samples workload finance
```

Flags: `--duration`, `--port`, `--target-qps`
