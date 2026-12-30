# `gcloud dataproc workflow-templates`

Create and manage Dataproc workflow templates. Back to [index](index.md).

### `create`  ⚠️ write

Create a workflow template.

```bash
gcloud dataproc workflow-templates create TEMPLATE
gcloud dataproc workflow-templates create my-workflow-template --region=us-central1 --labels="key1=value1,key2=value2"
```

- `--region`: Dataproc region for the template. Each Dataproc region constitutes an…
- `--labels`: List of label KEY=VALUE pairs to add. Keys must start with a lowercase…

Flags: `--dag-timeout`, `--kms-key`

### `delete`  ⚠️ write

Delete a workflow template.

```bash
gcloud dataproc workflow-templates delete TEMPLATE
gcloud dataproc workflow-templates delete my-workflow-template --region=us-central1
```

- `--region`: Dataproc region for the template. Each Dataproc region constitutes an…

### `describe`

Describe a workflow template.

```bash
gcloud dataproc workflow-templates describe TEMPLATE
gcloud dataproc workflow-templates describe workflow-template --region=us-central1
```

- `--region`: Dataproc region for the template. Each Dataproc region constitutes an…

Flags: `--version`

### `export`

Export a workflow template.

```bash
gcloud dataproc workflow-templates export TEMPLATE
gcloud dataproc workflow-templates export my-workflow-template --region=us-central1 --destination=path/to/template.yaml --version=1.0
```

- `--region`: Dataproc region for the template. Each Dataproc region constitutes an…
- `--destination`: Path to a YAML file where the configuration will be exported. Alternatively,…
- `--version`: The version of the workflow template.

### `get-iam-policy`

Get IAM policy for a workflow template.

```bash
gcloud dataproc workflow-templates get-iam-policy TEMPLATE
```

- `--region`: Dataproc region for the template. Each Dataproc region constitutes an…

### `import`  ⚠️ write

Import a workflow template.

```bash
gcloud dataproc workflow-templates import TEMPLATE
```

- `--region`: Dataproc region for the template. Each Dataproc region constitutes an…

Flags: `--source`

### `instantiate`  ⚠️ write

Instantiate a workflow template.

```bash
gcloud dataproc workflow-templates instantiate TEMPLATE
gcloud dataproc workflow-templates instantiate my-template --region=us-central1 --parameters="param1=value1,param2=value2"
```

- `--region`: Dataproc region for the template. Each Dataproc region constitutes an…
- `--parameters`: A map from parameter names to values that should be used for those parameters.…

Flags: `--async`

### `instantiate-from-file`  ⚠️ write

Instantiate a workflow template from a file.

```bash
gcloud dataproc workflow-templates instantiate-from-file --file
gcloud dataproc workflow-templates instantiate-from-file --file=template.yaml --region=us-central1
```

- `--file`: The YAML file containing the workflow template to run
- `--region`: Dataproc region to use. Each Dataproc region constitutes an independent…

Flags: `--async`

### `list`

List workflow templates.

```bash
gcloud dataproc workflow-templates list
gcloud dataproc workflow-templates list --region=us-central1
```

- `--region`: Dataproc region to use. Each Dataproc region constitutes an independent…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `remove-dag-timeout`  ⚠️ write

Remove DAG timeout from a workflow template.

```bash
gcloud dataproc workflow-templates remove-dag-timeout TEMPLATE
gcloud dataproc workflow-templates remove-dag-timeout my-workflow-template --region=us-central1"
```

- `--region`: Dataproc region for the template. Each Dataproc region constitutes an…

### `remove-job`  ⚠️ write

Remove a job from workflow template.

```bash
gcloud dataproc workflow-templates remove-job TEMPLATE
gcloud dataproc workflow-templates remove-job workflow-template --region=us-central1 --step-id=step-id
```

- `--region`: Dataproc region for the template. Each Dataproc region constitutes an…
- `--step-id`: The step ID of the job in the workflow template to remove.

### `set-cluster-selector`  ⚠️ write

Set cluster selector for the workflow template.

```bash
gcloud dataproc workflow-templates set-cluster-selector TEMPLATE
gcloud dataproc workflow-templates set-cluster-selector my_template --region=us-central1 --cluster-labels=environment=production
```

- `--region`: Dataproc region for the template. Each Dataproc region constitutes an…
- `--cluster-labels`: A list of label KEY=VALUE pairs to add.

### `set-dag-timeout`  ⚠️ write

Set DAG timeout on a workflow template.

```bash
gcloud dataproc workflow-templates set-dag-timeout TEMPLATE --dag-timeout
gcloud dataproc workflow-templates set-dag-timeout my-workflow-template --region=us-central1 --dag-timeout=2h"
```

- `--dag-timeout`: The duration for which a DAG of jobs can run before being auto-cancelled, such…
- `--region`: Dataproc region for the template. Each Dataproc region constitutes an…

### `set-iam-policy`  ⚠️ write

Set IAM policy for a template.

```bash
gcloud dataproc workflow-templates set-iam-policy TEMPLATE POLICY_FILE
gcloud dataproc workflow-templates set-iam-policy example-template policy.json
```

- `--region`: Dataproc region for the template. Each Dataproc region constitutes an…

### `set-managed-cluster`  ⚠️ write

Set a managed cluster for the workflow template.

```bash
gcloud dataproc workflow-templates set-managed-cluster TEMPLATE
gcloud dataproc workflow-templates set-managed-cluster my_template --region=us-central1 --no-address --num-workers=10 --worker-machine-type=custom-6-23040
```

- `--zone`: The compute zone (such as `us-central1-a`) for the cluster. If empty and…
- `--region`: Dataproc region for the template. Each Dataproc region constitutes an…
- `--no-address`: If provided, the instances in the cluster will not be assigned external IP…
- `--num-workers`: The number of worker nodes in the cluster. Defaults to server-specified.
- `--worker-machine-type`: The type of machine to use for primary workers. Defaults to server-specified.

Flags: `--auto-zone-exclude-zones`, `--autoscaling-policy`, `--bucket`, `--cluster-name`, `--cluster-type`, `--confidential-compute`, `--confidential-compute-type`, `--dataproc-metastore`, `--enable-component-gateway`, `--enable-kerberos`, `--enable-ssh`, `--engine`, `--identity-config-file`, `--image`, `--image-version`, `--initialization-action-timeout`, `--initialization-actions`, `--kerberos-config-file`, `--kerberos-kms-key`, `--kerberos-kms-key-keyring` (+76 more: `--help`)
