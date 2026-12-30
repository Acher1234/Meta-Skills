# `gcloud oracle-database goldengate-connection-assignments`

Manage Goldengate Connection Assignment resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a new GoldengateConnectionAssignment.

```bash
gcloud oracle-database goldengate-connection-assignments create GOLDENGATE_CONNECTION_ASSIGNMENT --properties-goldengate-connection --properties-goldengate-deployment
gcloud oracle-database goldengate-connection-assignments create my-assignment --location=us-east4 \
```

- `--properties-goldengate-connection`: ID of the goldengateConnection or fully qualified identifier for the…
- `--properties-goldengate-deployment`: ID of the goldengateDeployment or fully qualified identifier for the…
- `--location`: For resources [goldengate_connection_assignment,…

Flags: `--async`, `--display-name`, `--labels`, `--request-id`

### `delete`  ⚠️ write

Delete a GoldengateConnectionAssignment.

```bash
gcloud oracle-database goldengate-connection-assignments delete GOLDENGATE_CONNECTION_ASSIGNMENT
gcloud oracle-database goldengate-connection-assignments delete my-assignment --location=us-east4
```

- `--location`: The location id of the goldengateConnectionAssignment resource. To set the…

Flags: `--async`, `--request-id`

### `describe`

Get details of a GoldengateConnectionAssignment.

```bash
gcloud oracle-database goldengate-connection-assignments describe GOLDENGATE_CONNECTION_ASSIGNMENT
gcloud oracle-database goldengate-connection-assignments describe my-assignment --location=us-east4
```

- `--location`: The location id of the goldengateConnectionAssignment resource. To set the…

### `list`

List all GoldengateConnectionAssignments.

```bash
gcloud oracle-database goldengate-connection-assignments list --location
gcloud oracle-database goldengate-connection-assignments list --location=us-east4
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `test`  ⚠️ write

Test a GoldengateConnectionAssignment.

```bash
gcloud oracle-database goldengate-connection-assignments test GOLDENGATE_CONNECTION_ASSIGNMENT
gcloud oracle-database goldengate-connection-assignments test my-assignment --location=us-east4
```

- `--location`: The location id of the goldengateConnectionAssignment resource. To set the…

Flags: `--type`

### `update`  ⚠️ write

Update labels of a GoldengateConnectionAssignment.

```bash
gcloud oracle-database goldengate-connection-assignments update GOLDENGATE_CONNECTION_ASSIGNMENT
gcloud oracle-database goldengate-connection-assignments update my-assignment --location=us-east4 --update-labels=env=prod,team=oasis
gcloud oracle-database goldengate-connection-assignments update my-assignment --location=us-east4 --remove-labels=team
```

- `--location`: The location id of the goldengateConnectionAssignment resource. To set the…
- `--update-labels`: Update labels value or add key value pair. The labels or tags associated with…
- `--remove-labels`: Remove existing value from map labels. Sets `remove_labels` value. :::…

Flags: `--async`, `--labels`, `--request-id` (+1 more: `--help`)
