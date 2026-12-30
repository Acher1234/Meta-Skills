# `gcloud pubsub message-transforms`

Manage Cloud Pub/Sub message transforms. Back to [index](index.md).

### `test`  ⚠️ write

Tests message transforms against a given message.

```bash
gcloud pubsub message-transforms test (--message-transforms-file)
```

- `--message-transforms-file`: Path to YAML or JSON file containing message transforms.

Flags: `--attribute`, `--message`, `--subscription`, `--topic`, `--topic-project`

### `validate`

Validates a message transform.

```bash
gcloud pubsub message-transforms validate --message-transform-file
```

- `--message-transform-file`: Path to YAML or JSON file containing a message transform.
