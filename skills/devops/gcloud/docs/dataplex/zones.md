# `gcloud dataplex zones`

Manage Dataplex Zone resources. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to a Dataplex zone resource.

```bash
gcloud dataplex zones add-iam-policy-binding ZONE --member --role
gcloud dataplex zones add-iam-policy-binding test-zone --location=us-central1 --lake=test-lake --role=roles/dataplex.viewer --member=user:foo@gmail.com
```

- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--member`: The principal to add the binding for. Should be of the form…
- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…
- `--lake`: The identifier of the Dataplex lake resource. To set the `lake` attribute: *…

### `create`  ⚠️ write

Create a zone.

```bash
gcloud dataplex zones create ZONE --resource-location-type --type
gcloud dataplex zones create test-zone --location=us-central --lake=test-lake --resource-location-type=SINGLE_REGION --type=RAW
gcloud dataplex zones create test-zone --location=us-central --lake=test-lake --resource-location-type=SINGLE_REGION --type=RAW --discovery-enabled --discovery-schedule="0 * * * *"
```

- `--resource-location-type`: Location type of the resources attached to a zone. _RESOURCE_LOCATION_TYPE_…
- `--type`: Type. _TYPE_ must be one of: *CURATED*::: A zone that contains data that is…
- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…
- `--lake`: The identifier of the Dataplex lake resource. To set the `lake` attribute: *…
- `--discovery-enabled`: Whether discovery is enabled. Use `--discovery-enabled` to enable and…

Flags: `--async`, `--csv-delimiter`, `--csv-disable-type-inference`, `--csv-encoding`, `--csv-header-rows`, `--description`, `--discovery-exclude-patterns`, `--discovery-include-patterns`, `--discovery-schedule`, `--display-name`, `--json-disable-type-inference`, `--json-encoding`, `--labels`, `--validate-only`

### `delete`  ⚠️ write

Delete a Dataplex zone resource.

```bash
gcloud dataplex zones delete ZONE
gcloud dataplex zones delete test-lake --location=us-central1 --lake=test-lake
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…
- `--lake`: Identifier of the Dataplex lake resource. To set the `lake` attribute: *…

Flags: `--async`

### `describe`

Describe a Dataplex zone resource.

```bash
gcloud dataplex zones describe ZONE
gcloud dataplex zones describe test-zone --location=us-central1 --lake=test-lake
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…
- `--lake`: Identifier of the Dataplex lake resource. To set the `lake` attribute: *…

### `get-iam-policy`

Get the IAM policy for a Dataplex zone resource.

```bash
gcloud dataplex zones get-iam-policy ZONE
gcloud dataplex zones get-iam-policy test-zone --location=us-central1 --lake=test-lake
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…
- `--lake`: Identifier of the Dataplex lake resource. To set the `lake` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List Dataplex zone resources under a lake.

```bash
gcloud dataplex zones list --lake
gcloud dataplex zones list --location=us-central1 --lake=test-lake
```

- `--lake`: ID of the lake or fully qualified identifier for the lake. To set the `lake`…
- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding from a Dataplex zone resource.

```bash
gcloud dataplex zones remove-iam-policy-binding ZONE --member --role
gcloud dataplex zones remove-iam-policy-binding test-zone --location=us-central1 --lake=test-lake --role=roles/dataplex.viewer --member=user:foo@gmail.com
```

- `--role`: The role to remove the principal from.
- `--member`: The principal to remove the binding for. Should be of the form…
- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…
- `--lake`: The identifier of the Dataplex lake resource. To set the `lake` attribute: *…

### `set-iam-policy`  ⚠️ write

Set the IAM policy to a Dataplex zone as defined in a JSON or YAML file.

```bash
gcloud dataplex zones set-iam-policy ZONE POLICY_FILE
gcloud dataplex zones set-iam-policy test-zone --location=us-central1 --lake=test-lake policy.json
```

- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…
- `--lake`: The identifier of the Dataplex lake resource. To set the `lake` attribute: *…

### `update`  ⚠️ write

Update a Dataplex zone resource.

```bash
gcloud dataplex zones update ZONE
gcloud dataplex zones update test-zone --location=us-central1 --lake=test-lake --display-name="first-dataplex-zone" --discovery-include-patterns=abc,def
```

- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…
- `--lake`: The identifier of the Dataplex lake resource. To set the `lake` attribute: *…
- `--display-name`: Display Name
- `--discovery-include-patterns`: The list of patterns to apply for selecting data to include during discovery…

Flags: `--async`, `--csv-delimiter`, `--csv-disable-type-inference`, `--csv-encoding`, `--csv-header-rows`, `--description`, `--discovery-enabled`, `--discovery-exclude-patterns`, `--discovery-schedule`, `--json-disable-type-inference`, `--json-encoding`, `--labels`, `--validate-only`
