# `gcloud bigtable schema-bundles`

Manage Bigtable schema bundles. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add an IAM policy binding to a Bigtable schema bundle.

```bash
gcloud bigtable schema-bundles add-iam-policy-binding SCHEMA_BUNDLE --member --role
gcloud bigtable schema-bundles add-iam-policy-binding my-schema-bundle --instance=`my-instance` --table=`my-table` --member=`user:222larabrown@gmail.com` --role=`roles/editor`
gcloud bigtable schema-bundles add-iam-policy-binding my-schema-bundle --instance=`my-instance` --table=`my-table` --member=`user:222larabrown@gmail.com` --role=`roles/bigtable.admin` --condition=`expression=request.time < timestamp("2021-01-01T00:00:00Z"),title=expires_end_of_2020,description=Expires at midnight on 2020-12-31`
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--instance`: Name of the Bigtable instance. To set the `instance` attribute: * provide the…
- `--table`: Name of the Bigtable table. To set the `table` attribute: * provide the…
- `--condition`: A condition to include in the binding. When the condition is explicitly…

Flags: `--condition-from-file`

### `create`  ⚠️ write

Create a new Bigtable schema bundle.

```bash
gcloud bigtable schema-bundles create SCHEMA_BUNDLE (--avro-schema-path \| --proto-descriptors-file)
gcloud bigtable schema-bundles create my-schema-bundle --instance=test-instance --table=test-table --proto-descriptors-file=my-descriptor-file.pb
gcloud bigtable schema-bundles create my-schema-bundle --instance=test-instance --table=test-table --avro-schema-path=my-schema-file.avsc
```

- `--proto-descriptors-file`: Path of a file that contains a protobuf-serialized…
- `--avro-schema-path`: Path to a JSON-formatted Avro schema file (`.avsc` or `.json`), or to a…
- `--instance`: Name of the Bigtable instance. To set the `instance` attribute: * provide the…
- `--table`: Name of the Bigtable table. To set the `table` attribute: * provide the…

Flags: `--async`

### `delete`  ⚠️ write

Delete a Bigtable schema bundle.

```bash
gcloud bigtable schema-bundles delete SCHEMA_BUNDLE
gcloud bigtable schema-bundles delete my-schema-bundle --instance=test-instance --table=test-table
```

- `--instance`: Name of the Bigtable instance. To set the `instance` attribute: * provide the…
- `--table`: Name of the Bigtable table. To set the `table` attribute: * provide the…

### `describe`

Describe a Bigtable schema bundle.

```bash
gcloud bigtable schema-bundles describe SCHEMA_BUNDLE
gcloud bigtable schema-bundles describe my-schema-bundle --instance=test-instance --table=test-table
```

- `--instance`: Name of the Bigtable instance. To set the `instance` attribute: * provide the…
- `--table`: Name of the Bigtable table. To set the `table` attribute: * provide the…

### `get-iam-policy`

Get an IAM policy on a Bigtable schema bundle.

```bash
gcloud bigtable schema-bundles get-iam-policy SCHEMA_BUNDLE
gcloud bigtable schema-bundles get-iam-policy my-schema-bundle --instance=`my-instance` --table=`my-table`
```

- `--instance`: Name of the Bigtable instance. To set the `instance` attribute: * provide the…
- `--table`: Name of the Bigtable table. To set the `table` attribute: * provide the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List all schema bundles of a Bigtable table.

```bash
gcloud bigtable schema-bundles list --table
gcloud bigtable schema-bundles list --instance=my-instance --table=my-table
gcloud bigtable schema-bundles list --instance=my-instance --table=my-table --filter="name=( `NAME` ... )"
```

- `--table`: ID of the table or fully qualified identifier for the table. To set the…
- `--instance`: Name of the Bigtable instance. To set the `instance` attribute: * provide the…
- `--filter`: Apply a Boolean filter _EXPRESSION_ to each resource item to be listed. If the…

Flags: `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove an IAM policy binding from a Bigtable schema bundle.

```bash
gcloud bigtable schema-bundles remove-iam-policy-binding SCHEMA_BUNDLE --member --role
gcloud bigtable schema-bundles remove-iam-policy-binding my-schema-bundle --instance=`my-instance` --table=`my-table` --member=`user:222larabrown@gmail.com` --role=`roles/editor`
gcloud bigtable schema-bundles remove-iam-policy-binding my-schema-bundle --instance=`my-instance` --table=`my-table` --member=`user:222larabrown@gmail.com` --role=`roles/bigtable.admin` --condition=`expression=request.time < timestamp("2021-01-01T00:00:00Z"),title=expires_end_of_2020,description=Expires at midnight on 2020-12-31`
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--instance`: Name of the Bigtable instance. To set the `instance` attribute: * provide the…
- `--table`: Name of the Bigtable table. To set the `table` attribute: * provide the…
- `--condition`: The condition of the binding that you want to remove. When the condition is…

Flags: `--all`, `--condition-from-file`

### `set-iam-policy`  ⚠️ write

Set an IAM policy on a Bigtable schema bundle.

```bash
gcloud bigtable schema-bundles set-iam-policy SCHEMA_BUNDLE POLICY_FILE
gcloud bigtable schema-bundles set-iam-policy my-schema-bundle --instance=`my-instance` --table=`my-table` my-policy
```

- `--instance`: Name of the Bigtable instance. To set the `instance` attribute: * provide the…
- `--table`: Name of the Bigtable table. To set the `table` attribute: * provide the…

### `update`  ⚠️ write

Update an existing Bigtable schema bundle.

```bash
gcloud bigtable schema-bundles update SCHEMA_BUNDLE (--avro-schema-path \| --proto-descriptors-file)
gcloud bigtable schema-bundles update my-schema-bundle --instance=my-instance --table=my-table --proto-descriptors-file=my-descriptor-file.pb
gcloud bigtable schema-bundles update my-schema-bundle --instance=my-instance --table=my-table --avro-schema-path=my-schema-file.avsc
```

- `--proto-descriptors-file`: Path of a file that contains a protobuf-serialized…
- `--avro-schema-path`: Path to a JSON-formatted Avro schema file (`.avsc` or `.json`), or to a…
- `--instance`: Name of the Bigtable instance. To set the `instance` attribute: * provide the…
- `--table`: Name of the Bigtable table. To set the `table` attribute: * provide the…

Flags: `--async`, `--ignore-warnings`
