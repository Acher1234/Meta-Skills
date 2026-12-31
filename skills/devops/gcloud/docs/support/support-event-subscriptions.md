# `gcloud support support-event-subscriptions`

Manage Support Event Subscription resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a support event subscription.

```bash
gcloud support support-event-subscriptions create --organization --pub-sub-topic
gcloud support support-event-subscriptions create --organization=123456789 --pub-sub-topic=projects/my-project/topics/my-topic
```

- `--organization`: Organization ID for the support event subscription.
- `--pub-sub-topic`: The name of the Pub/Sub topic to publish notifications to. Format:…

### `delete`  ⚠️ write

Delete supportEventSubscriptions.

```bash
gcloud support support-event-subscriptions delete SUPPORT_EVENT_SUBSCRIPTION
gcloud support support-event-subscriptions delete
```

Flags: `--organization`

### `describe`

Describe supportEventSubscriptions.

```bash
gcloud support support-event-subscriptions describe SUPPORT_EVENT_SUBSCRIPTION
gcloud support support-event-subscriptions describe
```

Flags: `--organization`

### `expunge`  ⚠️ write

expunge supportEventSubscriptions.

```bash
gcloud support support-event-subscriptions expunge SUPPORT_EVENT_SUBSCRIPTION
gcloud support support-event-subscriptions expunge
```

Flags: `--organization`

### `list`

List supportEventSubscriptions.

```bash
gcloud support support-event-subscriptions list --organization
gcloud support support-event-subscriptions list
```

- `--organization`: ID of the organization or fully qualified identifier for the organization. To…

Flags: `--filter`, `--limit`, `--page-size`, `--show-deleted`, `--sort-by`, `--uri`

### `undelete`  ⚠️ write

undelete supportEventSubscriptions.

```bash
gcloud support support-event-subscriptions undelete SUPPORT_EVENT_SUBSCRIPTION
gcloud support support-event-subscriptions undelete
```

Flags: `--organization`

### `update`  ⚠️ write

Update supportEventSubscriptions.

```bash
gcloud support support-event-subscriptions update SUPPORT_EVENT_SUBSCRIPTION
gcloud support support-event-subscriptions update
```

Flags: `--organization`, `--pub-sub-topic`
