# `gcloud dataplex data-products`

Manage Dataplex Data Product resources. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to a Dataplex data product resource.

```bash
gcloud dataplex data-products add-iam-policy-binding DATA_PRODUCT --member --role
gcloud dataplex data-products add-iam-policy-binding test-dp --location=us-central1                 --role=roles/dataplex.viewer --member=user:testuser@gmail.com
```

- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--member`: The principal to add the binding for. Should be of the form…
- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…

### `create`  ⚠️ write

Create a Dataplex data product resource.

```bash
gcloud dataplex data-products create DATA_PRODUCT --display-name --owner-emails
gcloud dataplex data-products create test-dp --location=us-central1 --display-name="test dp" --owner-emails="test@google.com"
```

- `--display-name`: Display name of the Dataplex data product.
- `--owner-emails`: Emails of the data product owners.
- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…

Flags: `--access-groups`, `--async`, `--description`, `--labels`

### `delete`  ⚠️ write

Delete a Dataplex Data Product resource.

```bash
gcloud dataplex data-products delete DATA_PRODUCT
gcloud dataplex data-products delete test-dp --location=us-central1
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…

Flags: `--async`, `--etag`

### `describe`

Describe a Dataplex Data Product resource.

```bash
gcloud dataplex data-products describe DATA_PRODUCT
gcloud dataplex data-products describe test-dp --project=test-project --location=us-central1
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…

### `get-iam-policy`

Get the IAM policy for a Dataplex data product.

```bash
gcloud dataplex data-products get-iam-policy DATA_PRODUCT
gcloud dataplex data-products get-iam-policy test-dp --location=us-central1
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List Dataplex Data Product resources.

```bash
gcloud dataplex data-products list
gcloud dataplex data-products list --project=test-project --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding from a Dataplex data product resource.

```bash
gcloud dataplex data-products remove-iam-policy-binding DATA_PRODUCT --member --role
gcloud dataplex data-products remove-iam-policy-binding test-dp --location=us-central1                 --role=roles/dataplex.viewer --member=user:testuser@gmail.com
```

- `--role`: The role to remove the principal from.
- `--member`: The principal to remove the binding for. Should be of the form…
- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…

### `set-iam-policy`  ⚠️ write

Set the IAM policy to a Dataplex data product as defined in a JSON or YAML file.

```bash
gcloud dataplex data-products set-iam-policy DATA_PRODUCT POLICY_FILE
gcloud dataplex data-products set-iam-policy test-dp policy.json --location=us-central1
```

- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…

### `update`  ⚠️ write

Update a Dataplex data product resource.

```bash
gcloud dataplex data-products update DATA_PRODUCT
gcloud dataplex data-products update test-dp --location=us-central1 --display-name="new dp name"
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…
- `--display-name`: New display name of the Dataplex data product.

Flags: `--access-groups`, `--async`, `--description`, `--owner-emails` (+3 more: `--help`)
