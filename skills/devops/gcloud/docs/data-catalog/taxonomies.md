# `gcloud data-catalog taxonomies`

Manage taxonomies in Data Catalog. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add an IAM policy binding to a Policy Tag Taxonomy.

```bash
gcloud data-catalog taxonomies add-iam-policy-binding TAXONOMY --member --role
gcloud data-catalog taxonomies add-iam-policy-binding TAXONOMY --location='LOCATION' --member='user:test-user@gmail.com' --role='roles/editor'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--location`: Location of the taxonomy. To set the `location` attribute: * provide the…

### `describe`

Describe a Policy Tag Taxonomy.

```bash
gcloud data-catalog taxonomies describe TAXONOMY
gcloud data-catalog taxonomies describe TAXONOMY --location='LOCATION'
```

- `--location`: Location of the taxonomy. To set the `location` attribute: * provide the…

### `export`

Export a list of taxonomies from a certain project.

```bash
gcloud data-catalog taxonomies export TAXONOMIES --location
gcloud data-catalog taxonomies export "TAXONOMY1,TAXONOMY2" --location=LOCATION
gcloud data-catalog taxonomies export "TAXONOMY1,TAXONOMY2" --location=LOCATION > /path/file.yaml
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

### `get-iam-policy`

Get the IAM policy for a Policy Tag Taxonomy.

```bash
gcloud data-catalog taxonomies get-iam-policy TAXONOMY
gcloud data-catalog taxonomies get-iam-policy TAXONOMY --location='LOCATION'
```

- `--location`: Location of the taxonomy. To set the `location` attribute: * provide the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `import`  ⚠️ write

Export a file with serialized taxonomies to a certain project.

```bash
gcloud data-catalog taxonomies import TAXONOMIES --location
gcloud data-catalog taxonomies import "/tmp/taxonomies.json" --location="LOCATION"
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

### `list`

List Cloud Policy Tag Taxonomies.

```bash
gcloud data-catalog taxonomies list --location
gcloud data-catalog taxonomies list --location='LOCATION'
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove an IAM policy binding from a policy tag taxonomy.

```bash
gcloud data-catalog taxonomies remove-iam-policy-binding TAXONOMY --member --role
gcloud data-catalog taxonomies remove-iam-policy-binding TAXONOMY --location='LOCATION' --member='user:test-user@gmail.com' --role='roles/editor'
gcloud data-catalog taxonomies remove-iam-policy-binding TAXONOMY --location='LOCATION' --member='allAuthenticatedUsers' --role='roles/editor'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--location`: Location of the taxonomy. To set the `location` attribute: * provide the…

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a Policy Tag taxonomy.

```bash
gcloud data-catalog taxonomies set-iam-policy TAXONOMY POLICY_FILE
gcloud data-catalog taxonomies set-iam-policy TAXONOMY --location='LOCATION' policy.json
```

- `--location`: Location of the taxonomy. To set the `location` attribute: * provide the…
