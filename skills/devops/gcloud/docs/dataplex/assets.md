# `gcloud dataplex assets`

Manage Dataplex Asset resources. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Adds IAM policy binding to a Dataplex asset resource.

```bash
gcloud dataplex assets add-iam-policy-binding ASSET --member --role
gcloud dataplex assets add-iam-policy-binding test-asset --location=us-central1 --lake=test-lake --zone=test-zone --role=roles/dataplex.viewer --member=user:foo@gmail.com
```

- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--member`: The principal to add the binding for. Should be of the form…
- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…
- `--zone`: The identifier of the Dataplex zone resource. To set the `zone` attribute: *…
- `--lake`: The identifier of the Dataplex lake resource. To set the `lake` attribute: *…

### `create`  ⚠️ write

Create a Dataplex asset resource.

```bash
gcloud dataplex assets create ASSET --resource-type
gcloud dataplex assets create test-asset --location=us-central --lake=test-lake --zone=test-zone --resource-type=STORAGE_BUCKET --resource-name=projects/test-project/buckets/test-bucket
gcloud dataplex assets create test-asset --location=us-central --lake=test-lake --zone=test-zone --resource-type=STORAGE_BUCKET --resource-name=projects/test-project/buckets/test-bucket --discovery-enabled --discovery-schedule="0 * * * *"
```

- `--resource-type`: Type. _RESOURCE_TYPE_ must be one of: *BIGQUERY_DATASET*::: BigQuery Dataset…
- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…
- `--zone`: The identifier of the Dataplex zone resource. To set the `zone` attribute: *…
- `--lake`: The identifier of the Dataplex lake resource. To set the `lake` attribute: *…
- `--resource-name`: "Relative name of the cloud resource that contains the data that is being…

Flags: `--async`, `--csv-delimiter`, `--csv-disable-type-inference`, `--csv-encoding`, `--csv-header-rows`, `--description`, `--discovery-enabled`, `--discovery-exclude-patterns`, `--discovery-include-patterns`, `--discovery-schedule`, `--display-name`, `--json-disable-type-inference`, `--json-encoding`, `--labels`, `--resource-read-access-mode`, `--validate-only`

### `delete`  ⚠️ write

Delete a Dataplex asset resource.

```bash
gcloud dataplex assets delete ASSET
gcloud dataplex assets delete test-asset --location=us-central1 --lake=test-lake --zone=test-zone
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…
- `--zone`: Identifier of the Dataplex zone resource. To set the `zone` attribute: *…
- `--lake`: Identifier of the Dataplex lake resource. To set the `lake` attribute: *…

Flags: `--async`

### `describe`

Describe a Dataplex asset resource.

```bash
gcloud dataplex assets describe ASSET
gcloud dataplex assets describe test-asset --location=us-central1 --lake=test-lake --zone=test-zone
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…
- `--zone`: Identifier of the Dataplex zone resource. To set the `zone` attribute: *…
- `--lake`: Identifier of the Dataplex lake resource. To set the `lake` attribute: *…

### `get-iam-policy`

Get the IAM policy for a Dataplex asset resource.

```bash
gcloud dataplex assets get-iam-policy ASSET
gcloud dataplex assets get-iam-policy test-asset --location=us-central1 --lake=test-lake --zone=test-zone
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…
- `--zone`: Identifier of the Dataplex zone resource. To set the `zone` attribute: *…
- `--lake`: Identifier of the Dataplex lake resource. To set the `lake` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List Dataplex asset resources.

```bash
gcloud dataplex assets list --zone
gcloud dataplex assets list --location=us-central1 --lake=test-lake --zone=test-zone
```

- `--zone`: ID of the zone or fully qualified identifier for the zone. To set the `zone`…
- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…
- `--lake`: Identifier of the Dataplex lake resource. To set the `lake` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding from a Dataplex asset resource.

```bash
gcloud dataplex assets remove-iam-policy-binding ASSET --member --role
gcloud dataplex assets remove-iam-policy-binding test-asset --location=us-central1 --lake=test-lake --zone=test-zone --role=roles/dataplex.viewer --member=user:foo@gmail.com
```

- `--role`: The role to remove the principal from.
- `--member`: The principal to remove the binding for. Should be of the form…
- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…
- `--zone`: The identifier of the Dataplex zone resource. To set the `zone` attribute: *…
- `--lake`: The identifier of the Dataplex lake resource. To set the `lake` attribute: *…

### `set-iam-policy`  ⚠️ write

Set the IAM policy to a Dataplex asset as defined in a JSON or YAML file.

```bash
gcloud dataplex assets set-iam-policy ASSET POLICY_FILE
gcloud dataplex assets set-iam-policy test-asset --location=us-central1 --lake=test-lake --zone=test-zone policy.json
```

- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…
- `--zone`: The identifier of the Dataplex zone resource. To set the `zone` attribute: *…
- `--lake`: The identifier of the Dataplex lake resource. To set the `lake` attribute: *…

### `update`  ⚠️ write

Update a Dataplex asset resource.

```bash
gcloud dataplex assets update ASSET
gcloud dataplex assets update test-asset --location=us-central1 --lake=test-lake --zone=test-zone --display-name="first-dataplex-asset" --discovery-include-patterns=abc,def
```

- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…
- `--zone`: The identifier of the Dataplex zone resource. To set the `zone` attribute: *…
- `--lake`: The identifier of the Dataplex lake resource. To set the `lake` attribute: *…
- `--display-name`: Display Name
- `--discovery-include-patterns`: The list of patterns to apply for selecting data to include during discovery…

Flags: `--async`, `--csv-delimiter`, `--csv-disable-type-inference`, `--csv-encoding`, `--csv-header-rows`, `--description`, `--discovery-enabled`, `--discovery-exclude-patterns`, `--discovery-schedule`, `--json-disable-type-inference`, `--json-encoding`, `--labels`, `--resource-read-access-mode`, `--validate-only`
