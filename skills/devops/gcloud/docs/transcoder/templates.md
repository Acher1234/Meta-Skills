# `gcloud transcoder templates`

Manage Cloud Transcoder job templates. Back to [index](index.md).

### `create`  ⚠️ write

Create Transcoder job templates.

```bash
gcloud transcoder templates create TEMPLATE_ID (--file \| --json)
gcloud transcoder templates create TEMPLATE_ID --json="config: json-format" --location=us-central1
gcloud transcoder templates create TEMPLATE_ID --file="config.json" --location=us-central1
```

- `--json`: Job template in json format.
- `--file`: Path to job template.
- `--location`: Transcoder location for resources To set the `location` attribute: * provide…

Flags: `--labels`

### `delete`  ⚠️ write

Delete transcoder job templates.

```bash
gcloud transcoder templates delete TEMPLATE_ID
gcloud transcoder templates delete TEMPLATE_ID --location=us-central1
```

- `--location`: Transcoder location for resources To set the `location` attribute: * provide…

### `describe`

Describe transcoder job templates.

```bash
gcloud transcoder templates describe TEMPLATE_ID
gcloud transcoder templates describe TEMPLATE_ID --location=us-central1
```

- `--location`: Transcoder location for resources To set the `location` attribute: * provide…

### `list`

List transcoder job templates.

```bash
gcloud transcoder templates list
gcloud transcoder templates list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
