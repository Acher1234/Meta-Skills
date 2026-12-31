# `gcloud dataproc operations`

View and manage Dataproc operations. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel an active operation.

```bash
gcloud dataproc operations cancel OPERATION
```

- `--region`: Dataproc region for the operation. Each Dataproc region constitutes an…

### `delete`  ⚠️ write

Delete the record of an inactive operation.

```bash
gcloud dataproc operations delete OPERATION
```

- `--region`: Dataproc region for the operation. Each Dataproc region constitutes an…

### `describe`

View the details of an operation.

```bash
gcloud dataproc operations describe OPERATION
```

- `--region`: Dataproc region for the operation. Each Dataproc region constitutes an…

### `get-iam-policy`

Get IAM policy for an operation.

```bash
gcloud dataproc operations get-iam-policy OPERATION
```

- `--region`: Dataproc region for the operation. Each Dataproc region constitutes an…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

View the list of all operations.

```bash
gcloud dataproc operations list
```

- `--region`: Dataproc region to use. Each Dataproc region constitutes an independent…

Flags: `--cluster`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--state-filter`

### `set-iam-policy`  ⚠️ write

Set IAM policy for an operation.

```bash
gcloud dataproc operations set-iam-policy OPERATION POLICY_FILE
gcloud dataproc operations set-iam-policy example-operation policy.json
```

- `--region`: Dataproc region for the operation. Each Dataproc region constitutes an…
