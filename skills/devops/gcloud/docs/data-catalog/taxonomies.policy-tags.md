# `gcloud data-catalog taxonomies policy-tags`

Manage policy tags in Data Catalog. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add an IAM policy binding to a Data Catalog policy tag.

```bash
gcloud data-catalog taxonomies policy-tags add-iam-policy-binding POLICY_TAG --member --role
gcloud data-catalog taxonomies policy-tags add-iam-policy-binding POLICY_TAG --location='LOCATION' --taxonomy='TAXONOMY' --member='user:test-user@gmail.com' --role='roles/editor'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--location`: Location of the policy tag. To set the `location` attribute: * provide the…
- `--taxonomy`: Taxonomy of the policy tag. To set the `taxonomy` attribute: * provide the…

### `describe`

Describe a Policy Tag Manager Policy tag.

```bash
gcloud data-catalog taxonomies policy-tags describe POLICY_TAG
gcloud data-catalog taxonomies policy-tags describe POLICY_TAG --taxonomy='TAXONOMY' --location='LOCATION'
```

- `--location`: Location of the policy tag. To set the `location` attribute: * provide the…
- `--taxonomy`: Taxonomy of the policy tag. To set the `taxonomy` attribute: * provide the…

### `get-iam-policy`

Get the IAM policy for a Data Catalog Policy Tag.

```bash
gcloud data-catalog taxonomies policy-tags get-iam-policy POLICY_TAG
gcloud data-catalog taxonomies policy-tags get-iam-policy POLICY_TAG --taxonomy='TAXONOMY' --location='LOCATION'
```

- `--location`: Location of the policy tag. To set the `location` attribute: * provide the…
- `--taxonomy`: Taxonomy of the policy tag. To set the `taxonomy` attribute: * provide the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List Cloud Policy Tag Manager policy tags.

```bash
gcloud data-catalog taxonomies policy-tags list --taxonomy
gcloud data-catalog taxonomies policy-tags list --taxonomy='TAXONOMY' --location='LOCATION'
```

- `--taxonomy`: ID of the taxonomy or fully qualified identifier for the taxonomy. To set the…
- `--location`: Location of the taxonomy. To set the `location` attribute: * provide the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove an IAM policy binding from a Data Catalog policy tag.

```bash
gcloud data-catalog taxonomies policy-tags remove-iam-policy-binding POLICY_TAG --member --role
gcloud data-catalog taxonomies policy-tags remove-iam-policy-binding POLICY_TAG --location='LOCATION' --taxonomy='TAXONOMY' --member='user:test-user@gmail.com' --role='roles/editor'
gcloud data-catalog taxonomies policy-tags remove-iam-policy-binding POLICY_TAG --location='LOCATION' --taxonomy='TAXONOMY' --member='allAuthenticatedUsers' --role='roles/editor'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--location`: Location of the policy tag. To set the `location` attribute: * provide the…
- `--taxonomy`: Taxonomy of the policy tag. To set the `taxonomy` attribute: * provide the…

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a Data Catalog Policy Tag.

```bash
gcloud data-catalog taxonomies policy-tags set-iam-policy POLICY_TAG POLICY_FILE
gcloud data-catalog taxonomies policy-tags set-iam-policy POLICY_TAG --location=LOCATION --taxonomy=TAXONOMY policy.json
```

- `--location`: Location of the policy tag. To set the `location` attribute: * provide the…
- `--taxonomy`: Taxonomy of the policy tag. To set the `taxonomy` attribute: * provide the…
