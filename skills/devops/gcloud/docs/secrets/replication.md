# `gcloud secrets replication`

Manage secret replication. Back to [index](index.md).

### `get`

Describe a secret's replication.

```bash
gcloud secrets replication get SECRET
```

### `set`  ⚠️ write

Set a secret's replication.

```bash
gcloud secrets replication set SECRET --replication-policy-file
```

- `--replication-policy-file`: JSON or YAML file to use to read the replication policy. The file must conform…

### `update`  ⚠️ write

Update a secret replica's metadata.

```bash
gcloud secrets replication update SECRET
```

- `--location`: Location of replica to update. For secrets with automatic replication…

Flags: `--set-kms-key` (+1 more: `--help`)
