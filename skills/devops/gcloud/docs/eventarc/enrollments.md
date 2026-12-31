# `gcloud eventarc enrollments`

Manage Eventarc enrollments. Back to [index](index.md).

### `create`  ⚠️ write

Create an Eventarc enrollment.

```bash
gcloud eventarc enrollments create ENROLLMENT --cel-match --message-bus
gcloud eventarc enrollments create my-enrollment --location=us-central1 --message-bus=my-message-bus --cel-match="message.type == 'google.cloud.pubsub.topic.v1.messagePublished'" --destination-pipeline=my-pipeline
```

- `--message-bus`: ID of the message bus or fully qualified identifier for the message bus. To…
- `--cel-match`: The cel match expression for the enrollment.
- `--location`: The location for the Eventarc enrollment, which should be one of the supported…
- `--destination-pipeline`: ID of the destination pipeline or fully qualified identifier for the…

Flags: `--async`, `--labels`, `--message-bus-project`

### `delete`  ⚠️ write

Delete an Eventarc enrollment.

```bash
gcloud eventarc enrollments delete ENROLLMENT
gcloud eventarc enrollments delete my-enrollment --location=us-central1
```

- `--location`: The location for the Eventarc enrollment, which should be one of the supported…

Flags: `--async`

### `describe`

Describe an Eventarc enrollment.

```bash
gcloud eventarc enrollments describe ENROLLMENT
gcloud eventarc enrollments describe my-enrollment --location=us-central1
```

- `--location`: The location for the Eventarc enrollment, which should be one of the supported…

### `list`

List Eventarc enrollments.

```bash
gcloud eventarc enrollments list
gcloud eventarc enrollments list --location=us-central1
gcloud eventarc enrollments list --location=-
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update an Eventarc enrollment.

```bash
gcloud eventarc enrollments update ENROLLMENT
gcloud eventarc enrollments update my-enrollment --location=us-central1 --cel-match="message.type == 'google.cloud.pubsub.topic.v1.messagePublished'"
```

- `--location`: The location for the Eventarc enrollment, which should be one of the supported…
- `--cel-match`: The cel match expression for the enrollment.

Flags: `--async`, `--destination-pipeline` (+3 more: `--help`)
