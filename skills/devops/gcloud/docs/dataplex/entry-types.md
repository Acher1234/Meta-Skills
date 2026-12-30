# `gcloud dataplex entry-types`

Manage Dataplex Entry Types. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to a Dataplex Entry Type.

```bash
gcloud dataplex entry-types add-iam-policy-binding ENTRY_TYPE --member --role
gcloud dataplex entry-types add-iam-policy-binding test-entry-type --project=test-project  --location=us-central1 --role=roles/dataplex.viewer --member=user:foo@gmail.com
```

- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--member`: The principal to add the binding for. Should be of the form…
- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…

### `create`  ⚠️ write

Create a Dataplex Entry Type.

```bash
gcloud dataplex entry-types create ENTRY_TYPE
gcloud dataplex entry-types create test-entry-type --location=us-central1 --project=test-project --description='test description'
```

- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…
- `--description`: Description of the Entry Type.

Flags: `--async`, `--display-name`, `--labels`, `--platform`, `--required-aspects`, `--system`, `--type-aliases`, `--validate-only`

### `delete`  ⚠️ write

Delete a Dataplex Entry Type.

```bash
gcloud dataplex entry-types delete ENTRY_TYPE
gcloud dataplex entry-types delete test-entry-type --location=us-central1 --project=test-project
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…

Flags: `--async`, `--etag`

### `describe`

Describe a Dataplex Entry Type.

```bash
gcloud dataplex entry-types describe ENTRY_TYPE
gcloud dataplex entry-types describe test-entry-type --location=us-central1 --project=test-project
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…

### `get-iam-policy`

Retrieve a Dataplex Entry Type IAM policy.

```bash
gcloud dataplex entry-types get-iam-policy ENTRY_TYPE
gcloud dataplex entry-types get-iam-policy test-entry-type --project=test-project --location=us-central1
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List Dataplex Entry Types.

```bash
gcloud dataplex entry-types list
gcloud dataplex entry-types list --location=us-central1 --project=test-dataplex
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding from a Dataplex Entry Type.

```bash
gcloud dataplex entry-types remove-iam-policy-binding ENTRY_TYPE --member --role
gcloud dataplex entry-types remove-iam-policy-binding test-entry-type --project=test-project --location=us-central1 --role=roles/dataplex.viewer --member=user:testuser@gmail.com
```

- `--role`: The role to remove the principal from.
- `--member`: The principal to remove the binding for. Should be of the form…
- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…

### `set-iam-policy`  ⚠️ write

Set an IAM policy binding for a Dataplex Entry Type as defined in a JSON or YAML file.

```bash
gcloud dataplex entry-types set-iam-policy ENTRY_TYPE POLICY_FILE
gcloud dataplex entry-types set-iam-policy test-entry-type --project=test-project --location=us-central1 policy.json
```

- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…

### `update`  ⚠️ write

Update a Dataplex Entry Type.

```bash
gcloud dataplex entry-types update ENTRY_TYPE
gcloud dataplex entry-types update test-entry-type --location=us-central1 --project=test-project --description='updated description'
```

- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…
- `--description`: Description of the Entry Type.

Flags: `--async`, `--display-name`, `--etag`, `--labels`, `--platform`, `--required-aspects`, `--system`, `--type-aliases`, `--validate-only`
