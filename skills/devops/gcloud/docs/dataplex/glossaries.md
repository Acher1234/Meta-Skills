# `gcloud dataplex glossaries`

Manage Dataplex glossaries. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to a Dataplex Glossary.

```bash
gcloud dataplex glossaries add-iam-policy-binding GLOSSARY --member --role
gcloud dataplex glossaries add-iam-policy-binding test-glossary --project=test-project  --location=us-central1 --role=roles/dataplex.viewer --member=user:test-user@gmail.com
```

- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--member`: The principal to add the binding for. Should be of the form…
- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…

### `create`  ⚠️ write

Create a Dataplex Glossary resource.

```bash
gcloud dataplex glossaries create GLOSSARY
gcloud dataplex glossaries create test-glossary --location=us-central1 --project=test-dataplex --description='test description' --display-name='displayName'
```

- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…
- `--description`: Description of the Glossary.
- `--display-name`: Display Name of the Glossary.

Flags: `--async`, `--labels`, `--validate-only`

### `delete`  ⚠️ write

Delete a Dataplex Glossary.

```bash
gcloud dataplex glossaries delete GLOSSARY
gcloud dataplex glossaries delete test-glossary --location=us-central1 --project=test-dataplex
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…

Flags: `--async`, `--etag`

### `describe`

Describe a Glossary.

```bash
gcloud dataplex glossaries describe GLOSSARY
gcloud dataplex glossaries describe test-glossary --location=us-central1 --project=test-project
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…

### `get-iam-policy`

Retrieve a Dataplex Glossary IAM policy.

```bash
gcloud dataplex glossaries get-iam-policy GLOSSARY
gcloud dataplex glossaries get-iam-policy test-glossary --project=test-project --location=us-central1
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List Glossaries.

```bash
gcloud dataplex glossaries list
gcloud dataplex glossaries list --location=us-central1 --project=test-dataplex
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Removes IAM policy binding from a Dataplex Glossary.

```bash
gcloud dataplex glossaries remove-iam-policy-binding GLOSSARY --member --role
gcloud dataplex glossaries remove-iam-policy-binding test-glossary --project=test-project --location=us-central1 --role=roles/dataplex.viewer --member=user:test-user@gmail.com
```

- `--role`: The role to remove the principal from.
- `--member`: The principal to remove the binding for. Should be of the form…
- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…

### `set-iam-policy`  ⚠️ write

Set an IAM policy binding for a Dataplex Glossary as defined in a JSON or YAML file.

```bash
gcloud dataplex glossaries set-iam-policy GLOSSARY POLICY_FILE
gcloud dataplex glossaries set-iam-policy test-glossary --project=test-project --location=us-central1 policy.json
```

- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…

### `update`  ⚠️ write

Updates a Dataplex Glossary.

```bash
gcloud dataplex glossaries update GLOSSARY
gcloud dataplex glossaries update test-glossary --location=us-central1 --project test-dataplex --description='updated description'
```

- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…
- `--description`: Description of the Glossary.

Flags: `--async`, `--display-name`, `--etag`, `--labels`, `--validate-only`
