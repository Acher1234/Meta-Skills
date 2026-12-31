# `gcloud dataplex aspect-types`

Manage Dataplex Aspect Types. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to a Dataplex Aspect Type.

```bash
gcloud dataplex aspect-types add-iam-policy-binding ASPECT_TYPE --member --role
gcloud dataplex aspect-types add-iam-policy-binding test-aspect-type --project=test-project  --location=us-central1 --role=roles/dataplex.viewer --member=user:foo@gmail.com
```

- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--member`: The principal to add the binding for. Should be of the form…
- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…

### `create`  ⚠️ write

Create a Dataplex Aspect Type.

```bash
gcloud dataplex aspect-types create ASPECT_TYPE --metadata-template-file-name
gcloud dataplex aspect-types create test-aspect-type --location=us-central1 --project=test-project --description='test description'
```

- `--metadata-template-file-name`: The name of the JSON or YAML file to define Metadata Template.
- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…
- `--description`: Description of the Aspect Type.

Flags: `--async`, `--data-classification`, `--display-name`, `--labels`, `--validate-only`

### `delete`  ⚠️ write

Delete a Dataplex Aspect Type.

```bash
gcloud dataplex aspect-types delete ASPECT_TYPE
gcloud dataplex aspect-types delete test-aspect-type --location=us-central1 --project=test-project
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…

Flags: `--async`, `--etag`

### `describe`

Describe a Dataplex Aspect Type.

```bash
gcloud dataplex aspect-types describe ASPECT_TYPE
gcloud dataplex aspect-types describe test-aspect-type --location=us-central1 --project=test-project
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…

### `get-iam-policy`

Retrieve a Dataplex Aspect Type IAM policy.

```bash
gcloud dataplex aspect-types get-iam-policy ASPECT_TYPE
gcloud dataplex aspect-types get-iam-policy test-aspect-type --project=test-project --location=us-central1
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List Dataplex Aspect Types.

```bash
gcloud dataplex aspect-types list
gcloud dataplex aspect-types list --location=us-central1 --project=test-dataplex
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding from a Dataplex Aspect Type.

```bash
gcloud dataplex aspect-types remove-iam-policy-binding ASPECT_TYPE --member --role
gcloud dataplex aspect-types remove-iam-policy-binding test-aspect-type --project=test-project --location=us-central1 --role=roles/dataplex.viewer --member=user:testuser@gmail.com
```

- `--role`: The role to remove the principal from.
- `--member`: The principal to remove the binding for. Should be of the form…
- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…

### `set-iam-policy`  ⚠️ write

Set an IAM policy binding for a Dataplex Aspect Type as defined in a JSON or YAML file.

```bash
gcloud dataplex aspect-types set-iam-policy ASPECT_TYPE POLICY_FILE
gcloud dataplex aspect-types set-iam-policy test-aspect-type --project=test-project --location=us-central1 policy.json
```

- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…

### `update`  ⚠️ write

Update a Dataplex Aspect Type.

```bash
gcloud dataplex aspect-types update ASPECT_TYPE
gcloud dataplex aspect-types update test-aspect-type --location=us-central1 --project=test-project --description='updated description'
```

- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…
- `--description`: Description of the Aspect Type.

Flags: `--async`, `--display-name`, `--etag`, `--labels`, `--metadata-template-file-name`, `--validate-only`
