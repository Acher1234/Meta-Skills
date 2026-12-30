# `gcloud metastore federations`

Manage Dataproc Metastore federations. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add an IAM policy binding to a federation.

```bash
gcloud metastore federations add-iam-policy-binding FEDERATION --member --role
gcloud metastore federations add-iam-policy-binding my-federation --member='user:test-user@gmail.com' --role='roles/metastore.admin'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--location`: The location of the Dataproc Metastore service. If not specified, will use…

### `create`  ⚠️ write

Create a Dataproc Metastore federation.

```bash
gcloud metastore federations create FEDERATION --backends
gcloud metastore federations create my-metastore-federation --location=us-central1 --backends=1=dpms:dpms1,2=dpms:projects/my-project/locations/us-central1/services/dpms2
```

- `--backends`: Backends from which the federation service serves metadata at query time. The…
- `--location`: The location of the Dataproc Metastore service. If not specified, will use…

Flags: `--async`, `--hive-metastore-version`, `--labels`, `--tags`

### `delete`  ⚠️ write

Delete one or more Dataproc Metastore federations.

```bash
gcloud metastore federations delete FEDERATIONS …
gcloud metastore federations delete my-metastore-federation --location=us-central1
gcloud metastore federations delete federation-1 federation-2 --location=us-central1
```

- `--location`: Location to which the federations belongs. To set the `location` attribute: *…

Flags: `--async`

### `describe`

Describe a Dataproc Metastore federation.

```bash
gcloud metastore federations describe FEDERATION
gcloud metastore federations describe my-metastore-federation --location=us-central1
```

- `--location`: The location of the Dataproc Metastore service. If not specified, will use…

### `get-iam-policy`

Get the IAM policy for the federation.

```bash
gcloud metastore federations get-iam-policy FEDERATION
gcloud metastore federations get-iam-policy my-federation
```

- `--location`: The location of the Dataproc Metastore service. If not specified, will use…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List Dataproc Metastore federations.

```bash
gcloud metastore federations list
gcloud metastore federations list --location=us-central1
gcloud metastore federations list --location=-
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove an IAM policy binding from a federation.

```bash
gcloud metastore federations remove-iam-policy-binding FEDERATION --member --role
gcloud metastore federations remove-iam-policy-binding my-federation --member='user:test-user@gmail.com' --role='roles/metastore.admin'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--location`: The location of the Dataproc Metastore service. If not specified, will use…

### `set-iam-policy`  ⚠️ write

Set the IAM policy for the federation.

```bash
gcloud metastore federations set-iam-policy FEDERATION POLICY_FILE
gcloud metastore federations set-iam-policy my-federation policy.json
```

- `--location`: The location of the Dataproc Metastore service. If not specified, will use…

### `update`  ⚠️ write

Update a Dataproc Metastore federation.

```bash
gcloud metastore federations update FEDERATION
gcloud metastore federations update my-metastore-federation --location=us-central1 --update-backends=1=dpms:dpms1,2=dpms:projects/my-project/locations/us-central1/services/dpms2
```

- `--location`: The location of the Dataproc Metastore service. If not specified, will use…
- `--update-backends`: Comma-separated list of metastore backends specified as a list of…

Flags: `--async` (+5 more: `--help`)
