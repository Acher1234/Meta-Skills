# `gcloud pubsub subscriptions`

Manage Cloud Pub/Sub subscriptions. Back to [index](index.md).

### `ack`  ⚠️ write

Acknowledges one or more messages on the specified subscription.

```bash
gcloud pubsub subscriptions ack SUBSCRIPTION --ack-ids
```

- `--ack-ids`: One or more ACK_IDs to acknowledge. An ACK_ID is a [string that is returned to…

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to a subscription.

```bash
gcloud pubsub subscriptions add-iam-policy-binding SUBSCRIPTION --member --role
gcloud pubsub subscriptions add-iam-policy-binding my-subscription --member='user:test-user@example.com' --role='roles/editor'
gcloud pubsub subscriptions add-iam-policy-binding my-subscription --member='serviceAccount:my-iam-account@my-project.iam.gserviceaccount.com' --role='roles/editor'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…

### `create`  ⚠️ write

Creates one or more Cloud Pub/Sub subscriptions.

```bash
gcloud pubsub subscriptions create SUBSCRIPTION … --topic
```

- `--topic`: ID of the topic or fully qualified identifier for the topic. To set the…

Flags: `--ack-deadline`, `--bigquery-service-account-email`, `--bigquery-table`, `--cloud-storage-bucket`, `--cloud-storage-file-datetime-format`, `--cloud-storage-file-prefix`, `--cloud-storage-file-suffix`, `--cloud-storage-max-bytes`, `--cloud-storage-max-duration`, `--cloud-storage-max-messages`, `--cloud-storage-output-format`, `--cloud-storage-service-account-email`, `--cloud-storage-use-topic-schema`, `--cloud-storage-write-metadata`, `--dead-letter-topic`, `--dead-letter-topic-project`, `--drop-unknown-fields`, `--enable-exactly-once-delivery`, `--enable-message-ordering`, `--expiration-period` (+18 more: `--help`)

### `delete`  ⚠️ write

Deletes one or more Cloud Pub/Sub subscriptions.

```bash
gcloud pubsub subscriptions delete SUBSCRIPTION …
```

### `describe`

Describes a Cloud Pub/Sub subscription.

```bash
gcloud pubsub subscriptions describe SUBSCRIPTION
```

### `get-iam-policy`

Get the IAM policy for a Cloud Pub/Sub Subscription.

```bash
gcloud pubsub subscriptions get-iam-policy SUBSCRIPTION
gcloud pubsub subscriptions get-iam-policy my-subscription
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

Lists Cloud Pub/Sub subscriptions.

```bash
gcloud pubsub subscriptions list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `modify-message-ack-deadline`  ⚠️ write

Modifies the ACK deadline for a specific Cloud Pub/Sub message.

```bash
gcloud pubsub subscriptions modify-message-ack-deadline SUBSCRIPTION --ack-deadline --ack-ids
```

- `--ack-deadline`: The number of seconds the system will wait for a subscriber to acknowledge…
- `--ack-ids`: One or more ACK_IDs to modify the deadline for. An ACK_ID is a [string that is…

### `modify-push-config`  ⚠️ write

Modifies the push configuration of a Cloud Pub/Sub subscription.

```bash
gcloud pubsub subscriptions modify-push-config SUBSCRIPTION --push-endpoint
```

- `--push-endpoint`: A URL to use as the endpoint for this subscription. This will also…

Flags: `--push-auth-service-account`, `--push-auth-token-audience`, `--push-no-wrapper`, `--push-no-wrapper-write-metadata`

### `pull`

Pulls one or more Cloud Pub/Sub messages from a subscription.

```bash
gcloud pubsub subscriptions pull SUBSCRIPTION
```

Flags: `--auto-ack`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding of a subscription.

```bash
gcloud pubsub subscriptions remove-iam-policy-binding SUBSCRIPTION --member --role
gcloud pubsub subscriptions remove-iam-policy-binding my-subscription --member='user:test-user@gmail.com' --role='roles/editor'
gcloud pubsub subscriptions remove-iam-policy-binding my-subscription --member='allAuthenticatedUsers' --role='roles/editor'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.

### `seek`  ⚠️ write

Resets a subscription's backlog to a point in time or to a given snapshot.

```bash
gcloud pubsub subscriptions seek SUBSCRIPTION (--snapshot \| --time)
```

- `--snapshot`: The name of the snapshot. The snapshot's topic must be the same as that of the…
- `--time`: The time to seek to. Messages in the subscription that were published before…

Flags: `--snapshot-project`

### `set-iam-policy`  ⚠️ write

Set IAM policy for a subscription.

```bash
gcloud pubsub subscriptions set-iam-policy SUBSCRIPTION POLICY_FILE
gcloud pubsub subscriptions set-iam-policy my-subscription policy.json
```

### `update`  ⚠️ write

Updates an existing Cloud Pub/Sub subscription.

```bash
gcloud pubsub subscriptions update SUBSCRIPTION
```

Flags: `--ack-deadline`, `--bigquery-service-account-email`, `--bigquery-table`, `--cloud-storage-bucket`, `--cloud-storage-file-datetime-format`, `--cloud-storage-file-prefix`, `--cloud-storage-file-suffix`, `--cloud-storage-max-bytes`, `--cloud-storage-max-duration`, `--cloud-storage-max-messages`, `--cloud-storage-output-format`, `--cloud-storage-service-account-email`, `--cloud-storage-use-topic-schema`, `--cloud-storage-write-metadata`, `--dead-letter-topic`, `--dead-letter-topic-project`, `--drop-unknown-fields`, `--enable-exactly-once-delivery`, `--expiration-period`, `--max-delivery-attempts` (+22 more: `--help`)
