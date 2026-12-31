# `gcloud dataplex entry-groups`

Manage Dataplex Entry Groups. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to a Dataplex Entry Group.

```bash
gcloud dataplex entry-groups add-iam-policy-binding ENTRY_GROUP --member --role
gcloud dataplex entry-groups add-iam-policy-binding test-entry-group --project=test-project  --location=us-central1 --role=roles/dataplex.viewer --member=user:foo@gmail.com
```

- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--member`: The principal to add the binding for. Should be of the form…
- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…

### `create`  ⚠️ write

Create a Dataplex Entry Group.

```bash
gcloud dataplex entry-groups create ENTRY_GROUP
gcloud dataplex entry-groups create test-entry-group --location=us-central1 --project=test-project --description='test description' --display-name='test display name'
```

- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…
- `--description`: Description of the Entry Group.
- `--display-name`: Display name of the Entry Group.

Flags: `--async`, `--labels`, `--validate-only`

### `delete`  ⚠️ write

Delete a Dataplex Entry Group.

```bash
gcloud dataplex entry-groups delete ENTRY_GROUP
gcloud dataplex entry-groups delete test-entry-group --location=us-central1 --project=test-project
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…

Flags: `--async`, `--etag`

### `describe`

Describe a Dataplex Entry Group.

```bash
gcloud dataplex entry-groups describe ENTRY_GROUP
gcloud dataplex entry-groups describe test-entry-group --location=us-central1 --project=test-project
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…

### `get-iam-policy`

Retrieve a Dataplex Entry Group IAM policy.

```bash
gcloud dataplex entry-groups get-iam-policy ENTRY_GROUP
gcloud dataplex entry-groups get-iam-policy test-entry-group --project=test-project --location=us-central1
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List Dataplex Entry Groups.

```bash
gcloud dataplex entry-groups list
gcloud dataplex entry-groups list --location=us-central1 --project=test-dataplex
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding from a Dataplex Entry Group.

```bash
gcloud dataplex entry-groups remove-iam-policy-binding ENTRY_GROUP --member --role
gcloud dataplex entry-groups remove-iam-policy-binding test-entry-group --project=test-project --location=us-central1 --role=roles/dataplex.viewer --member=user:testuser@gmail.com
```

- `--role`: The role to remove the principal from.
- `--member`: The principal to remove the binding for. Should be of the form…
- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…

### `set-iam-policy`  ⚠️ write

Set an IAM policy binding for a Dataplex Entry Group as defined in a JSON or YAML file.

```bash
gcloud dataplex entry-groups set-iam-policy ENTRY_GROUP POLICY_FILE
gcloud dataplex entry-groups set-iam-policy test-entry-group --project=test-project --location=us-central1 policy.json
```

- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…

### `update`  ⚠️ write

Update a Dataplex Entry Group.

```bash
gcloud dataplex entry-groups update ENTRY_GROUP
gcloud dataplex entry-groups update test-entry-group --location=us-central1 --project=test-project --description='updated description'
```

- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…
- `--description`: Description of the Entry Group.

Flags: `--async`, `--display-name`, `--etag`, `--labels`, `--validate-only`
