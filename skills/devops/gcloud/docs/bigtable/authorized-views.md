# `gcloud bigtable authorized-views`

Manage Cloud Bigtable Authorized Views. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add an IAM policy binding to a Cloud Bigtable authorized view.

```bash
gcloud bigtable authorized-views add-iam-policy-binding AUTHORIZED_VIEW --member --role
gcloud bigtable authorized-views add-iam-policy-binding my-authorized-view --instance=`my-instance` --table=`my-table` --member=`user:test-user@gmail.com` --role=`roles/editor`
gcloud bigtable authorized-views add-iam-policy-binding my-authorized-view --instance=`my-instance` --table=`my-table` --member=`user:test-user@gmail.com` --role=`roles/bigtable.admin` --condition=`expression=request.time < timestamp("2021-01-01T00:00:00Z"),title=expires_end_of_2020,description=Expires at midnight on 2020-12-31`
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--instance`: Name of the Bigtable instance. To set the `instance` attribute: * provide the…
- `--table`: Name of the Bigtable table. To set the `table` attribute: * provide the…
- `--condition`: A condition to include in the binding. When the condition is explicitly…

Flags: `--condition-from-file`

### `create`  ⚠️ write

Create a new Cloud Bigtable authorized view.

```bash
gcloud bigtable authorized-views create AUTHORIZED_VIEW
gcloud bigtable authorized-views create my-authorized-view --instance=test-instance --table=test-table --definition-file=authorized_view.json
gcloud bigtable authorized-views create my-authorized-view --instance=test-instance --table=test-table --definition-file=authorized_view_pre_encoded.json --pre-encoded
```

- `--instance`: Name of the Bigtable instance. To set the `instance` attribute: * provide the…
- `--table`: Name of the Bigtable table. To set the `table` attribute: * provide the…
- `--definition-file`: Path to a JSON or YAML file containing a valid authorized view protobuf. The…
- `--pre-encoded`: By default, Base64 encoding is applied to all binary fields ("rowPrefixes",…

Flags: `--async`

### `delete`  ⚠️ write

Delete a Cloud Bigtable authorized view.

```bash
gcloud bigtable authorized-views delete AUTHORIZED_VIEW
gcloud bigtable authorized-views delete my-authorized-view --instance=test-instance --table=test-table
```

- `--instance`: Name of the Bigtable instance. To set the `instance` attribute: * provide the…
- `--table`: Name of the Bigtable table. To set the `table` attribute: * provide the…

### `describe`

Describe a Cloud Bigtable authorized view.

```bash
gcloud bigtable authorized-views describe AUTHORIZED_VIEW
gcloud bigtable authorized-views describe my-authorized-view --instance=test-instance --table=test-table
```

- `--instance`: Name of the Bigtable instance. To set the `instance` attribute: * provide the…
- `--table`: Name of the Bigtable table. To set the `table` attribute: * provide the…

### `get-iam-policy`

Get an IAM policy on a Cloud Bigtable authorized view.

```bash
gcloud bigtable authorized-views get-iam-policy AUTHORIZED_VIEW
gcloud bigtable authorized-views get-iam-policy my-authorized-view --instance=`my-instance` --table=`my-table`
```

- `--instance`: Name of the Bigtable instance. To set the `instance` attribute: * provide the…
- `--table`: Name of the Bigtable table. To set the `table` attribute: * provide the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List all authorized views of a Cloud Bigtable table.

```bash
gcloud bigtable authorized-views list --table
gcloud bigtable authorized-views list --instance=test-instance --table=test-table
```

- `--table`: ID of the table or fully qualified identifier for the table. To set the…
- `--instance`: Name of the Bigtable instance. To set the `instance` attribute: * provide the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove an IAM policy binding from a Cloud Bigtable authorized view.

```bash
gcloud bigtable authorized-views remove-iam-policy-binding AUTHORIZED_VIEW --member --role
gcloud bigtable authorized-views remove-iam-policy-binding my-authorized-view --instance=`my-instance` --table=`my-table` --member=`user:test-user@gmail.com` --role=`roles/editor`
gcloud bigtable authorized-views remove-iam-policy-binding my-authorized-view --instance=`my-instance` --table=`my-table` --member=`user:test-user@gmail.com` --role=`roles/bigtable.admin` --condition=`expression=request.time < timestamp("2021-01-01T00:00:00Z"),title=expires_end_of_2020,description=Expires at midnight on 2020-12-31`
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--instance`: Name of the Bigtable instance. To set the `instance` attribute: * provide the…
- `--table`: Name of the Bigtable table. To set the `table` attribute: * provide the…
- `--condition`: The condition of the binding that you want to remove. When the condition is…

Flags: `--all`, `--condition-from-file`

### `set-iam-policy`  ⚠️ write

Set an IAM policy on a Cloud Bigtable authorized view.

```bash
gcloud bigtable authorized-views set-iam-policy AUTHORIZED_VIEW POLICY_FILE
gcloud bigtable authorized-views set-iam-policy my-authorized-view --instance=`my-instance` --table=`my-table` my-policy
```

- `--instance`: Name of the Bigtable instance. To set the `instance` attribute: * provide the…
- `--table`: Name of the Bigtable table. To set the `table` attribute: * provide the…

### `update`  ⚠️ write

Update an existing Cloud Bigtable authorized view.

```bash
gcloud bigtable authorized-views update AUTHORIZED_VIEW
gcloud bigtable authorized-views update my-authorized-view --instance=test-instance --table=test-table --definition-file=authorized_view.json
gcloud bigtable authorized-views update my-authorized-view --instance=test-instance --table=test-table --definition-file=authorized_view_pre_encoded.json --pre-encoded
```

- `--instance`: Name of the Bigtable instance. To set the `instance` attribute: * provide the…
- `--table`: Name of the Bigtable table. To set the `table` attribute: * provide the…
- `--definition-file`: Path to a JSON or YAML file containing a valid authorized view protobuf. The…
- `--pre-encoded`: By default, Base64 encoding is applied to all binary fields ("rowPrefixes",…

Flags: `--async`, `--ignore-warnings`, `--interactive`
