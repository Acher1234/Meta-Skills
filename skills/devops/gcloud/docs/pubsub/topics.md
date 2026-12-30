# `gcloud pubsub topics`

Manage Cloud Pub/Sub topics. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to a topic.

```bash
gcloud pubsub topics add-iam-policy-binding TOPIC --member --role
gcloud pubsub topics add-iam-policy-binding my-topic --member='user:test-user@example.com' --role='roles/editor'
gcloud pubsub topics add-iam-policy-binding my-topic --member='serviceAccount:my-iam-account@my-project.iam.gserviceaccount.com' --role='roles/editor'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…

### `create`  ⚠️ write

Creates one or more Cloud Pub/Sub topics.

```bash
gcloud pubsub topics create TOPIC …
gcloud pubsub topics create mytopic
```

Flags: `--aws-msk-ingestion-aws-role-arn`, `--aws-msk-ingestion-cluster-arn`, `--aws-msk-ingestion-service-account`, `--aws-msk-ingestion-topic`, `--azure-event-hubs-ingestion-client-id`, `--azure-event-hubs-ingestion-event-hub`, `--azure-event-hubs-ingestion-namespace`, `--azure-event-hubs-ingestion-resource-group`, `--azure-event-hubs-ingestion-service-account`, `--azure-event-hubs-ingestion-subscription-id`, `--azure-event-hubs-ingestion-tenant-id`, `--cloud-storage-ingestion-bucket`, `--cloud-storage-ingestion-input-format`, `--cloud-storage-ingestion-match-glob`, `--cloud-storage-ingestion-minimum-object-create-time`, `--cloud-storage-ingestion-text-delimiter`, `--confluent-cloud-ingestion-bootstrap-server`, `--confluent-cloud-ingestion-cluster-id`, `--confluent-cloud-ingestion-identity-pool-id`, `--confluent-cloud-ingestion-service-account` (+21 more: `--help`)

### `delete`  ⚠️ write

Deletes one or more Cloud Pub/Sub topics.

```bash
gcloud pubsub topics delete TOPIC …
gcloud pubsub topics delete mytopic
```

### `describe`

Describes a Cloud Pub/Sub topic.

```bash
gcloud pubsub topics describe TOPIC
```

### `detach-subscription`  ⚠️ write

Detaches one or more Cloud Pub/Sub subscriptions.

```bash
gcloud pubsub topics detach-subscription SUBSCRIPTION …
gcloud pubsub topics detach-subscription mysubscription
```

### `get-iam-policy`

Get the IAM policy for a Cloud Pub/Sub Topic.

```bash
gcloud pubsub topics get-iam-policy TOPIC
gcloud pubsub topics get-iam-policy my-topic
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

Lists Cloud Pub/Sub topics within a project.

```bash
gcloud pubsub topics list
gcloud pubsub topics list --filter="name.scope(topic):'my-topic'"
gcloud pubsub topics list --filter="name.scope(topic):'my-topic' OR name.scope(topic):'my-other-topic'"
```

- `--filter`: Apply a Boolean filter _EXPRESSION_ to each resource item to be listed. If the…

Flags: `--limit`, `--page-size`, `--sort-by`, `--uri`

### `list-subscriptions`

Lists Cloud Pub/Sub subscriptions from a given topic.

```bash
gcloud pubsub topics list-subscriptions TOPIC
gcloud pubsub topics list-subscriptions mytopic --filter=mysubs
gcloud pubsub topics list-subscriptions mytopic --filter="mysubs1 OR mysubs2"
```

- `--filter`: Apply a Boolean filter _EXPRESSION_ to each resource item to be listed. If the…

Flags: `--limit`, `--page-size`, `--sort-by`, `--uri`

### `publish`  ⚠️ write

Publishes a message to the specified topic.

```bash
gcloud pubsub topics publish TOPIC
gcloud pubsub topics publish mytopic --message="Hello World!" --attribute=KEY1=VAL1,KEY2=VAL2
```

- `--message`: The body of the message to publish to the given topic name. Information on…
- `--attribute`: Comma-separated list of attributes. Each ATTRIBUTE has the form name="value".…

Flags: `--ordering-key`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding of a topic.

```bash
gcloud pubsub topics remove-iam-policy-binding TOPIC --member --role
gcloud pubsub topics remove-iam-policy-binding my-topic --member='user:test-user@gmail.com' --role='roles/editor'
gcloud pubsub topics remove-iam-policy-binding my-topic --member='allAuthenticatedUsers' --role='roles/editor'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.

### `set-iam-policy`  ⚠️ write

Set IAM policy for a topic.

```bash
gcloud pubsub topics set-iam-policy TOPIC POLICY_FILE
gcloud pubsub topics set-iam-policy my-topic policy.json
```

### `update`  ⚠️ write

Updates an existing Cloud Pub/Sub topic.

```bash
gcloud pubsub topics update TOPIC
gcloud pubsub topics update mytopic --update-labels=KEY1=VAL1,KEY2=VAL2
gcloud pubsub topics update mytopic --clear-labels
```

- `--update-labels`: List of label KEY=VALUE pairs to update. If a label exists, its value is…
- `--clear-labels`: Remove all labels. If `--update-labels` is also specified then…

Flags: `--aws-msk-ingestion-aws-role-arn`, `--aws-msk-ingestion-cluster-arn`, `--aws-msk-ingestion-service-account`, `--aws-msk-ingestion-topic`, `--azure-event-hubs-ingestion-client-id`, `--azure-event-hubs-ingestion-event-hub`, `--azure-event-hubs-ingestion-namespace`, `--azure-event-hubs-ingestion-resource-group`, `--azure-event-hubs-ingestion-service-account`, `--azure-event-hubs-ingestion-subscription-id`, `--azure-event-hubs-ingestion-tenant-id`, `--cloud-storage-ingestion-bucket`, `--cloud-storage-ingestion-input-format`, `--cloud-storage-ingestion-match-glob`, `--cloud-storage-ingestion-minimum-object-create-time`, `--cloud-storage-ingestion-text-delimiter`, `--confluent-cloud-ingestion-bootstrap-server`, `--confluent-cloud-ingestion-cluster-id`, `--confluent-cloud-ingestion-identity-pool-id`, `--confluent-cloud-ingestion-service-account` (+25 more: `--help`)
