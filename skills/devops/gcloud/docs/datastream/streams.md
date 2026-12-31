# `gcloud datastream streams`

Manage Datastream stream resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a Datastream stream.

```bash
gcloud datastream streams create STREAM (--backfill-none) (--bigquery-destination-config \| --gcs-destination-config) --destination (--dataverse-source-config \| --mongodb-source-config \| --mysql-source-config \| --oracle-source-config \| …) --source --display-name
gcloud datastream streams create STREAM --location=us-central1 --display-name=my-stream --source=source --oracle-source-config=source_config.json --destination=destination --gcs-destination-config=destination_config.json --backfill-none
gcloud datastream streams create STREAM --location=us-central1 --display-name=my-stream --source=source --mysql-source-config=source_config.json --destination=destination --gcs-destination-config=destination_config.json --backfill-all --mysql-excluded-objects=excluded_objects.json
```

- `--bigquery-destination-config`: Path to a YAML (or JSON) file containing the configuration for Google BigQuery…
- `--dataverse-source-config`: Path to a YAML (or JSON) file containing the configuration for Dataverse…
- `--mongodb-source-config`: Path to a YAML (or JSON) file containing the configuration for MongoDB Source…
- `--display-name`: Friendly name for the stream.
- `--source`: ID of the connection_profile or fully qualified identifier for the…

Flags: `--backfill-all`, `--backfill-none`, `--destination`, `--endpoint-mode`, `--force`, `--gcs-destination-config`, `--labels`, `--location`, `--mongodb-excluded-objects`, `--mysql-excluded-objects`, `--mysql-source-config`, `--oracle-excluded-objects`, `--oracle-source-config`, `--postgresql-excluded-objects`, `--postgresql-source-config`, `--rule-sets`, `--saas-excluded-objects`, `--salesforce-excluded-objects`, `--salesforce-marketing-cloud-source-config`, `--salesforce-source-config` (+6 more: `--help`)

### `delete`  ⚠️ write

Delete a Datastream stream.

```bash
gcloud datastream streams delete STREAM
gcloud datastream streams delete STREAM --location=us-central1
```

- `--location`: The location of the resources. To set the `location` attribute: * provide the…

Flags: `--endpoint-mode`

### `describe`

Show details about a Datastream stream resource.

```bash
gcloud datastream streams describe STREAM
gcloud datastream streams describe my-stream --location=us-central1
```

- `--location`: The location of the resources. To set the `location` attribute: * provide the…

Flags: `--endpoint-mode`

### `list`

List Datastream stream resources.

```bash
gcloud datastream streams list --location
gcloud datastream streams list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Updates a Datastream stream.

```bash
gcloud datastream streams update STREAM
gcloud datastream streams update STREAM --location=us-central1 --display-name=my-stream --source=source --update-mask=display_name,source
gcloud datastream streams update STREAM --location=us-central1 --state=RUNNING --update-mask=state
```

- `--location`: The Cloud location for the stream. To set the `location` attribute: * provide…
- `--display-name`: Friendly name for the stream.
- `--source`: ID of the connection_profile or fully qualified identifier for the…
- `--update-mask`: Used to specify the fields to be overwritten in the stream resource by the…
- `--state`: Stream state, can be set to: "RUNNING" or "PAUSED".

Flags: `--backfill-all`, `--backfill-none`, `--bigquery-destination-config`, `--dataverse-source-config`, `--destination`, `--endpoint-mode`, `--force`, `--gcs-destination-config`, `--mongodb-excluded-objects`, `--mongodb-source-config`, `--mysql-excluded-objects`, `--mysql-source-config`, `--oracle-excluded-objects`, `--oracle-source-config`, `--postgresql-excluded-objects`, `--postgresql-source-config`, `--rule-sets`, `--saas-excluded-objects`, `--salesforce-excluded-objects`, `--salesforce-marketing-cloud-source-config` (+10 more: `--help`)
