# `gcloud dataplex lakes`

Manage Dataplex Lake resources. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to a Dataplex lake resource.

```bash
gcloud dataplex lakes add-iam-policy-binding LAKE --member --role
gcloud dataplex lakes add-iam-policy-binding test-lake --location=us-central1 --role=roles/dataplex.viewer --member=user:foo@gmail.com
```

- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--member`: The principal to add the binding for. Should be of the form…
- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…

### `authorize`  ⚠️ write

Authorize a service agent to manage resources.

```bash
gcloud dataplex lakes authorize (--project-resource \| --storage-bucket-resource)
gcloud dataplex lakes authorize --project=test-project --project-resource=test-project2
gcloud dataplex lakes authorize --project=test-project --storage-bucket-resource=dataplex-storage-bucket
```

- `--project-resource`: The identifier of the project whose resources the service agent will manage.
- `--storage-bucket-resource`: The identifier of the Cloud Storage bucket that the service agent will manage.

Flags: `--bigquery-dataset-resource`, `--secondary-project`

### `create`  ⚠️ write

Create a Dataplex lake resource.

```bash
gcloud dataplex lakes create LAKE
gcloud dataplex lakes create my-dataplex-lake --location=us-central
gcloud dataplex lakes create my-dataplex-lake --location=us-central --metastore-service=projects/my-project/services/service-123abc
```

- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…
- `--metastore-service`: A relative reference to the Dataproc Metastore…

Flags: `--async`, `--description`, `--display-name`, `--labels`, `--validate-only`

### `deauthorize`  ⚠️ write

Deauthorize a service agent from managing resources.

```bash
gcloud dataplex lakes deauthorize (--project-resource \| --storage-bucket-resource)
gcloud dataplex lakes deauthorize --project=test-project --project-resource=test-project2
gcloud dataplex lakes deauthorize --project=test-project --storage-bucket-resource=dataplex-storage-bucket
```

- `--project-resource`: The identifier of the project whose resources the service agent will no longer…
- `--storage-bucket-resource`: The identifier of the Cloud Storage bucket that the service agent will no…

Flags: `--bigquery-dataset-resource`, `--secondary-project`

### `delete`  ⚠️ write

Delete a Dataplex lake resource.

```bash
gcloud dataplex lakes delete LAKE
gcloud dataplex lakes delete test-lake --location=us-central1
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…

Flags: `--async`

### `describe`

Describe a Dataplex lake resource.

```bash
gcloud dataplex lakes describe LAKE
gcloud dataplex lakes describe test-lake --location=us-central1
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…

### `get-iam-policy`

Get the IAM policy for a Dataplex lake resource.

```bash
gcloud dataplex lakes get-iam-policy LAKE
gcloud dataplex lakes get-iam-policy test-lake --location=us-central1
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List Dataplex lake resources under a project.

```bash
gcloud dataplex lakes list
gcloud dataplex lakes list --project=test-project --location=us-central1
gcloud dataplex lakes list --project=test-project --location=-
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding from a Dataplex lake resource.

```bash
gcloud dataplex lakes remove-iam-policy-binding LAKE --member --role
gcloud dataplex lakes remove-iam-policy-binding test-lake --location=us-central1 --role=roles/dataplex.viewer --member=user:foo@gmail.com
```

- `--role`: The role to remove the principal from.
- `--member`: The principal to remove the binding for. Should be of the form…
- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…

### `set-iam-policy`  ⚠️ write

Set the IAM policy to a Dataplex lake as defined in a JSON or YAML file.

```bash
gcloud dataplex lakes set-iam-policy LAKE POLICY_FILE
gcloud dataplex lakes set-iam-policy --location=us-central1 test-lake policy.json
```

- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…

### `update`  ⚠️ write

Update a Dataplex lake resource.

```bash
gcloud dataplex lakes update LAKE
gcloud dataplex lakes update test-lake --location=us-central1 --display-name="first-dataplex-lake" --metastore-service="projects/test-lake/locations/us-central1/service/test-service"
```

- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…
- `--display-name`: Display Name
- `--metastore-service`: A relative reference to the Dataproc Metastore…

Flags: `--async`, `--description`, `--labels`, `--validate-only`
