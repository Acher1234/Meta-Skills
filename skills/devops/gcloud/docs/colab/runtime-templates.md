# `gcloud colab runtime-templates`

Manage Colab Enterprise runtime templates. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add an IAM policy binding to a Colab Enterprise runtime template.

```bash
gcloud colab runtime-templates add-iam-policy-binding RUNTIME_TEMPLATE --member --role
gcloud colab runtime-templates add-iam-policy-binding my-runtime-template --region=us-central1 --member=user:someone@example.com --role=roles/aiplatform.notebookRuntimeUser
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--region`: Cloud region for the runtime template. To set the `region` attribute: *…

### `create`  ⚠️ write

Create a runtime template.

```bash
gcloud colab runtime-templates create --display-name
gcloud colab runtime-templates create --region=us-central1 --display-name=my-runtime-template
gcloud colab runtime-templates create --machine-type=n1-standard-2 --accelerator-type=NVIDIA_TESLA_V100 --accelerator-count=1 --region=us-central1 --display-name=my-runtime-template
```

- `--display-name`: The display name of the runtime template.
- `--region`: ID of the region or fully qualified identifier for the region. To set the…
- `--machine-type`: The Compute Engine machine type selected for the runtime.
- `--accelerator-type`: The type of hardware accelerator used by the runtime. If specified,…
- `--accelerator-count`: The number of accelerators used by the runtime.

Flags: `--async`, `--description`, `--disk-size-gb`, `--disk-type`, `--enable-euc`, `--enable-internet-access`, `--enable-secure-boot`, `--idle-shutdown-timeout`, `--kms-key`, `--kms-keyring`, `--kms-location`, `--kms-project`, `--labels`, `--network`, `--network-tags`, `--runtime-template-id`, `--subnetwork`, `--subnetwork-region`

### `delete`  ⚠️ write

Delete a runtime template.

```bash
gcloud colab runtime-templates delete RUNTIME_TEMPLATE
gcloud colab runtime-templates delete my-runtime-template --region=us-central1
```

- `--region`: Cloud region for the runtime template. To set the `region` attribute: *…

Flags: `--async`

### `describe`

Describe a runtime template.

```bash
gcloud colab runtime-templates describe RUNTIME_TEMPLATE
gcloud colab runtime-templates describe my-runtime-template --region=us-central1
```

- `--region`: Cloud region for the runtime template. To set the `region` attribute: *…

### `get-iam-policy`

Get IAM policy for a Colab Enterprise runtime template.

```bash
gcloud colab runtime-templates get-iam-policy RUNTIME_TEMPLATE
gcloud colab runtime-templates get-iam-policy my-runtime-template --location=us-central1             --member=user:someone@example.com --role=roles/aiplatform.notebookRuntimeUser
```

- `--region`: Cloud region for the runtime template. To set the `region` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List your runtime templates.

```bash
gcloud colab runtime-templates list
gcloud colab runtime-templates list --region=us-central1
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove an IAM policy binding from a Colab Enterprise runtime template.

```bash
gcloud colab runtime-templates remove-iam-policy-binding RUNTIME_TEMPLATE --member --role
gcloud colab runtime-templates remove-iam-policy-binding my-runtime-template --region=us-central1 --member=user:someone@example.com --role=roles/aiplatform.notebookRuntimeUser
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--region`: Cloud region for the runtime template. To set the `region` attribute: *…

### `set-iam-policy`  ⚠️ write

Set IAM policy for a Colab Enterprise runtime template as defined in a JSON or YAML file.

```bash
gcloud colab runtime-templates set-iam-policy RUNTIME_TEMPLATE POLICY_FILE
gcloud colab runtime-templates set-iam-policy my-runtime-template policy.json --region=us-central1
```

- `--region`: Cloud region for the runtime template. To set the `region` attribute: *…
