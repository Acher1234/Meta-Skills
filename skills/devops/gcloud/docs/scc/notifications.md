# `gcloud scc notifications`

Manage Cloud SCC (Security Command Center) notifications. Back to [index](index.md).

### `create`  ⚠️ write

Create a Security Command Center notification config.

```bash
gcloud scc notifications create NOTIFICATION_CONFIG_ID --pubsub-topic
gcloud scc notifications create test-config --organization=123 --pubsub-topic=projects/test-project/topics/notification-test --filter="resource_name: \"a\""
gcloud scc notifications create test-config --folder=456 --pubsub-topic=projects/test-project/topics/notification-test --filter="resource_name: \"a\""
```

- `--pubsub-topic`: The Pub/Sub topic which will receive notifications. Its format is…
- `--location`: If data residency is enabled, specify the Security Command Center location in…
- `--organization`: Organization where the notification config resides. Formatted as…
- `--filter`: Filter to be used for notification config.
- `--folder`: Folder where the notification config resides. Formatted as `folders/456` or…

Flags: `--deletion-notifications-enabled`, `--description`, `--project`

### `delete`  ⚠️ write

Delete a Security Command Center notification config.

```bash
gcloud scc notifications delete NOTIFICATION_CONFIG_ID
gcloud scc notifications delete test-config --organization=123
gcloud scc notifications delete test-config --folder=456
```

- `--location`: Required if either data residency is enabled or the `notificationConfig` was…
- `--organization`: Organization where the notification config resides. Formatted as…
- `--folder`: Folder where the notification config resides. Formatted as `folders/456` or…

Flags: `--project`

### `describe`

Describe a Security Command Center notification config.

```bash
gcloud scc notifications describe NOTIFICATION_CONFIG_ID
gcloud scc notifications describe test-config               --organization=123
gcloud scc notifications describe test-config               --folder=456
```

- `--location`: Required if either data residency is enabled or the `notificationConfig`…
- `--organization`: Organization where the notification config resides. Formatted as…
- `--folder`: Folder where the notification config resides. Formatted as `folders/456` or…

Flags: `--project`

### `list`

List Security Command Center notification configs.

```bash
gcloud scc notifications list [PARENT]
gcloud scc notifications list 123
gcloud scc notifications list organizations/ORGANIZATION_ID
```

- `--location`: Required if either data residency is enabled or the `notificationConfig`…

Flags: `--filter`, `--folder`, `--limit`, `--organization`, `--page-size`, `--project`, `--sort-by`

### `update`  ⚠️ write

Update a Security Command Center notification config.

```bash
gcloud scc notifications update NOTIFICATION_CONFIG_ID
gcloud scc notifications update scc notifications update test-config --organization=123             --description="New description"             --pubsub-topic="projects/22222/topics/newtopic"
gcloud scc notifications update scc notifications update test-config --folder=456             --description="New description"             --pubsub-topic="projects/22222/topics/newtopic"
```

- `--location`: Required if either data residency is enabled or the `notificationConfig` was…
- `--organization`: Organization where the notification config resides. Formatted as…
- `--description`: The text that will be used to describe a notification configuration.
- `--pubsub-topic`: The Pub/Sub topic which will receive notifications. Its format is…
- `--folder`: Folder where the notification config resides. Formatted as `folders/456` or…

Flags: `--deletion-notifications-enabled`, `--filter`, `--project`
