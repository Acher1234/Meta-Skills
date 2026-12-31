# `gcloud healthcare hl7v2-stores`

Manage Cloud Healthcare API HL7v2 stores. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add an IAM policy binding to a Cloud Healthcare API HL7v2 store.

```bash
gcloud healthcare hl7v2-stores add-iam-policy-binding HL7V2_STORE --member --role
gcloud healthcare hl7v2-stores add-iam-policy-binding test-hl7v2-store --dataset=test-dataset --member='user:test-user@gmail.com' --role='roles/editor'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…

Flags: `--condition`, `--condition-from-file`

### `create`  ⚠️ write

Create a Cloud Healthcare API HL7v2 store.

```bash
gcloud healthcare hl7v2-stores create HL7V2_STORE
gcloud healthcare hl7v2-stores create test-hl7v2-store --dataset=test-dataset
gcloud healthcare hl7v2-stores create test-hl7v2-store --dataset=test-dataset --notification-config=pubsub-topic=projects/my-project/topics/test-pubsub-topic1,filter="labels.priority=high" --notification-config=pubsub-topic=projects/my-project/topics/test-pubsub-topic2,filter=PatientId("123456", "MRN")
```

- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…
- `--notification-config`: A list of notification configs. Each configuration uses a filter to determine…

Flags: `--parser-version`

### `delete`  ⚠️ write

Delete a Cloud Healthcare API HL7v2 store.

```bash
gcloud healthcare hl7v2-stores delete HL7V2_STORE
gcloud healthcare hl7v2-stores delete test-hl7v2-store --dataset=test-dataset
```

- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…

### `describe`

Describe a Cloud Healthcare API HL7v2 store.

```bash
gcloud healthcare hl7v2-stores describe HL7V2_STORE
gcloud healthcare hl7v2-stores describe test-hl7v2-store --dataset=test-dataset
```

- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…

### `get-iam-policy`

Retrieve the IAM policy for a Cloud Healthcare API HL7v2 store.

```bash
gcloud healthcare hl7v2-stores get-iam-policy HL7V2_STORE
gcloud healthcare hl7v2-stores get-iam-policy test-hl7v2-store --dataset=test-dataset
```

- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List Cloud Healthcare API HL7v2 stores.

```bash
gcloud healthcare hl7v2-stores list --dataset
gcloud healthcare hl7v2-stores list --dataset=test-dataset
```

- `--dataset`: ID of the dataset or fully qualified identifier for the dataset. To set the…
- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `metrics`  ⚠️ write

Gets the metrics for a Cloud Healthcare API HL7v2 store.

```bash
gcloud healthcare hl7v2-stores metrics HL7V2_STORE
gcloud healthcare hl7v2-stores metrics test-hl7v2-store --dataset=test-dataset
```

- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…

### `remove-iam-policy-binding`  ⚠️ write

Remove an IAM policy binding from a Cloud Healthcare API HL7v2 store.

```bash
gcloud healthcare hl7v2-stores remove-iam-policy-binding HL7V2_STORE --member --role
gcloud healthcare hl7v2-stores remove-iam-policy-binding test-hl7v2-store --dataset=test-dataset --member='user:test-user@gmail.com' --role='roles/editor'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…

Flags: `--all`, `--condition`, `--condition-from-file`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a Cloud Healthcare API HL7v2 store.

```bash
gcloud healthcare hl7v2-stores set-iam-policy HL7V2_STORE POLICY_FILE
gcloud healthcare hl7v2-stores set-iam-policy test-hl7v2-store policy.json --dataset=test-dataset
```

- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…

### `update`  ⚠️ write

Update a Cloud Healthcare API HL7v2 store.

```bash
gcloud healthcare hl7v2-stores update HL7V2_STORE
gcloud healthcare hl7v2-stores update test-hl7v2-store --notification-config=pubsub-topic=projects/my-project/topics/test-pubsub-topic1,filter="labels.priority=high" --notification-config=pubsub-topic=projects/my-project/topics/test-pubsub-topic2
```

- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--notification-config`: A list of notification configs. Each configuration uses a filter to determine…

Flags: `--dataset`
