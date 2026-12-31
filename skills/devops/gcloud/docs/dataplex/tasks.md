# `gcloud dataplex tasks`

Manage Dataplex Task services. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to a Dataplex task resource.

```bash
gcloud dataplex tasks add-iam-policy-binding TASK --member --role
gcloud dataplex tasks add-iam-policy-binding test-task --location=us-central1 --lake=test-lake                 --role=roles/dataplex.viewer --member=user:testuser@gmail.com
```

- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--member`: The principal to add the binding for. Should be of the form…
- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…
- `--lake`: The identifier of the Dataplex lake resource. To set the `lake` attribute: *…

### `create`  ⚠️ write

Create a Dataplex task resource.

```bash
gcloud dataplex tasks create TASK --execution-service-account --trigger-type
gcloud dataplex tasks create test-task --location=us-central1 --lake=test-lake --execution-service-account=dataplex-demo-test@test-project.iam.gserviceaccount.com --spark-python-script-file=gs://test-bucket/test-file.py --trigger-type=ON_DEMAND
gcloud dataplex tasks create test-task --location=us-central1 --lake=test-lake --execution-service-account=dataplex-demo-test@test-project.iam.gserviceaccount.com --spark-python-script-file=gs://test-bucket/test-file.py --trigger-type=RECURRING --trigger-schedule="0 * * * *"
```

- `--execution-service-account`: Service account to use to execute a task.
- `--trigger-type`: Trigger type of the user-specified Dataplex Task. _TRIGGER_TYPE_ must be one…
- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…
- `--lake`: Identifier of the Dataplex lake resource. To set the `lake` attribute: *…
- `--spark-python-script-file`: The Google Cloud Storage URI of the main Python file to use as the driver.…

Flags: `--async`, `--batch-executors-count`, `--batch-max-executors-count`, `--container-image`, `--container-image-java-jars`, `--container-image-properties`, `--container-image-python-packages`, `--description`, `--display-name`, `--execution-args`, `--execution-project`, `--kms-key`, `--labels`, `--max-job-execution-lifetime`, `--notebook`, `--notebook-archive-uris`, `--notebook-batch-executors-count`, `--notebook-batch-max-executors-count`, `--notebook-container-image`, `--notebook-container-image-java-jars` (+18 more: `--help`)

### `delete`  ⚠️ write

Delete a Dataplex task resource.

```bash
gcloud dataplex tasks delete TASK
gcloud dataplex tasks delete test-task --location=us-central1 --lake=test-lake
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…
- `--lake`: Identifier of the Dataplex lake resource. To set the `lake` attribute: *…

Flags: `--async`

### `describe`

Describe a Dataplex task resource.

```bash
gcloud dataplex tasks describe TASK
gcloud dataplex tasks describe test-task --location=us-central1 --lake=test-lake
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…
- `--lake`: Identifier of the Dataplex lake resource. To set the `lake` attribute: *…

### `get-iam-policy`

Get the IAM policy for a Dataplex task resource.

```bash
gcloud dataplex tasks get-iam-policy TASK
gcloud dataplex tasks get-iam-policy test-task --location=us-central1 --lake=test-lake
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…
- `--lake`: Identifier of the Dataplex lake resource. To set the `lake` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List Dataplex task resources under a lake.

```bash
gcloud dataplex tasks list --lake
gcloud dataplex tasks list --project=test-project --location=us-central1 --lake=test-lake
```

- `--lake`: ID of the lake or fully qualified identifier for the lake. To set the `lake`…
- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding from a Dataplex task resource.

```bash
gcloud dataplex tasks remove-iam-policy-binding TASK --member --role
gcloud dataplex tasks remove-iam-policy-binding test-task --location=us-central1 --lake=test-lake                 --role=roles/dataplex.viewer --member=user:testuser@gmail.com
```

- `--role`: The role to remove the principal from.
- `--member`: The principal to remove the binding for. Should be of the form…
- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…
- `--lake`: The identifier of the Dataplex lake resource. To set the `lake` attribute: *…

### `run`  ⚠️ write

Trigger one-time run of a Dataplex task.

```bash
gcloud dataplex tasks run TASK execution-spec-args
gcloud dataplex tasks run test-task --location=us-central1 --lake=test-lake
```

- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…
- `--lake`: The identifier of the Dataplex lake resource. To set the `lake` attribute: *…

Flags: `--labels`

### `set-iam-policy`  ⚠️ write

Set the IAM policy to a Dataplex task as defined in a JSON or YAML file.

```bash
gcloud dataplex tasks set-iam-policy TASK POLICY_FILE
gcloud dataplex tasks set-iam-policy --lake=test-lake --location=us-central1 test-task policy.json
```

- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…
- `--lake`: The identifier of the Dataplex lake resource. To set the `lake` attribute: *…

### `update`  ⚠️ write

Update a Dataplex task resource.

```bash
gcloud dataplex tasks update TASK
gcloud dataplex tasks update projects/test-project/locations/us-central1/lakes/test-lake/tasks/test-task --description='Updated Description'
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…
- `--description`: Description of the task.

Flags: `--async`, `--batch-executors-count`, `--batch-max-executors-count`, `--container-image`, `--container-image-java-jars`, `--container-image-properties`, `--container-image-python-packages`, `--display-name`, `--execution-args`, `--execution-project`, `--execution-service-account`, `--kms-key`, `--lake`, `--max-job-execution-lifetime`, `--notebook`, `--notebook-archive-uris`, `--notebook-batch-executors-count`, `--notebook-batch-max-executors-count`, `--notebook-container-image`, `--notebook-container-image-java-jars` (+22 more: `--help`)
