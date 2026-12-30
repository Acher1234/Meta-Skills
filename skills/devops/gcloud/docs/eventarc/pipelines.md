# `gcloud eventarc pipelines`

Manage Eventarc pipelines. Back to [index](index.md).

### `create`  ⚠️ write

Create an Eventarc pipeline.

```bash
gcloud eventarc pipelines create PIPELINE --destinations
gcloud eventarc pipelines create my-pipeline --location=us-central1 --destinations=http_endpoint_uri='https://example-endpoint.com'
gcloud eventarc pipelines create my-pipeline --location=us-central1 --destinations=http_endpoint_uri='https://example-endpoint.com',http_endpoint_message_binding_template='{"headers": {"new-header-key": "new-header-value"}}'
```

- `--destinations`: The pipeline's destinations. This flag can be repeated to add more…
- `--location`: The location for the Eventarc pipeline, which should be one of the supported…

Flags: `--async`, `--crypto-key`, `--input-payload-format-avro-schema-definition`, `--input-payload-format-json`, `--input-payload-format-protobuf-schema-definition`, `--labels`, `--logging-config`, `--max-retry-attempts`, `--max-retry-delay`, `--mediations`, `--min-retry-delay`

### `delete`  ⚠️ write

Delete an Eventarc pipeline.

```bash
gcloud eventarc pipelines delete PIPELINE
gcloud eventarc pipelines delete my-pipeline --location=us-central1
```

- `--location`: The location for the Eventarc pipeline, which should be one of the supported…

Flags: `--async`

### `describe`

Describe an Eventarc pipeline.

```bash
gcloud eventarc pipelines describe PIPELINE
gcloud eventarc pipelines describe my-pipeline --location=us-central1
```

- `--location`: The location for the Eventarc pipeline, which should be one of the supported…

### `list`

List Eventarc pipelines.

```bash
gcloud eventarc pipelines list
gcloud eventarc pipelines list --location=us-central1
gcloud eventarc pipelines list --location=-
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update an Eventarc pipeline.

```bash
gcloud eventarc pipelines update PIPELINE
gcloud eventarc pipelines update my-pipeline --location=us-central1 --destinations=http_endpoint_uri='https://example-endpoint.com',network_attachment=my-network-attachment
```

- `--location`: The location for the Eventarc pipeline, which should be one of the supported…
- `--destinations`: The pipeline's destinations. This flag can be repeated to add more…

Flags: `--async`, `--crypto-key`, `--input-payload-format-avro-schema-definition`, `--input-payload-format-json`, `--input-payload-format-protobuf-schema-definition`, `--logging-config`, `--max-retry-attempts`, `--max-retry-delay`, `--mediations`, `--min-retry-delay` (+4 more: `--help`)
